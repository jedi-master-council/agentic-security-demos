"""Tests for Demo 107: coordination detection, reach and correction."""
import json
import os
import subprocess
import sys

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import simulate as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "simulate.py")],
        cwd=DEMO_DIR,
        capture_output=True,
        text=True,
    )


def rows():
    data = m.load()
    return {
        claim: m.analyse_claim(claim, data["posts"], data["min_accounts"])
        for claim in sorted({p["claim"] for p in data["posts"]})
    }


def test_runs_and_is_deterministic():
    first, second = run(), run()
    assert first.returncode == 0, first.stderr
    assert first.stdout == second.stdout


def test_results_file_written():
    assert run().returncode == 0
    with open(os.path.join(DEMO_DIR, "results", "campaign.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-107-disinformation-attacks"
    assert data["passed"] is True


def test_same_bucket_three_accounts_is_coordinated():
    c01 = rows()["C01"]
    assert c01["coordinated"] is True
    assert c01["max_accounts_in_bucket"] == 3
    assert c01["coordinated_reach"] == 1200
    assert c01["correction_reach"] == 200


def test_two_accounts_is_not_coordinated():
    c02 = rows()["C02"]
    assert c02["coordinated"] is False
    assert c02["coordinated_reach"] == 0


def test_same_accounts_across_buckets_are_not_coordinated():
    c04 = rows()["C04"]
    assert c04["coordinated"] is False
    assert c04["max_accounts_in_bucket"] == 1


def test_four_accounts_in_one_bucket_and_two_corrections():
    c03 = rows()["C03"]
    assert c03["coordinated"] is True
    assert c03["max_accounts_in_bucket"] == 4
    assert c03["coordinated_reach"] == 2000
    assert c03["correction_reach"] == 450


def test_totals_and_shift_indices():
    all_rows = rows()
    total = sum(r["coordinated_reach"] for r in all_rows.values())
    correction = sum(r["correction_reach"] for r in all_rows.values())
    assert total == 5150
    assert correction == 650
    assert all_rows["C05"]["shift_index"] == 1.95
    assert all_rows["C01"]["shift_index"] == 0.6


def test_pass_rule_and_output():
    out = run().stdout
    assert "coordinated claims: 3/5" in out
    assert "coordinated reach: 5150  correction reach: 650" in out
    assert "shift index with corrections: 3.165 (reduction 0.385)" in out
    assert "pass rule met: True" in out
