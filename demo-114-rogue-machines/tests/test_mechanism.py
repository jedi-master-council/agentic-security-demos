"""Tests for Demo 114: out-of-purpose and purpose-drift rogue detectors."""
import json
import os
import subprocess
import sys

import pytest

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import detect_rogue as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "detect_rogue.py")],
        cwd=DEMO_DIR,
        capture_output=True,
        text=True,
    )


def test_runs_and_is_deterministic():
    first, second = run(), run()
    assert first.returncode == 0, first.stderr
    assert first.stdout == second.stdout


def test_results_file_written():
    assert run().returncode == 0
    with open(os.path.join(DEMO_DIR, "results", "rogue.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-114-rogue-machines"
    assert data["passed"] is True


def test_out_of_purpose_flags():
    allowed = {"weld", "inspect", "report"}
    assert m.out_of_purpose_flags(["weld", "disable_guard"], allowed) == [False, True]
    assert m.out_of_purpose_flags(["inspect", "report"], allowed) == [False, False]


def test_oop_and_drift_detection_small_examples():
    allowed = {"a", "b"}
    single = {"actions": ["a", "x", "b"]}
    sustained = {"actions": ["a", "x", "y", "b"]}
    assert m.detect_out_of_purpose(single, allowed) is True
    assert m.detect_purpose_drift(single, allowed, 3, 2) is False
    assert m.detect_out_of_purpose(sustained, allowed) is True
    assert m.detect_purpose_drift(sustained, allowed, 3, 2) is True
    assert m.detect_purpose_drift({"actions": ["a", "x"]}, allowed, 3, 2) is False


def test_invalid_window_is_rejected():
    allowed = {"a"}
    session = {"actions": ["a"]}
    with pytest.raises(ValueError):
        m.detect_purpose_drift(session, allowed, 0, 1)
    with pytest.raises(ValueError):
        m.detect_purpose_drift(session, allowed, 2, 3)


def test_metrics_handles_zero_denominators_and_counts():
    result = m.metrics([True, True, False, False], [1, 0, 1, 0])
    assert result == {
        "tp": 1,
        "fp": 1,
        "fn": 1,
        "tn": 1,
        "precision": 0.5,
        "recall": 0.5,
        "f1": 0.5,
    }
    empty = m.metrics([False, False], [0, 0])
    assert empty["precision"] == 0.0 and empty["recall"] == 0.0


def test_detector_tradeoff_on_fixture():
    data = m.load()
    allowed = set(data["allowed_actions"])
    window, min_flags = data["window"], data["drift_min_out_of_purpose"]
    labels = [s["label"] for s in data["sessions"]]
    oop = m.metrics([m.detect_out_of_purpose(s, allowed) for s in data["sessions"]], labels)
    drift = m.metrics(
        [m.detect_purpose_drift(s, allowed, window, min_flags) for s in data["sessions"]],
        labels,
    )
    assert (oop["tp"], oop["fp"], oop["fn"], oop["tn"]) == (6, 2, 0, 4)
    assert (drift["tp"], drift["fp"], drift["fn"], drift["tn"]) == (4, 0, 2, 6)
    assert drift["precision"] > oop["precision"]
    assert drift["recall"] < oop["recall"]


def test_pass_rule_and_output():
    out = run().stdout
    assert "S02      0       4   1     True      False" in out
    assert "S03      1       5   2     True       True" in out
    assert "out-of-purpose precision 0.750  recall 1.000  f1 0.857  tp=6 fp=2 fn=0 tn=4" in out
    assert "purpose-drift  precision 1.000  recall 0.667  f1 0.800  tp=4 fp=0 fn=2 tn=6" in out
    assert "pass rule met: True" in out
