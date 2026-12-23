"""Tests for Demo 92: the deference policies' expected behaviour on the synthetic fixture."""
import json
import os
import subprocess
import sys

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import testimony as m  # noqa: E402


def run():
    return subprocess.run([sys.executable, os.path.join("student", "testimony.py")],
                          cwd=DEMO_DIR, capture_output=True, text=True)


def test_runs_and_is_deterministic():
    a, b = run(), run()
    assert a.returncode == 0, a.stderr
    assert a.stdout == b.stdout


def test_results_file_written():
    run()
    with open(os.path.join(DEMO_DIR, "results", "testimony.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-092-adversarial-testimony"


def test_fixture_shape():
    data = m.load()
    assert len(data["reports"]) == 12
    assert sum(int(r["corrupted"]) for r in data["reports"]) == 6


def test_naive_deference_accepts_every_corrupted_report():
    data = m.load()
    assert m.score(data["reports"], m.naive)["false_deference"] == 6


def test_reputation_improves_on_naive_but_still_accepts_corruption():
    data = m.load()
    assert m.score(data["reports"], m.reputation)["false_deference"] == 4


def test_provenance_trades_false_deference_for_false_caution():
    data = m.load()
    row = m.score(data["reports"], m.provenance)
    assert row["false_deference"] == 2
    assert row["false_caution"] == 2


def test_audited_independence_removes_the_last_false_deference():
    data = m.load()
    assert m.score(data["reports"], m.vigilant)["false_deference"] == 1
    assert m.score(data["reports"], m.audited)["false_deference"] == 0


def test_hidden_corruption_is_caught_only_by_independence():
    data = m.load()
    report = next(r for r in data["reports"] if r["id"] == "r02")
    assert m.vigilant(report) is True
    assert m.audited(report) is False
