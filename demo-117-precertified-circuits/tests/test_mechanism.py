"""Tests for Demo 117: pre-run error certificates for agent-selected circuit designs."""
import json
import os
import subprocess
import sys

import pytest

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import certify as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "certify.py")],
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
    with open(os.path.join(DEMO_DIR, "results", "certificates.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-117-precertified-circuits"
    assert data["passed"] is True
    assert data["design_space_size"] == 64
    assert data["calibration_records"] == 150


def test_design_space_and_features():
    params = m.load()
    designs = m.design_space(params)
    assert len(designs) == 64
    assert len({design["id"] for design in designs}) == 64
    first = designs[0]
    assert first["layout"] == 0 and first["opt_level"] == 1
    assert first["seed"] == 0 and first["mitigate"] is False
    assert first["x"] == [0.06, 0.26, 0.05, 0.4, 0.0]
    assert round(m.physics_error(first["x"]), 4) == 0.3093
    assert round(m.actual_error(first, 0), 4) == 0.2671


def test_conformal_offset_rule():
    assert m.conformal_offset([1.0, 2.0, 3.0, 4.0], 0.5) == 3.0
    assert m.conformal_offset(list(range(1, 10)), 0.1) == 9
    assert m.conformal_offset([0.1, 0.2, 0.3], 0.01) == float("inf")
    with pytest.raises(ValueError):
        m.conformal_offset([1.0], 1.0)


def test_ridge_fit_and_predict():
    weights = m.ridge_fit([[1.0], [2.0], [3.0]], [2.0, 4.0, 6.0], 0.0)
    assert weights[0] == pytest.approx(2.0, abs=1e-9)
    assert m.ridge_predict([0.5], [2.0]) == pytest.approx(1.0 - 2.718281828 ** -1.0, rel=1e-6)
    assert m.ridge_predict([0.5], [-2.0]) == 0.0


def test_calibration_and_offsets():
    params = m.load()
    designs = m.design_space(params)
    cal = m.calibration(params, designs)
    assert len(cal) == 150
    assert cal[0]["design"] == "d33"
    assert round(cal[0]["error"], 4) == 0.4993
    weights, predictors, offsets = m.fit_predictors(params, designs, cal)
    assert len(weights) == 5
    assert round(offsets["physics"], 4) == 0.1867
    assert round(offsets["learned"], 4) == 0.0517
    assert offsets["learned"] < offsets["physics"]
    assert predictors["physics"](designs[0]["x"]) == pytest.approx(m.physics_error(designs[0]["x"]))


def test_evaluation_rows_and_selection_effect():
    params = m.load()
    designs = m.design_space(params)
    cal = m.calibration(params, designs)
    _, predictors, offsets = m.fit_predictors(params, designs, cal)
    rows = m.evaluate(params, designs, predictors, offsets)
    assert len(rows) == 12
    lookup = {(r["k"], r["predictor"], r["arm"]): r for r in rows}
    assert lookup[(1, "physics", "agent_min_bound")]["coverage"] == 0.9167
    assert lookup[(16, "physics", "agent_min_bound")]["coverage"] == 0.7083
    assert lookup[(16, "learned", "agent_min_bound")]["coverage"] == 0.9167
    assert lookup[(16, "physics", "agent_min_bound")]["mean_bound"] < lookup[(1, "physics", "agent_min_bound")]["mean_bound"]
    assert m.verdict(rows, offsets) is True


def test_pass_rule_and_output():
    out = run().stdout
    assert "conformal offsets: physics=0.1867 learned=0.0517" in out
    assert "physics agent coverage K=1 -> K=16: 0.9167 -> 0.7083" in out
    assert "learned agent coverage K=16: 0.9167" in out
    assert "pass rule met: True" in out
