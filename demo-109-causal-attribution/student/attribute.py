"""Demo 109: causal attribution - Shapley values against first-cause blame.

A synthetic breach has four candidate causes and a monotone rule: the breach
occurs when a weak credential combines with either a misconfiguration or an
unpatched host. The script computes exact Shapley values by enumerating every
ordering of the causes, then compares them with a first-cause rule that blames
whichever contributing cause appears earliest in the timeline.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/attribute.py
"""
from __future__ import annotations

import json
import os
from fractions import Fraction
from itertools import permutations

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "incident.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def value_function(data: dict):
    """Coalition value: 1 when it contains a minimal winning set, else 0."""
    minimal = [frozenset(group) for group in data["minimal_winning"]]
    for group in minimal:
        unknown = group - set(data["causes"])
        if unknown:
            raise ValueError(f"unknown cause in minimal_winning: {sorted(unknown)}")

    def v(coalition: set[str]) -> int:
        return int(any(group <= coalition for group in minimal))

    return v


def shapley(data: dict) -> dict[str, Fraction]:
    """Exact Shapley value for every cause in the fixture."""
    v = value_function(data)
    causes = data["causes"]
    counts = {cause: 0 for cause in causes}
    total = 0
    for order in permutations(causes):
        total += 1
        coalition: set[str] = set()
        for cause in order:
            before = v(coalition)
            coalition.add(cause)
            counts[cause] += v(coalition) - before
    return {cause: Fraction(counts[cause], total) for cause in causes}


def first_cause_blame(data: dict) -> dict[str, Fraction]:
    """Blame goes entirely to the contributing cause earliest in the timeline."""
    present = set(data["incident_causes"])
    timeline = [cause for cause in data["timeline"] if cause in present]
    if not timeline:
        raise ValueError("incident has no contributing cause from the timeline")
    blame = {cause: Fraction(0) for cause in data["causes"]}
    blame[timeline[0]] = Fraction(1)
    return blame


def distance(left: dict[str, Fraction], right: dict[str, Fraction]) -> Fraction:
    return sum(abs(left[c] - right[c]) for c in left)


def main() -> None:
    data = load()
    causes = data["causes"]
    shap = shapley(data)
    first = first_cause_blame(data)
    l1 = distance(shap, first)
    null_players = sorted(c for c in causes if shap[c] == 0)
    top = max(causes, key=lambda c: shap[c])
    passed = (
        sum(shap.values()) == 1
        and shap["weak_credential"] > max(shap[c] for c in causes if c != "weak_credential")
        and l1 > Fraction(1, 2)
        and all(shap[c] == 0 for c in null_players)
    )

    print(f"causes: {len(causes)}  minimal winning sets: {len(data['minimal_winning'])}")
    print(f"incident causes: {', '.join(data['incident_causes'])}")
    print(f"{'cause':<16s} {'shapley':>8s} {'first_cause':>12s}")
    for cause in causes:
        print(f"{cause:<16s} {float(shap[cause]):>8.4f} {float(first[cause]):>12.4f}")
    print()
    print(f"shapley sum: {float(sum(shap.values())):.4f}")
    print(f"largest Shapley share: {top}")
    print(f"null players: {', '.join(null_players) if null_players else 'none'}")
    print(f"L1 distance from first-cause blame: {float(l1):.4f}")
    print(f"pass rule met: {passed}")
    print(
        "lesson: Shapley values split responsibility across the causes that can be pivotal; "
        "first-cause blame gives the whole incident to the earliest name on the timeline."
    )

    write(
        "attribution.json",
        {
            "demo": "demo-109-causal-attribution",
            "shapley": {c: str(shap[c]) for c in causes},
            "shapley_float": {c: round(float(shap[c]), 4) for c in causes},
            "first_cause": {c: float(first[c]) for c in causes},
            "l1_distance": round(float(l1), 4),
            "null_players": null_players,
            "passed": passed,
            "lesson": "Shapley values split responsibility across pivotal causes; first-cause "
                      "blame gives the whole incident to the earliest cause on the timeline.",
        },
    )


if __name__ == "__main__":
    main()
