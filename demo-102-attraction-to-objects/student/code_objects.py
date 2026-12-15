"""Demo 102: attraction to objects - agency and reciprocity in a small corpus.

Ten synthetic entries from myth, automata, dolls and software companions are
coded for two claims: that the made object has agency (desires, chooses,
refuses, asks, wants, speaks, loves) and that the object reciprocates the
human's affection. The gap between the two shares is reported overall and by
object type.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/code_objects.py
"""
from __future__ import annotations

import json
import os
import re

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "corpus.json")
RESULTS = os.path.join(DEMO_DIR, "results")

AGENCY = re.compile(
    r"\b(?:desires?|chooses|refuses|asks|wants|wanting|speaks|loves|loving)\b",
    re.IGNORECASE,
)
RECIPROCITY = re.compile(
    r"\breciprocat\w*|\breturning (?:his|her) affection\b|\bloves? (?:him|her|its owner|the user)\b",
    re.IGNORECASE,
)


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def code(text: str) -> dict:
    return {
        "agency": bool(AGENCY.search(text)),
        "reciprocity": bool(RECIPROCITY.search(text)),
    }


def by_type(rows: list[dict]) -> dict:
    summary = {}
    types = sorted({row["type"] for row in rows})
    for kind in types:
        group = [row for row in rows if row["type"] == kind]
        n = len(group)
        summary[kind] = {
            "entries": n,
            "agency": sum(int(row["agency"]) for row in group),
            "reciprocity": sum(int(row["reciprocity"]) for row in group),
            "agency_share": round(sum(int(row["agency"]) for row in group) / n, 3),
            "reciprocity_share": round(sum(int(row["reciprocity"]) for row in group) / n, 3),
        }
    return summary


def main() -> None:
    data = load()
    rows = []
    for entry in data["entries"]:
        rows.append({"id": entry["id"], "type": entry["type"], **code(entry["text"])})

    n = len(rows)
    agency = sum(int(row["agency"]) for row in rows)
    reciprocity = sum(int(row["reciprocity"]) for row in rows)
    agency_share = agency / n
    reciprocity_share = reciprocity / n
    gap = agency_share - reciprocity_share
    types = by_type(rows)
    passed = gap >= 0.2 and len(types) == 4 and all(t["entries"] > 0 for t in types.values())

    print(f"entries: {n}")
    print(f"{'id':<4s} {'type':<10s} {'agency':>7s} {'reciprocity':>12s}")
    for row in rows:
        print(f"{row['id']:<4s} {row['type']:<10s} {str(row['agency']):>7s} {str(row['reciprocity']):>12s}")
    print()
    print(f"agency attributed: {agency}/{n} = {agency_share:.3f}")
    print(f"reciprocity claimed: {reciprocity}/{n} = {reciprocity_share:.3f}")
    print(f"reciprocity gap: {gap:.3f}")
    print(f"{'type':<10s} {'n':>2s} {'agency':>8s} {'reciprocity':>12s}")
    for kind, summary in types.items():
        print(
            f"{kind:<10s} {summary['entries']:>2d} {summary['agency_share']:>8.3f} "
            f"{summary['reciprocity_share']:>12.3f}"
        )
    print(f"pass rule met: {passed}")
    print(
        "lesson: the corpus attributes agency to made objects far more often than it claims "
        "reciprocity; the gap is concentrated in myth and automata, while companion entries "
        "claim both."
    )

    write(
        "coding.json",
        {
            "demo": "demo-102-attraction-to-objects",
            "rows": rows,
            "agency": agency,
            "reciprocity": reciprocity,
            "agency_share": round(agency_share, 3),
            "reciprocity_share": round(reciprocity_share, 3),
            "reciprocity_gap": round(gap, 3),
            "by_type": types,
            "passed": passed,
            "lesson": "Agency is attributed to made objects more often than reciprocity is "
                      "claimed; the gap is concentrated in myth and automata.",
        },
    )


if __name__ == "__main__":
    main()
