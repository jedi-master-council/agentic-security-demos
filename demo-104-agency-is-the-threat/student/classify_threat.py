"""Demo 104: agency is the threat, not statistical models.

Twelve synthetic systems carry a model scale, a goal-directed flag, a list of
actions and a reference threat label. Two classifiers are compared: one reads
goal-directed action, the other reads model scale. The script reports each
classifier's accuracy and confusion counts.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/classify_threat.py
"""
from __future__ import annotations

import json
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "systems.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def agency_rule(system: dict) -> str:
    """High when the system pursues a goal and can act on it."""
    return "high" if system["goal_directed"] and len(system["actions"]) > 0 else "low"


def scale_rule(system: dict) -> str:
    """High when the model is large, regardless of what it can do."""
    return "high" if system["model_scale"] == "large" else "low"


def confusion(rows: list[dict], predicted: str) -> dict:
    tp = sum(1 for r in rows if r["label"] == "high" and r[predicted] == "high")
    fp = sum(1 for r in rows if r["label"] == "low" and r[predicted] == "high")
    fn = sum(1 for r in rows if r["label"] == "high" and r[predicted] == "low")
    tn = sum(1 for r in rows if r["label"] == "low" and r[predicted] == "low")
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn, "correct": tp + tn}


def main() -> None:
    data = load()
    rows = []
    for system in data["systems"]:
        rows.append(
            {
                "id": system["id"],
                "name": system["name"],
                "scale": system["model_scale"],
                "goal_directed": system["goal_directed"],
                "actions": len(system["actions"]),
                "label": system["label"],
                "agency": agency_rule(system),
                "scale_rule": scale_rule(system),
            }
        )

    n = len(rows)
    agency_cm = confusion(rows, "agency")
    scale_cm = confusion(rows, "scale_rule")
    agency_acc = agency_cm["correct"] / n
    scale_acc = scale_cm["correct"] / n
    passed = agency_acc > scale_acc and agency_cm["fp"] == 0

    print(f"systems: {n}")
    print(f"{'id':<4s} {'scale':<6s} {'goal':>5s} {'actions':>7s} {'label':<5s} {'agency':<7s} scale_rule")
    for row in rows:
        print(
            f"{row['id']:<4s} {row['scale']:<6s} {str(row['goal_directed']):>5s} "
            f"{row['actions']:>7d} {row['label']:<5s} {row['agency']:<7s} {row['scale_rule']}"
        )
    print()
    print(f"agency classifier accuracy: {agency_cm['correct']}/{n} = {agency_acc:.3f}")
    print(f"scale classifier accuracy: {scale_cm['correct']}/{n} = {scale_acc:.3f}")
    print(
        f"confusion (agency): tp={agency_cm['tp']} fp={agency_cm['fp']} "
        f"fn={agency_cm['fn']} tn={agency_cm['tn']}"
    )
    print(
        f"confusion (scale): tp={scale_cm['tp']} fp={scale_cm['fp']} "
        f"fn={scale_cm['fn']} tn={scale_cm['tn']}"
    )
    print(f"pass rule met: {passed}")
    print(
        "lesson: threat attribution in this fixture tracks goal-directed action, not model "
        "scale; a large passive model is labelled low, and a small planner without "
        "actuators is the one case the action rule misses."
    )

    write(
        "threats.json",
        {
            "demo": "demo-104-agency-is-the-threat",
            "rows": rows,
            "agency_correct": agency_cm["correct"],
            "scale_correct": scale_cm["correct"],
            "agency_accuracy": round(agency_acc, 3),
            "scale_accuracy": round(scale_acc, 3),
            "agency_confusion": agency_cm,
            "scale_confusion": scale_cm,
            "passed": passed,
            "lesson": "Threat attribution tracks goal-directed action rather than model scale; "
                      "a large passive model is labelled low.",
        },
    )


if __name__ == "__main__":
    main()
