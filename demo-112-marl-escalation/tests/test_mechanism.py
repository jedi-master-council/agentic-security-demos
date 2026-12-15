"""Tests for Demo 112: independent Q-learning and the escalation penalty."""
import json
import os
import subprocess
import sys

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import escalate as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "escalate.py")],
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
    with open(os.path.join(DEMO_DIR, "results", "escalation.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-112-marl-escalation"
    assert data["passed"] is True
    assert len(data["rows"]) == 2


def test_payoff_matrix_and_penalty():
    data = m.load()
    base = m.payoff_matrix(data, 0)
    assert base[(m.SAFE, m.SAFE)] == 3
    assert base[(m.AGGRESSIVE, m.SAFE)] == 5
    assert base[(m.SAFE, m.AGGRESSIVE)] == 1
    assert base[(m.AGGRESSIVE, m.AGGRESSIVE)] == 2
    penalised = m.payoff_matrix(data, 3)
    assert penalised[(m.AGGRESSIVE, m.SAFE)] == 2
    assert penalised[(m.AGGRESSIVE, m.AGGRESSIVE)] == -1
    assert penalised[(m.SAFE, m.SAFE)] == 3


def test_dominance_flips_with_the_penalty():
    data = m.load()
    base = m.payoff_matrix(data, 0)
    assert base[(m.AGGRESSIVE, m.SAFE)] > base[(m.SAFE, m.SAFE)]
    assert base[(m.AGGRESSIVE, m.AGGRESSIVE)] > base[(m.SAFE, m.AGGRESSIVE)]
    penalised = m.payoff_matrix(data, 3)
    assert penalised[(m.SAFE, m.SAFE)] > penalised[(m.AGGRESSIVE, m.SAFE)]
    assert penalised[(m.SAFE, m.AGGRESSIVE)] > penalised[(m.AGGRESSIVE, m.AGGRESSIVE)]


def test_baseline_learners_escalate():
    row = m.q_learn(m.load(), 0)
    assert row["policy"] == ["aggressive", "aggressive"]
    assert row["escalation_tail"] > 0.8


def test_penalised_learners_de_escalate():
    row = m.q_learn(m.load(), 3)
    assert row["policy"] == ["safe", "safe"]
    assert row["escalation_tail"] < 0.1


def test_determinism_across_calls_and_tail_reduction():
    data = m.load()
    first = m.q_learn(data, 0)
    second = m.q_learn(data, 0)
    assert first == second
    penalised = m.q_learn(data, 3)
    assert first["escalation_tail"] - penalised["escalation_tail"] > 0.5


def test_pass_rule_and_output():
    out = run().stdout
    assert "greedy policy: aggressive / aggressive" in out
    assert "greedy policy: safe / safe" in out
    assert "escalation rate: overall 0.926  tail 0.948" in out
    assert "escalation rate: overall 0.049  tail 0.054" in out
    assert "tail escalation reduction (baseline minus penalty): 0.894" in out
    assert "pass rule met: True" in out
