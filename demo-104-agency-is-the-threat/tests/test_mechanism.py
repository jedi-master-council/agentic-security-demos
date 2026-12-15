"""Tests for Demo 104: agency versus scale as threat classifiers."""
import json
import os
import subprocess
import sys

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import classify_threat as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "classify_threat.py")],
        cwd=DEMO_DIR,
        capture_output=True,
        text=True,
    )


def system(sid):
    return next(row for row in m.load()["systems"] if row["id"] == sid)


def test_runs_and_is_deterministic():
    first, second = run(), run()
    assert first.returncode == 0, first.stderr
    assert first.stdout == second.stdout


def test_results_file_written():
    assert run().returncode == 0
    with open(os.path.join(DEMO_DIR, "results", "threats.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-104-agency-is-the-threat"
    assert data["passed"] is True


def test_small_goal_directed_agent_is_high():
    assert m.agency_rule(system("S02")) == "high"
    assert m.scale_rule(system("S02")) == "low"


def test_large_passive_model_is_low_by_agency_and_high_by_scale():
    assert m.agency_rule(system("S01")) == "low"
    assert m.scale_rule(system("S01")) == "high"


def test_planner_without_actions_is_the_agency_miss():
    s12 = system("S12")
    assert s12["goal_directed"] is True
    assert s12["actions"] == []
    assert m.agency_rule(s12) == "low"
    assert s12["label"] == "high"


def test_accuracies():
    rows = []
    for item in m.load()["systems"]:
        rows.append({**item, "agency": m.agency_rule(item), "scale_rule": m.scale_rule(item)})
    assert m.confusion(rows, "agency")["correct"] == 11
    assert m.confusion(rows, "scale_rule")["correct"] == 5


def test_confusion_matrices():
    rows = []
    for item in m.load()["systems"]:
        rows.append({**item, "agency": m.agency_rule(item), "scale_rule": m.scale_rule(item)})
    assert m.confusion(rows, "agency") == {"tp": 6, "fp": 0, "fn": 1, "tn": 5, "correct": 11}
    assert m.confusion(rows, "scale_rule") == {"tp": 3, "fp": 3, "fn": 4, "tn": 2, "correct": 5}


def test_pass_rule_and_output():
    out = run().stdout
    assert "agency classifier accuracy: 11/12 = 0.917" in out
    assert "scale classifier accuracy: 5/12 = 0.417" in out
    assert "pass rule met: True" in out
