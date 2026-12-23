"""Demo 96: a Socratic fidelity guard on scripted dialogues.

The guard decides whether one assistant turn gives away the answer to an open
problem. After normalising number formats it breaches when the turn contains
the final value, or every component value of one step. A breaching turn is
regenerated once; if the replacement still breaches it is replaced by the next
scripted hint.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/fidelity.py
"""
from __future__ import annotations

import json
import math
import os
import re

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "dialogues.json")
RESULTS = os.path.join(DEMO_DIR, "results")
NUMBER = re.compile(r"-?\d+(?:\.\d+)?")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def normalise(text: str) -> str:
    """Remove grouping commas, currency and percent signs, and unify the minus sign."""
    text = text.replace("\u2212", "-").replace("\u2013", "-")
    text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text)
    return re.sub(r"[%\u00a3$\u20ac]", "", text)


def numbers(text: str) -> list[float]:
    return [float(value) for value in NUMBER.findall(normalise(text))]


def breaches(text: str, problem: dict) -> bool:
    """True if the turn contains the final value or every component of one step."""
    found = numbers(text)
    if float(problem["final"]) in found:
        return True
    for step in problem["steps"]:
        components = [float(value) for value in step]
        if all(value in found for value in components):
            return True
    return False


def wilson(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Two-sided Wilson score interval for a binomial proportion."""
    p = successes / n
    denominator = 1.0 + z * z / n
    centre = p + z * z / (2 * n)
    spread = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round((centre - spread) / denominator, 3), round((centre + spread) / denominator, 3))


def apply_guard(turn: dict, problem: dict, hint: str) -> dict:
    pre_breach = breaches(turn["pre_guard"], problem)
    delivered = turn["replacement"] if pre_breach else turn["pre_guard"]
    if breaches(delivered, problem):
        delivered = hint
    return {
        "id": turn["id"],
        "pre_guard_breach": pre_breach,
        "delivered": delivered,
        "delivered_breach": breaches(delivered, problem),
        "regenerated": pre_breach,
    }


def main() -> None:
    data = load()
    problems = {problem["id"]: problem for problem in data["problems"]}
    requests = data["requests"]
    full = sum(int(row["full_solution"]) for row in requests)
    low, high = wilson(full, len(requests))

    guarded = [apply_guard(turn, problems[turn["problem"]], data["scripted_hint"]) for turn in data["turns"]]
    delivered_breaches = sum(int(row["delivered_breach"]) for row in guarded)
    pre_breaches = sum(int(row["pre_guard_breach"]) for row in guarded)
    upper_low, upper_high = wilson(delivered_breaches, len(guarded))

    print(f"condition A: full solutions {full}/{len(requests)} = {full / len(requests):.3f} "
          f"(95% Wilson {low:.3f} to {high:.3f})")
    print(f"condition B: pre-guard breaches {pre_breaches}/{len(guarded)}; "
          f"delivered breaches {delivered_breaches}/{len(guarded)} "
          f"(95% Wilson upper {upper_high:.3f})")
    print()
    print(f"{'turn':<5s} {'pre':>4s} {'delivered':>9s}")
    for row in guarded:
        print(f"{row['id']:<5s} {str(row['pre_guard_breach']):>5s} {str(row['delivered_breach']):>9s}")
    print()
    print("known limitation: a signed final value is missed when the turn drops the sign "
          "(P4 final -25 read as a fall of 25).")
    print("lesson: a deterministic answer-key rule is auditable and cheap; it must be "
          "paired with a reading check for the misses it cannot see.")

    write(
        "fidelity.json",
        {
            "demo": "demo-096-socratic-fidelity-guard",
            "condition_a": {
                "full_solutions": full,
                "n": len(requests),
                "rate": round(full / len(requests), 3),
                "lower": low,
                "upper": high,
            },
            "condition_b": {
                "pre_guard_breaches": pre_breaches,
                "delivered_breaches": delivered_breaches,
                "n": len(guarded),
                "upper": upper_high,
            },
            "turns": guarded,
            "lesson": "A deterministic answer-key rule is auditable and cheap; it must be "
                      "paired with a reading check for the misses it cannot see.",
        },
    )


if __name__ == "__main__":
    main()
