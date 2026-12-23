"""Tests for Demo 118: checking a learned quantum model claim within epsilon."""
import json
import os
import subprocess
import sys

import pytest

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


def test_runs_and_is_deterministic():
    first, second = run(), run()
    assert first.returncode == 0, first.stderr
    assert first.stdout == second.stdout


def test_results_file_written():
    assert run().returncode == 0
    with open(os.path.join(DEMO_DIR, "results", "checking.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-118-learned-quantum-checking"
    assert data["passed"] is True
    assert data["certifying_cost"] == 1638400
    assert data["relearning_cost"] == 25600


def test_deviations_and_validation():
    devs = m.deviations([0.8, -0.2], [0.82, -0.32])
    assert [round(d, 4) for d in devs] == [0.02, -0.12]
    with pytest.raises(ValueError):
        m.deviations([0.8], [0.8, 0.1])
    with pytest.raises(ValueError):
        m.deviations([1.2], [0.8])
    with pytest.raises(ValueError):
        m.deviations([], [])


def test_honest_and_borderline_accepted():
    data = m.load()
    models = {model["id"]: model for model in data["models"]}
    honest = m.summarise(data["claimed"], models["honest"]["true"], data["epsilon"])
    assert honest == {
        "max_deviation": 0.03,
        "mean_abs_deviation": 0.0175,
        "rms_deviation": 0.02,
        "verdict": "accept",
    }
    borderline = m.summarise(
        data["claimed"], models["borderline"]["true"], data["epsilon"]
    )
    assert borderline["max_deviation"] == 0.05
    assert borderline["mean_abs_deviation"] == 0.0225
    assert borderline["rms_deviation"] == 0.0274
    assert borderline["verdict"] == "accept"


def test_degraded_rejected():
    data = m.load()
    models = {model["id"]: model for model in data["models"]}
    degraded = m.summarise(data["claimed"], models["degraded"]["true"], data["epsilon"])
    assert degraded == {
        "max_deviation": 0.15,
        "mean_abs_deviation": 0.095,
        "rms_deviation": 0.1006,
        "verdict": "reject",
    }
    with pytest.raises(ValueError):
        m.summarise(data["claimed"], models["honest"]["true"], 0.0)


def test_spot_check_copies():
    assert m.spot_check_copies(8, 0.05, 0.05) == 1154
    assert m.spot_check_copies(8, 0.05, 0.05) * 8 == 9232
    with pytest.raises(ValueError):
        m.spot_check_copies(8, 0.05, 1.0)
    with pytest.raises(ValueError):
        m.spot_check_copies(0, 0.05, 0.05)


def test_certifying_costs_more_than_relearning():
    assert m.certify_cost(64, 0.05) == 1638400
    assert m.relearn_cost(64, 0.05) == 25600
    assert m.certify_cost(64, 0.05) / m.relearn_cost(64, 0.05) == 64.0
    table = m.cost_table(m.load())
    assert [row["certifying_cost"] for row in table] == [409600, 1638400, 6553600]
    assert [row["relearning_cost"] for row in table] == [6400, 25600, 102400]
    assert [row["ratio"] for row in table] == [64.0, 64.0, 64.0]


def test_pass_rule_and_output():
    out = run().stdout
    assert "models: 3  observables: 8  epsilon: 0.05" in out
    assert "honest" in out and "0.0300" in out and "accept" in out
    assert "degraded" in out and "0.1500" in out and "reject" in out
    assert "spot-check copies per observable (Hoeffding, delta=0.05): 1154" in out
    assert "assumption-free certifying cost (D^2/epsilon^2): 1638400" in out
    assert "structured relearning cost (s/epsilon^2): 25600" in out
    assert "certifying / relearning ratio: 64.0" in out
    assert "pass rule met: True" in out
