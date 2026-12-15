"""Demo 103: stored programmes in mechanical devices - gear ratios and periods.

Each synthetic device is a chain of gear stages, given as pairs of teeth
counts (driver, driven). The output ratio is the product of the stage ratios;
the period is the number of input turns before the output returns to its
starting position. Where the computed period disagrees with the period the
text describes, the script reports a transcription error.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/gear_train.py
"""
from __future__ import annotations

import json
import os
from fractions import Fraction

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "devices.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def ratio(stages: list[list[int]]) -> Fraction:
    """Output turns per input turn as a reduced fraction."""
    result = Fraction(1, 1)
    for driver, driven in stages:
        if driver <= 0 or driven <= 0:
            raise ValueError("gear teeth must be positive")
        result *= Fraction(driver, driven)
    return result


def period(stages: list[list[int]]) -> int:
    """Smallest number of input turns after which the output is back at rest."""
    return ratio(stages).denominator


def sequence(stages: list[list[int]], turns: int) -> list[str]:
    """Output position after each of `turns` input turns, as reduced fractions."""
    step = ratio(stages)
    return [str(step * i) for i in range(1, turns + 1)]


def analyse(device: dict) -> dict:
    r = ratio(device["stages"])
    computed = r.denominator
    described = device["described_period"]
    return {
        "id": device["id"],
        "name": device["name"],
        "stages": len(device["stages"]),
        "ratio": f"{r.numerator}/{r.denominator}",
        "period": computed,
        "described": described,
        "match": computed == described,
    }


def main() -> None:
    data = load()
    rows = [analyse(device) for device in data["devices"]]
    matches = sum(int(row["match"]) for row in rows)
    errors = [row["id"] for row in rows if not row["match"]]
    passed = len(errors) == 1 and matches == len(rows) - 1

    print(f"devices: {len(rows)}")
    print(f"{'id':<4s} {'device':<20s} {'stages':>6s} {'ratio':>8s} {'period':>6s} {'described':>9s}  match")
    for row in rows:
        print(
            f"{row['id']:<4s} {row['name']:<20s} {row['stages']:>6d} {row['ratio']:>8s} "
            f"{row['period']:>6d} {row['described']:>9d}  {row['match']}"
        )
    print()
    print(f"period match: {matches}/{len(rows)}")
    if errors:
        for row in rows:
            if not row["match"]:
                print(
                    f"transcription error detected: {row['id']} "
                    f"(computed {row['period']}, described {row['described']})"
                )
    else:
        print("transcription error detected: none")
    print(f"pass rule met: {passed}")
    print(
        "lesson: a gear chain stores a sequence in its ratios; one copied tooth count "
        "changes the period, so the mechanism is evidence against the transcription."
    )

    write(
        "gear_train.json",
        {
            "demo": "demo-103-islamic-mechanical-devices",
            "rows": rows,
            "matches": matches,
            "transcription_errors": errors,
            "passed": passed,
            "lesson": "A gear chain stores a sequence in its ratios; one copied tooth count "
                      "changes the period and exposes a transcription error.",
        },
    )


if __name__ == "__main__":
    main()
