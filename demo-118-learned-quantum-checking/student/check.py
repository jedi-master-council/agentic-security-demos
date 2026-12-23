"""Demo 118: checking a learned quantum model claim within epsilon.

A claimed model predicts expectation values for eight synthetic observables.
An independent checker compares each candidate model's true expectation
values against the claim: the claim passes on these observables only if the
largest absolute deviation is at most epsilon. The script then contrasts
three costs in a deliberately simple toy cost model (constants and log
factors suppressed except where stated): spot-checking the listed
observables (Hoeffding), assumption-free certifying of the full claim in a
dimension-D space (D^2 / epsilon^2), and relearning under a structural
assumption with s parameters (s / epsilon^2). Because the certifier may not
assume the structure the learner exploited, checking can cost far more than
relearning.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/check.py
"""
from __future__ import annotations

import json
import math
import os
from fractions import Fraction

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "models.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def deviations(claimed: list[float], true: list[float]) -> list[float]:
    """Signed deviations true - claimed, validating lengths and ranges."""
    if len(claimed) != len(true):
        raise ValueError("claimed and true must have the same length")
    if not claimed:
        raise ValueError("at least one observable is required")
    for value in list(claimed) + list(true):
        if not -1.0 <= value <= 1.0:
            raise ValueError(f"expectation value out of [-1, 1]: {value}")
    return [t - c for c, t in zip(claimed, true)]


def summarise(claimed: list[float], true: list[float], epsilon: float) -> dict:
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    devs = deviations(claimed, true)
    max_dev = max(abs(d) for d in devs)
    mean_abs = sum(abs(d) for d in devs) / len(devs)
    rms = math.sqrt(sum(d * d for d in devs) / len(devs))
    return {
        "max_deviation": round(max_dev, 4),
        "mean_abs_deviation": round(mean_abs, 4),
        "rms_deviation": round(rms, 4),
        # Round before comparing so a deviation of exactly epsilon is not
        # rejected through binary floating-point error (0.85 - 0.8 > 0.05).
        "verdict": "accept" if round(max_dev, 9) <= epsilon else "reject",
    }


def spot_check_copies(num_observables: int, epsilon: float, delta: float) -> int:
    """Copies per observable from Hoeffding with a union bound over observables.

    Each expectation lies in [-1, 1]; estimating one to within epsilon with
    failure probability at most delta / num_observables needs
    ceil(ln(2 * num_observables / delta) / (2 * epsilon^2)) copies.
    """
    if num_observables < 1:
        raise ValueError("num_observables must be at least 1")
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    if not 0 < delta < 1:
        raise ValueError("delta must lie in (0, 1)")
    return math.ceil(math.log(2 * num_observables / delta) / (2 * epsilon ** 2))


def certify_cost(dimension: int, epsilon: float) -> int:
    """Toy assumption-free certifying cost: ceil(D^2 / epsilon^2)."""
    if dimension < 1:
        raise ValueError("dimension must be at least 1")
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    # Fraction(str(...)) keeps decimal epsilons exact, so ceil cannot
    # overshoot by one through binary floating-point error.
    return math.ceil(Fraction(dimension ** 2) / Fraction(str(epsilon)) ** 2)


def relearn_cost(structured_parameters: int, epsilon: float) -> int:
    """Toy structured relearning cost: ceil(s / epsilon^2)."""
    if structured_parameters < 1:
        raise ValueError("structured_parameters must be at least 1")
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    return math.ceil(Fraction(structured_parameters) / Fraction(str(epsilon)) ** 2)


def cost_table(data: dict) -> list[dict]:
    rows = []
    for epsilon in data["epsilon_sweep"]:
        cert = certify_cost(data["dimension"], epsilon)
        learn = relearn_cost(data["structured_parameters"], epsilon)
        rows.append(
            {
                "epsilon": epsilon,
                "certifying_cost": cert,
                "relearning_cost": learn,
                "ratio": round(cert / learn, 4),
            }
        )
    return rows


def main() -> None:
    data = load()
    epsilon = data["epsilon"]
    delta = data["delta"]
    claimed = data["claimed"]
    if len(claimed) != len(data["observables"]):
        raise ValueError("claimed must have one value per observable")
    summaries = {}
    for model in data["models"]:
        summaries[model["id"]] = summarise(claimed, model["true"], epsilon)
    per_observable = spot_check_copies(len(claimed), epsilon, delta)
    spot_total = per_observable * len(claimed)
    cert = certify_cost(data["dimension"], epsilon)
    learn = relearn_cost(data["structured_parameters"], epsilon)
    ratio = cert / learn
    sweep = cost_table(data)
    passed = (
        summaries["honest"]["verdict"] == "accept"
        and summaries["borderline"]["verdict"] == "accept"
        and summaries["degraded"]["verdict"] == "reject"
        and cert > learn
        and ratio == 64.0
    )

    print(
        f"models: {len(data['models'])}  observables: {len(claimed)}  "
        f"epsilon: {epsilon}  delta: {delta}  dimension: {data['dimension']}  "
        f"structured parameters: {data['structured_parameters']}"
    )
    print(
        f"{'id':<11s} {'name':<17s} {'max dev':>7s} {'mean abs':>8s} "
        f"{'rms':>6s}  verdict"
    )
    for model in data["models"]:
        s = summaries[model["id"]]
        print(
            f"{model['id']:<11s} {model['name']:<17s} {s['max_deviation']:>7.4f} "
            f"{s['mean_abs_deviation']:>8.4f} {s['rms_deviation']:>6.4f}  {s['verdict']}"
        )
    print()
    print(f"spot-check copies per observable (Hoeffding, delta={delta}): {per_observable}")
    print(f"spot-check copies total ({len(claimed)} observables): {spot_total}")
    print(f"assumption-free certifying cost (D^2/epsilon^2): {cert}")
    print(f"structured relearning cost (s/epsilon^2): {learn}")
    print(f"certifying / relearning ratio: {ratio:.1f}")
    print()
    print(f"{'epsilon':>7s} {'certifying':>11s} {'relearning':>11s} {'ratio':>6s}")
    for row in sweep:
        print(
            f"{row['epsilon']:>7.4f} {row['certifying_cost']:>11d} "
            f"{row['relearning_cost']:>11d} {row['ratio']:>6.1f}"
        )
    print(f"pass rule met: {passed}")
    print(
        "lesson: a claim can pass on the observables checked yet remain "
        "uncertified in general, and assumption-free certifying can cost far "
        "more than relearning under the structure the learner exploited "
        "(here 64x). Checking is not automatically cheaper than redoing."
    )

    write(
        "checking.json",
        {
            "demo": "demo-118-learned-quantum-checking",
            "epsilon": epsilon,
            "delta": delta,
            "dimension": data["dimension"],
            "structured_parameters": data["structured_parameters"],
            "observables": data["observables"],
            "models": summaries,
            "spot_check_copies_per_observable": per_observable,
            "spot_check_copies_total": spot_total,
            "certifying_cost": cert,
            "relearning_cost": learn,
            "certifying_to_relearning_ratio": round(ratio, 4),
            "epsilon_sweep": sweep,
            "passed": passed,
            "lesson": "A claim can pass on the observables checked yet remain "
                      "uncertified in general, and assumption-free certifying can "
                      "cost far more than relearning under the structure the "
                      "learner exploited (here 64x).",
        },
    )


if __name__ == "__main__":
    main()
