"""Tests for Demo 113: asymmetric trust updates on a noisy guide."""
import json
import os
import subprocess
import sys

import pytest

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import trust as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "trust.py")],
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
    with open(os.path.join(DEMO_DIR, "results", "trust.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-113-navigation-trust"
    assert data["passed"] is True


def test_apply_move_clamps_and_rejects_unknown():
    grid = {"rows": 5, "cols": 5}
    assert m.apply_move((0, 0), "U", grid) == (0, 0)
    assert m.apply_move((0, 0), "L", grid) == (0, 0)
    assert m.apply_move((0, 0), "D", grid) == (1, 0)
    assert m.apply_move((4, 4), "R", grid) == (4, 4)
    with pytest.raises(ValueError):
        m.apply_move((0, 0), "X", grid)


def test_is_useful_and_greedy_direction():
    grid = {"rows": 5, "cols": 5}
    goal = (4, 4)
    assert m.is_useful((0, 0), "D", goal, grid) is True
    assert m.is_useful((0, 0), "R", goal, grid) is True
    assert m.is_useful((0, 0), "U", goal, grid) is False
    assert m.is_useful((0, 0), "L", goal, grid) is False
    assert m.is_useful((4, 4), "D", goal, grid) is False
    assert m.greedy_direction((0, 0), goal) == "D"
    assert m.greedy_direction((4, 0), goal) == "R"
    assert m.greedy_direction((4, 4), goal) == "D"


def test_trust_update_is_asymmetric_and_clamped():
    params = {"reward": 0.05, "penalty": 0.3}
    assert round(m.update_trust(0.5, True, params), 4) == 0.55
    assert round(m.update_trust(0.5, False, params), 4) == 0.2
    assert m.update_trust(0.99, True, params) == 1.0
    assert m.update_trust(0.1, False, params) == 0.0


def test_always_follow_oscillates_and_never_reaches_goal():
    row = m.simulate_always_follow(m.load())
    assert row["reached_at"] is None
    assert row["end_pos"] == [0, 0]
    assert row["steps"] == 24
    assert row["wrong_follows"] == 12


def test_trust_gated_reaches_goal_quickly():
    row = m.simulate_trust(m.load())
    assert row["reached_at"] == 10
    assert row["end_pos"] == [4, 4]
    assert row["follows"] == 2
    assert row["follow_rate"] == 0.2
    assert row["wrong_follows"] == 1
    assert row["final_trust"] == 0.0


def test_pass_rule_and_output():
    out = run().stdout
    assert "penalty -0.3  threshold 0.5" in out
    assert "always_follow           -    (0, 0)    24      24       1.000            12" in out
    assert "trust_gated            10    (4, 4)    10       2       0.200             1" in out
    assert "   2     U  False   True   0.25  (0, 0)" in out
    assert "pass rule met: True" in out
