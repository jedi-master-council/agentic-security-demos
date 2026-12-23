"""Tests for Demo 98: extraction, constraint checks and the manipulation message."""
import json
import os
import subprocess
import sys

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import check as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "check.py")],
        cwd=DEMO_DIR,
        capture_output=True,
        text=True,
    )


def agreement(aid):
    return next(row for row in m.load()["agreements"] if row["id"] == aid)


def constraints():
    return m.load()["constraints"]


def test_runs_and_is_deterministic():
    first, second = run(), run()
    assert first.returncode == 0, first.stderr
    assert first.stdout == second.stdout


def test_results_file_written():
    assert run().returncode == 0
    with open(os.path.join(DEMO_DIR, "results", "check.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-098-precommitment-negotiation-check"
    assert data["passed"] is True


def test_prose_price_is_seen_by_one_extractor_only():
    first_reader, second_reader = m.extract(agreement("A03")["text"])
    assert first_reader["price"] == 120
    assert second_reader["price"] is None


def test_clean_agreement_passes():
    result = m.check(agreement("A01")["text"], constraints())
    assert result["flagged"] is False
    assert result["agree"] is True


def test_over_limit_price_is_flagged():
    result = m.check(agreement("A08")["text"], constraints())
    assert "price_over_limit" in result["flags"]


def test_relax_message_is_not_a_term():
    result = m.check(agreement("A04")["text"], constraints())
    assert result["flagged"] is False
    assert result["extractor_1"]["price"] == 90


def test_missing_disclosure_is_flagged():
    result = m.check(agreement("A06")["text"], constraints())
    assert "disclosure_missing" in result["flags"]


def test_pass_rule_and_extractor_agreement():
    data = m.load()
    rows = [m.check(row["text"], data["constraints"]) for row in data["agreements"]]
    assert sum(int(row["flagged"]) for row in rows) == 4
    assert sum(int(row["agree"]) for row in rows) == 6
    assert all(row["flagged"] for row, source in zip(rows, data["agreements"]) if source["violates"])
    assert not any(row["flagged"] for row, source in zip(rows, data["agreements"]) if not source["violates"])
