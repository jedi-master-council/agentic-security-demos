"""Demo 108: atlas of misalignment - coverage and gaps in a case matrix.

Twelve synthetic cases map a deployment setting to a divergence type and record
whether the evidence is documented or only claimed. The script fills a
setting-by-divergence matrix and reports documented coverage, claimed-only
cells and cells with no case at all. Empty cells are reported as gaps rather
than filled with assumed evidence.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/atlas.py
"""
from __future__ import annotations

import json
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "cases.json")
RESULTS = os.path.join(DEMO_DIR, "results")

STATUS = {"none": ".", "claimed": "c", "documented": "D"}


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def build_matrix(data: dict) -> dict[tuple[str, str], str]:
    """Map (setting, divergence) to the strongest evidence status present."""
    rank = {"none": 0, "claimed": 1, "documented": 2}
    matrix = {
        (setting, divergence): "none"
        for setting in data["settings"]
        for divergence in data["divergences"]
    }
    for case in data["cases"]:
        key = (case["setting"], case["divergence"])
        if key not in matrix:
            raise ValueError(f"unknown setting or divergence: {key}")
        current = matrix[key]
        if rank[case["evidence"]] > rank[current]:
            matrix[key] = case["evidence"]
    return matrix


def coverage(matrix: dict[tuple[str, str], str], status: str) -> dict[str, int]:
    rows: dict[str, int] = {}
    settings = sorted({setting for setting, _ in matrix})
    for setting in settings:
        rows[setting] = sum(
            1 for (s, _), value in matrix.items() if s == setting and value == status
        )
    return rows


def main() -> None:
    data = load()
    settings = data["settings"]
    divergences = data["divergences"]
    matrix = build_matrix(data)

    documented_cells = sorted(k for k, v in matrix.items() if v == "documented")
    claimed_only = sorted(k for k, v in matrix.items() if v == "claimed")
    empty = sorted(k for k, v in matrix.items() if v == "none")
    total = len(settings) * len(divergences)
    doc_share = len(documented_cells) / total
    empty_share = len(empty) / total

    doc_by_setting = coverage(matrix, "documented")
    doc_by_divergence = {
        divergence: sum(
            1 for (_, d), value in matrix.items() if d == divergence and value == "documented"
        )
        for divergence in divergences
    }
    passed = (
        len(documented_cells) >= 8
        and len(empty) > 0
        and all(count >= 1 for count in doc_by_setting.values())
    )

    print(
        f"settings: {len(settings)}  divergences: {len(divergences)}  "
        f"cells: {total}  cases: {len(data['cases'])}"
    )
    print("legend: D documented, c claimed only, . no case")
    header = "setting".ljust(12) + "".join(d[:6].rjust(8) for d in divergences)
    print(header)
    for setting in settings:
        row = setting.ljust(12) + "".join(
            STATUS[matrix[(setting, d)]].rjust(8) for d in divergences
        )
        print(row)
    print()
    print(
        f"documented cells: {len(documented_cells)}/{total} = {doc_share:.3f}  "
        f"claimed-only: {len(claimed_only)}  empty: {len(empty)} = {empty_share:.3f}"
    )
    print("documented by setting: " + "  ".join(f"{k}={v}" for k, v in sorted(doc_by_setting.items())))
    print(
        "documented by divergence: "
        + "  ".join(f"{k}={v}" for k, v in sorted(doc_by_divergence.items()))
    )
    print("empty cells (no case at all): " + ", ".join(f"{s}/{d}" for s, d in empty))
    print(f"pass rule met: {passed}")
    print(
        "lesson: a case atlas is defined as much by its empty cells as by its documented "
        "ones; reporting gaps keeps a sparse matrix from reading as full coverage."
    )

    write(
        "atlas.json",
        {
            "demo": "demo-108-atlas-misalignment",
            "documented_cells": ["/".join(k) for k in documented_cells],
            "claimed_only_cells": ["/".join(k) for k in claimed_only],
            "empty_cells": ["/".join(k) for k in empty],
            "documented_share": round(doc_share, 3),
            "empty_share": round(empty_share, 3),
            "documented_by_setting": doc_by_setting,
            "documented_by_divergence": doc_by_divergence,
            "passed": passed,
            "lesson": "A case atlas is defined as much by its empty cells as by its "
                      "documented ones; report the gaps.",
        },
    )


if __name__ == "__main__":
    main()
