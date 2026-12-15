#!/usr/bin/env python3
"""Check that each demo's INSTRUCTIONS.md matches the demo it documents.

For every demo folder this script:
  * runs the demo's pytest suite and reads the number of passed tests;
  * compares that with the largest `<N> passed` figure stated in INSTRUCTIONS.md;
  * checks that every `python3 student/*.py` command in INSTRUCTIONS.md exists.

Run from the repository root:
    python3 tools/check_instructions.py
Exit status is non-zero if any expectation is stale or any referenced script is missing.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ANSI = re.compile(r"\x1b\[[0-9;]*m")


def expected_passed(text: str) -> int | None:
    """Largest 'N passed' figure, ignoring fractions such as '3/5 passed'."""
    values = [int(n) for n in re.findall(r"(?<![/\d])(\d+) (?:tests? )?passed", text)]
    return max(values) if values else None


def actual_passed(demo: Path) -> tuple[int | None, int]:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/", "-q", "--tb=no"],
        cwd=demo,
        capture_output=True,
        text=True,
    )
    out = ANSI.sub("", proc.stdout + proc.stderr)
    match = re.search(r"(\d+) passed", out)
    return (int(match.group(1)) if match else None), proc.returncode


def missing_scripts(demo: Path, text: str) -> list[str]:
    refs = re.findall(r"python3?\s+(student/[A-Za-z0-9_./-]+\.py)", text)
    return sorted({ref for ref in refs if not (demo / ref).exists()})


def main() -> int:
    demos = sorted(p for p in ROOT.glob("demo-*") if p.is_dir())
    failures: list[str] = []
    checked = 0

    numbers = sorted(
        int(match.group(1))
        for demo in demos
        if (match := re.match(r"demo-(\d+)-", demo.name))
    )
    missing_numbers = [n for n in range(1, 117) if n not in numbers]
    if missing_numbers:
        failures.append(
            "demo folders missing for numbers: "
            + ", ".join(f"{n:02d}" for n in missing_numbers)
        )
    if len(demos) != 116:
        failures.append(f"expected 116 demo folders, found {len(demos)}")

    for demo in demos:
        instructions = demo / "INSTRUCTIONS.md"
        if not instructions.exists():
            failures.append(f"{demo.name}: missing INSTRUCTIONS.md")
            continue
        text = instructions.read_text()
        expected = expected_passed(text)
        missing = missing_scripts(demo, text)

        if "Where to run this" not in text:
            failures.append(f"{demo.name}: INSTRUCTIONS.md lacks the run-location note")

        for ref in missing:
            failures.append(f"{demo.name}: INSTRUCTIONS.md runs missing file {ref}")

        if expected is None:
            if missing:
                pass  # already reported
            continue

        checked += 1
        actual, code = actual_passed(demo)
        if actual is None:
            failures.append(
                f"{demo.name}: could not read a pytest summary (exit {code})"
            )
        elif actual != expected:
            failures.append(
                f"{demo.name}: INSTRUCTIONS.md says {expected} passed, suite reports {actual}"
            )

    if failures:
        print("INSTRUCTIONS check FAILED")
        for failure in failures:
            print(f"  - {failure}")
        return 1

    print(f"INSTRUCTIONS check passed: {checked} demos with a stated test count, all scripts present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
