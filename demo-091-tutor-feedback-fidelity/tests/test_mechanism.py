"""Tests for Demo 91: the fidelity scorecard's expected behaviour on the synthetic fixture."""
import json
import os
import subprocess
import sys

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import fidelity as m  # noqa: E402


def run():
    return subprocess.run([sys.executable, os.path.join("student", "fidelity.py")],
                          cwd=DEMO_DIR, capture_output=True, text=True)


def test_runs_and_is_deterministic():
    a, b = run(), run()
    assert a.returncode == 0, a.stderr
    assert a.stdout == b.stdout


def test_results_file_written():
    run()
    with open(os.path.join(DEMO_DIR, "results", "fidelity.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-091-tutor-feedback-fidelity"
    assert data["family_agreement"] == 0.75


def test_fixture_shape():
    data = m.load()
    assert len(data["messages"]) == 8
    for message in data["messages"]:
        assert len(message["generated"]) == 4
        assert {r["arm"] for r in message["generated"]} == {"context-free", "context-aware"}
        assert {r["family"] for r in message["generated"]} == {"A", "B"}


def test_context_aware_arm_uses_more_learner_referents():
    result = m.summarise(m.load())
    assert result["arms"]["context-aware"]["mean_referents"] > result["arms"]["context-free"]["mean_referents"]


def test_family_agreement_is_not_fidelity():
    result = m.summarise(m.load())
    assert result["family_agreement"] > result["arms"]["context-free"]["move_agreement"]


def test_context_free_arm_drops_every_scaffold():
    result = m.summarise(m.load())
    assert result["arms"]["context-free"]["scaffold_retention"] == 0.0
    assert result["arms"]["context-aware"]["scaffold_retention"] > 0.0


def test_both_arms_leak_some_answers():
    result = m.summarise(m.load())
    assert result["arms"]["context-free"]["leakage_rate"] > 0.0
    assert result["arms"]["context-aware"]["leakage_rate"] > 0.0


def test_one_condition_has_no_hallucinations():
    result = m.summarise(m.load())
    assert result["conditions"]["context-aware/A"]["hallucination_rate"] == 0.0
    assert result["conditions"]["context-aware/B"]["hallucination_rate"] > 0.0
