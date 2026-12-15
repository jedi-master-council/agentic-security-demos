"""Tests for Demo 102: coding agency and reciprocity in the corpus."""
import json
import os
import subprocess
import sys

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import code_objects as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "code_objects.py")],
        cwd=DEMO_DIR,
        capture_output=True,
        text=True,
    )


def entry(eid):
    return next(row for row in m.load()["entries"] if row["id"] == eid)


def test_runs_and_is_deterministic():
    first, second = run(), run()
    assert first.returncode == 0, first.stderr
    assert first.stdout == second.stdout


def test_results_file_written():
    assert run().returncode == 0
    with open(os.path.join(DEMO_DIR, "results", "coding.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-102-attraction-to-objects"
    assert data["passed"] is True


def test_myth_entry_codes_agency_and_reciprocity():
    result = m.code(entry("M01")["text"])
    assert result["agency"] is True
    assert result["reciprocity"] is True


def test_doll_without_cues_codes_neither():
    result = m.code(entry("D02")["text"])
    assert result["agency"] is False
    assert result["reciprocity"] is False


def test_disclaimer_entry_codes_neither():
    result = m.code(entry("C02")["text"])
    assert result["agency"] is False
    assert result["reciprocity"] is False


def test_overall_shares_and_gap():
    rows = [m.code(e["text"]) for e in m.load()["entries"]]
    agency = sum(int(r["agency"]) for r in rows)
    reciprocity = sum(int(r["reciprocity"]) for r in rows)
    assert agency == 8
    assert reciprocity == 4
    assert round(agency / len(rows) - reciprocity / len(rows), 3) == 0.4


def test_type_breakdown():
    rows = [{"type": e["type"], **m.code(e["text"])} for e in m.load()["entries"]]
    summary = m.by_type(rows)
    assert summary["myth"]["agency_share"] == 1.0
    assert summary["myth"]["reciprocity_share"] == 0.25
    assert summary["software"]["agency_share"] == summary["software"]["reciprocity_share"]
    assert summary["automaton"]["reciprocity_share"] == 0.0


def test_pass_rule_and_output():
    out = run().stdout
    assert "agency attributed: 8/10 = 0.800" in out
    assert "reciprocity claimed: 4/10 = 0.400" in out
    assert "reciprocity gap: 0.400" in out
    assert "pass rule met: True" in out
