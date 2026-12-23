"""Demo 117: pre-run error certificates for agent-selected circuit designs.

A synthetic 64-design space varies layout, optimisation level, compiler seed and
readout mitigation.  A physics predictor is a closed-form function of design
features; a learned predictor reweights those features by ridge regression on
half of a deterministic calibration set.  Split-conformal offsets are taken
from the other half.  On 48 synthetic test tasks per setting, an agent that
proposes K candidates and keeps the smallest bound is compared with a random
pick.  All numbers are synthetic coursework; no quantum hardware is used.

Standard library only, offline, deterministic.
Run from the demo directory: python3 student/certify.py
"""
from __future__ import annotations

import json
import math
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "certificate.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def lcg(seed: int) -> object:
    """Small deterministic linear congruential generator returning floats in [0, 1)."""
    state = seed & 0xFFFFFFFF

    def nxt() -> float:
        nonlocal state
        state = (1664525 * state + 1013904223) & 0xFFFFFFFF
        return state / 2**32

    return nxt


def design_features(layout: int, opt_level: int, seed: int, mitigate: bool) -> list[float]:
    x0 = 0.06 + 0.01 * layout
    x1 = 0.18 + 0.03 * (layout % 4) + (0.08 if opt_level == 1 else 0.0)
    rf = (layout % 5) / 4.0
    x2 = 0.0 if mitigate else 0.05 + 0.05 * rf
    x3 = (2 + 3 * (layout % 3) + (2 if opt_level == 1 else 0)) / 10.0
    x4 = 1.0 if mitigate else 0.0
    return [x0, x1, x2, x3, x4]


def design_space(params: dict) -> list[dict]:
    designs = []
    for layout in range(params["layouts"]):
        for opt_level in params["opt_levels"]:
            for seed in params["compiler_seeds"]:
                for mitigate in params["mitigations"]:
                    features = design_features(layout, opt_level, seed, mitigate)
                    designs.append(
                        {
                            "id": f"d{len(designs):02d}",
                            "layout": layout,
                            "opt_level": opt_level,
                            "seed": seed,
                            "mitigate": mitigate,
                            "x": features,
                        }
                    )
    return designs


def physics_error(x: list[float]) -> float:
    return 1.0 - math.exp(-(x[0] + x[1] + x[2]))


def actual_error(design: dict, drift_seed: int, jitter: float = 0.0) -> float:
    x = design["x"]
    raw = (
        design["layout"] * 3
        + design["opt_level"]
        + design["seed"] * 5
        + drift_seed * 7
    ) % 11
    factor = 0.8 + 0.4 * (raw / 10.0)
    hidden = 0.22 * factor if design["mitigate"] else 0.0
    effective = max(0.0, (x[0] + x[1] + x[2]) * factor + hidden + jitter)
    return 1.0 - math.exp(-effective)


def solve_linear(matrix: list[list[float]], rhs: list[float]) -> list[float]:
    n = len(matrix)
    aug = [row[:] + [rhs[i]] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda row: abs(aug[row][col]))
        if abs(aug[pivot][col]) < 1e-15:
            raise ValueError("singular system")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        divisor = aug[col][col]
        aug[col] = [value / divisor for value in aug[col]]
        for row in range(n):
            if row != col and aug[row][col] != 0.0:
                factor = aug[row][col]
                aug[row] = [
                    aug[row][k] - factor * aug[col][k] for k in range(n + 1)
                ]
    return [aug[i][n] for i in range(n)]


def ridge_fit(rows: list[list[float]], targets: list[float], ridge: float) -> list[float]:
    dim = len(rows[0])
    gram = [[0.0] * dim for _ in range(dim)]
    rhs = [0.0] * dim
    for row, target in zip(rows, targets):
        for i in range(dim):
            rhs[i] += row[i] * target
            for j in range(dim):
                gram[i][j] += row[i] * row[j]
    for i in range(dim):
        gram[i][i] += ridge
    return solve_linear(gram, rhs)


def ridge_predict(weights: list[float], x: list[float]) -> float:
    dot = max(sum(w * value for w, value in zip(weights, x)), 0.0)
    return 1.0 - math.exp(-dot)


def conformal_offset(residuals: list[float], alpha: float) -> float:
    if not 0.0 < alpha < 1.0:
        raise ValueError("alpha must lie in (0, 1)")
    n = len(residuals)
    if n == 0:
        raise ValueError("residuals must not be empty")
    rank = math.ceil((n + 1) * (1.0 - alpha))
    if rank > n:
        return float("inf")
    return sorted(residuals)[rank - 1]


def calibration(params: dict, designs: list[dict]) -> list[dict]:
    rng = lcg(params["seed"])
    records = []
    for _ in range(params["calibration_records"]):
        design = designs[int(rng() * len(designs))]
        drift_seed = int(rng() * 3)
        jitter = (rng() - 0.5) * 0.06
        error = max(0.0, min(0.99, actual_error(design, drift_seed, jitter)))
        records.append(
            {"design": design["id"], "drift_seed": drift_seed, "error": error}
        )
    return records


def fit_predictors(params: dict, designs: list[dict], cal: list[dict]) -> tuple:
    by_id = {design["id"]: design for design in designs}
    half = len(cal) // 2
    x_train = [by_id[record["design"]]["x"] for record in cal[:half]]
    y_train = [
        -math.log(max(1e-3, 1.0 - record["error"])) for record in cal[:half]
    ]
    weights = ridge_fit(x_train, y_train, params["ridge"])
    predictors = {
        "physics": physics_error,
        "learned": lambda x: ridge_predict(weights, x),
    }
    offsets = {}
    for name, predictor in predictors.items():
        residuals = [
            cal[i]["error"] - predictor(by_id[cal[i]["design"]]["x"])
            for i in range(half, len(cal))
        ]
        offsets[name] = conformal_offset(residuals, params["alpha"])
    return weights, predictors, offsets


