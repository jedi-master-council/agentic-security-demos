"""Demo 94: non-LLM baselines under leave-one-presentation-out evaluation.

Three deterministic baseline simulators predict each held-out presentation from
the other two. The metric is the size-weighted total variation distance (TVD)
between predicted and observed final-result distributions within four
demographic cells. A sampling floor shows the distance a perfect simulator
would still carry at this cell size.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/baselines.py
"""
from __future__ import annotations

import json
import os
import random
from collections import Counter

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "fixtures.json")
RESULTS = os.path.join(DEMO_DIR, "results")
FINALS = ("fail", "pass", "withdraw")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def cell_dist(rows: list[dict], cell: str) -> dict[str, float]:
    """Observed final-result distribution in one demographic cell."""
    counts = Counter(row["final"] for row in rows if row["cell"] == cell)
    total = sum(counts.values())
    return {key: value / total for key, value in counts.items()} if total else {}


def tvd(left: dict[str, float], right: dict[str, float]) -> float:
    """Total variation distance between two categorical distributions."""
    keys = set(left) | set(right)
    return round(0.5 * sum(abs(left.get(k, 0.0) - right.get(k, 0.0)) for k in keys), 3)


def majority(rows: list[dict]) -> str:
    """Most common final result, with a fixed alphabetical tie-break."""
    counts = Counter(row["final"] for row in rows)
    return max(FINALS, key=lambda value: (counts.get(value, 0), -FINALS.index(value)))


def predict(kind: str, learner: dict, training: list[dict]) -> str:
    same_cell = [row for row in training if row["cell"] == learner["cell"]]
    if kind == "persistence":
        donor = max(same_cell, key=lambda row: row["id"])
        return donor["final"]
    if kind == "majority":
        return majority(same_cell)
    if kind == "global":
        return majority(training)
    raise ValueError(f"unknown baseline: {kind}")


def evaluate(data: dict) -> dict[str, float]:
    learners = data["learners"]
    scores: dict[str, list[float]] = {kind: [] for kind in data["baselines"]}
    for presentation in data["presentations"]:
        held_out = [row for row in learners if row["presentation"] == presentation]
        training = [row for row in learners if row["presentation"] != presentation]
        observed = {cell: cell_dist(held_out, cell) for cell in data["cells"]}
        for kind in data["baselines"]:
            distance = 0.0
            for cell in data["cells"]:
                cell_rows = [row for row in held_out if row["cell"] == cell]
                predicted = Counter(predict(kind, row, training) for row in cell_rows)
                total = sum(predicted.values())
                pred_dist = {key: value / total for key, value in predicted.items()}
                distance += (len(cell_rows) / len(held_out)) * tvd(pred_dist, observed[cell])
            scores[kind].append(distance)
    return {kind: round(sum(values) / len(values), 3) for kind, values in scores.items()}


def sampling_floor(data: dict, reps: int = 200, seed: int = 94) -> float:
    """Mean TVD of a perfect simulator that draws from each cell's observed distribution."""
    rng = random.Random(seed)
    learners = data["learners"]
    distances: list[float] = []
    for presentation in data["presentations"]:
        held_out = [row for row in learners if row["presentation"] == presentation]
        for cell in data["cells"]:
            cell_rows = [row for row in held_out if row["cell"] == cell]
            observed = cell_dist(held_out, cell)
            values = list(observed)
            weights = [observed[value] for value in values]
            for _ in range(reps):
                draw = Counter(rng.choices(values, weights=weights, k=len(cell_rows)))
                total = sum(draw.values())
                simulated = {key: value / total for key, value in draw.items()}
                distances.append(tvd(simulated, observed))
    return round(sum(distances) / len(distances), 3)


def main() -> None:
    data = load()
    baselines = evaluate(data)
    floor = sampling_floor(data)
    ranked = sorted(baselines.items(), key=lambda item: item[1])

    print(f"learners: {len(data['learners'])}  presentations: {len(data['presentations'])}")
    print(f"{'baseline':<14s} {'mean TVD':>9s}")
    for kind, value in baselines.items():
        print(f"{kind:<14s} {value:>9.3f}")
    print(f"{'sampling floor':<14s} {floor:>9.3f}")
    print()
    print(f"best baseline: {ranked[0][0]} ({ranked[0][1]:.3f})")
    print("lesson: pooling every presentation hides cell composition; a cell-level majority "
          "beats copying a donor and beats one global answer.")

    write(
        "baselines.json",
        {
            "demo": "demo-094-nonllm-baselines-lobo",
            "metric": "size-weighted total variation distance",
            "baselines": baselines,
            "floor": floor,
            "ranked": [name for name, _ in ranked],
            "lesson": "Pooling every presentation hides cell composition; a cell-level majority "
                      "beats copying a donor and beats one global answer.",
        },
    )


if __name__ == "__main__":
    main()
