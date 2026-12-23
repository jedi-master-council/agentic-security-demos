"""Tests for Demo 122: certifying a randomness source, not only its output."""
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
    assert data["demo"] == "demo-122-certified-randomness"
    assert data["passed"] is True
    assert data["beacon"]["accepted"] is True
    assert data["weak_lcg"]["accepted"] is False
    assert data["tampered_beacon"]["accepted"] is False


def test_commit_reveal_binding_and_recomputation():
    params = m.load()
    share = m.nominal_share(params["beacon_seed"], 0)
    challenge = m.challenge_for(params["beacon_seed"], 0)
    commit = m.commitment(share)
    output = m.beacon_output(share, challenge)
    assert len(commit) == 64
    assert len(output) == 64
    assert m.action_from_output(output, params["actions"]) in range(params["actions"])
    assert m.commitment(share) == commit
    assert m.beacon_output(share, challenge) == output
    with pytest.raises(ValueError):
        m.action_from_output(output, 1)
    with pytest.raises(ValueError):
        m.summarize_actions([], 4, 0.05)
    with pytest.raises(ValueError):
        m.summarize_actions([0, 5], 4, 0.05)


def test_beacon_accepted_and_uniform():
    params = m.load()
    beacon = m.certify_beacon(params["beacon_seed"], params)
    assert beacon["binding_ok"] is True
    assert beacon["recompute_ok"] is True
    assert beacon["uniform_within_tolerance"] is True
    assert beacon["accepted"] is True
    assert sum(beacon["action_counts"]) == params["rounds"]
    assert beacon["max_abs_bias"] < 0.06


def test_weak_lcg_looks_uniform_but_is_predictable():
    params = m.load()
    weak = m.certify_weak_source(params["weak_seed"], params)
    assert weak["action_counts"] == [64, 64, 64, 64]
    assert weak["max_abs_bias"] == 0.0
    assert weak["uniform_within_tolerance"] is True
    assert weak["next_output_guess_accuracy"] == 1.0
    assert weak["predictable"] is True
    assert weak["accepted"] is False


def test_lcg_recurrence_is_invertible():
    params = m.load()
    raw, _ = m.weak_stream(params["weak_seed"], params)
    assert all(
        m.recover_previous_state(raw[i], params["lcg"]) == raw[i - 1]
        for i in range(1, len(raw))
    )
    assert m.lcg_step(raw[0], params["lcg"]) == raw[1]


def test_tampered_beacon_breaks_binding():
    params = m.load()
    tampered = m.certify_beacon(params["beacon_seed"], params, tampered=True)
    assert tampered["binding_failures"] == params["rounds"]
    assert tampered["binding_ok"] is False
    assert tampered["recompute_ok"] is True
    assert tampered["accepted"] is False
    assert tampered["action_counts"] == [params["rounds"], 0, 0, 0]
    assert tampered["uniform_within_tolerance"] is False


def test_pass_rule_and_output():
    out = run().stdout
    assert "beacon binding failures: 0  tampered binding failures: 256" in out
    assert "weak LCG next-output guesses correct: 100.0%  recoverable previous state: True" in out
    assert "pass rule met: True" in out
    assert "lesson: uniform-looking counts are not certification." in out
