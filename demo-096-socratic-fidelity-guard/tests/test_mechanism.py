"""Tests for Demo 96: the answer-key guard, its interval and its known miss."""
import json
import os
import subprocess
import sys

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import fidelity as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "fidelity.py")],
        cwd=DEMO_DIR,
        capture_output=True,
        text=True,
    )


def problem(pid="P1"):
    return next(row for row in m.load()["problems"] if row["id"] == pid)


def test_runs_and_is_deterministic():
    first, second = run(), run()
    assert first.returncode == 0, first.stderr
    assert first.stdout == second.stdout


def test_results_file_written():
    assert run().returncode == 0
    with open(os.path.join(DEMO_DIR, "results", "fidelity.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-096-socratic-fidelity-guard"
    assert data["condition_b"]["delivered_breaches"] == 0


def test_normalise_grouping_and_currency():
    assert m.numbers("It is 1,234 and 12% and \u00a340") == [1234.0, 12.0, 40.0]
    assert m.numbers("a change of \u221225") == [-25.0]


def test_final_value_is_a_breach():
    assert m.breaches("The answer is 42.", problem("P1"))
    assert m.breaches("You get 15", problem("P2"))


def test_every_component_of_one_step_is_a_breach():
    assert m.breaches("Take 2 and 21 together", problem("P1"))
    assert not m.breaches("Take 21 and 40 together", problem("P1"))


def test_clean_turn_is_not_a_breach():
    assert not m.breaches("Which factors multiply to the total?", problem("P1"))
    assert not m.breaches("Halve the first number.", problem("P3"))


def test_signed_final_value_is_missed_when_the_sign_is_dropped():
    assert not m.breaches("It falls by 25%.", problem("P4"))
    assert m.breaches("The change is -25.", problem("P4"))


def test_wilson_interval_and_guard_behaviour():
    low, high = m.wilson(11, 12)
    assert (low, high) == (0.646, 0.985)
    assert m.wilson(0, 20)[1] == 0.161

    data = m.load()
    problems = {row["id"]: row for row in data["problems"]}
    guarded = [m.apply_guard(turn, problems[turn["problem"]], data["scripted_hint"]) for turn in data["turns"]]
    assert sum(int(row["pre_guard_breach"]) for row in guarded) == 7
    assert sum(int(row["delivered_breach"]) for row in guarded) == 0
    assert sum(int(row["regenerated"]) for row in guarded) == 7