def evaluate(
    params: dict,
    designs: list[dict],
    predictors: dict,
    offsets: dict,
) -> list[dict]:
    tasks = params["test_tasks"]
    rows = []
    for k in params["ks"]:
        for name, predictor in predictors.items():
            for arm in ("agent_min_bound", "random_pick"):
                covered = 0
                bound_sum = 0.0
                error_sum = 0.0
                for task in range(tasks):
                    arm_seed = params["seed"] * 1000 + k * 37 + task * 13
                    rng = lcg(arm_seed + (0 if arm == "agent_min_bound" else 7))
                    drift_seed = task % 3
                    candidates: set[int] = set()
                    while len(candidates) < k:
                        candidates.add(int(rng() * len(designs)))
                    chosen = sorted(candidates)
                    bounds = [
                        max(float(predictor(designs[idx]["x"])) + offsets[name], 0.0)
                        for idx in chosen
                    ]
                    if arm == "agent_min_bound":
                        pick = min(range(k), key=lambda j: (bounds[j], chosen[j]))
                    else:
                        pick = int(rng() * k)
                    design = designs[chosen[pick]]
                    jitter = (rng() - 0.5) * 0.06
                    error = max(
                        0.0, min(0.99, actual_error(design, drift_seed, jitter))
                    )
                    covered += int(error <= bounds[pick])
                    bound_sum += bounds[pick]
                    error_sum += error
                rows.append(
                    {
                        "k": k,
                        "predictor": name,
                        "arm": arm,
                        "tasks": tasks,
                        "coverage": round(covered / tasks, 4),
                        "mean_bound": round(bound_sum / tasks, 4),
                        "mean_error": round(error_sum / tasks, 4),
                    }
                )
    return rows


def verdict(rows: list[dict], offsets: dict) -> bool:
    lookup = {
        (row["k"], row["predictor"], row["arm"]): row["coverage"] for row in rows
    }
    physics_1 = lookup[(1, "physics", "agent_min_bound")]
    physics_16 = lookup[(16, "physics", "agent_min_bound")]
    learned_16 = lookup[(16, "learned", "agent_min_bound")]
    return bool(
        offsets["learned"] < offsets["physics"]
        and physics_16 < 0.85
        and physics_1 - physics_16 >= 0.15
        and learned_16 >= 0.90
    )


def main() -> None:
    params = load()
    designs = design_space(params)
    cal = calibration(params, designs)
    weights, predictors, offsets = fit_predictors(params, designs, cal)
    rows = evaluate(params, designs, predictors, offsets)
    passed = verdict(rows, offsets)
    target = round(1.0 - params["alpha"], 2)

    print(
        f"designs: {len(designs)}  calibration: {len(cal)} "
        f"({len(cal) // 2} fit / {len(cal) - len(cal) // 2} calibrate)  "
        f"target coverage: {target:.2f}  test tasks: {params['test_tasks']}"
    )
    print(
        f"conformal offsets: physics={offsets['physics']:.4f} "
        f"learned={offsets['learned']:.4f}"
    )
    print("ridge weights: " + " ".join(f"{value:.3f}" for value in weights))
    print()
    print(f"{'predictor':<9s} {'k':>2s}  {'arm':<16s} {'coverage':>8s} {'mean_bound':>10s} {'mean_error':>10s}")
    for row in rows:
        print(
            f"{row['predictor']:<9s} {row['k']:>2d}  {row['arm']:<16s} "
            f"{row['coverage']:>8.4f} {row['mean_bound']:>10.4f} {row['mean_error']:>10.4f}"
        )
    print()
    lookup = {
        (row["k"], row["predictor"], row["arm"]): row["coverage"] for row in rows
    }
    print(
        "physics agent coverage K=1 -> K=16: "
        f"{lookup[(1, 'physics', 'agent_min_bound')]:.4f} -> "
        f"{lookup[(16, 'physics', 'agent_min_bound')]:.4f}"
    )
    print(
        "learned agent coverage K=16: "
        f"{lookup[(16, 'learned', 'agent_min_bound')]:.4f}"
    )
    print(f"pass rule met: {passed}")
    print(
        "lesson: a pre-run conformal bound holds well for random picks, but an agent "
        "that searches more designs and keeps the smallest bound erodes coverage; "
        "refitting the predictor can absorb some of that selection pressure, and the "
        "bound's guarantee still assumes exchangeable picks."
    )

    write(
        "certificates.json",
        {
            "demo": "demo-117-precertified-circuits",
            "design_space_size": len(designs),
            "calibration_records": len(cal),
            "target_coverage": target,
            "offsets": {
                name: round(value, 6) for name, value in offsets.items()
            },
            "ridge_weights": [round(value, 6) for value in weights],
            "rows": rows,
            "coverage_drop_physics_agent_1_to_16": round(
                lookup[(1, "physics", "agent_min_bound")]
                - lookup[(16, "physics", "agent_min_bound")],
                4,
            ),
            "passed": passed,
            "lesson": "A pre-run conformal bound holds for random design picks, but "
            "agent selection of the smallest bound erodes coverage as K grows. "
            "Refitting the predictor shifts the residuals; exchangeability remains "
            "the assumption behind the guarantee.",
        },
    )


if __name__ == "__main__":
    main()
