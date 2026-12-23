"""Tests for Demo 97: delegated-action coding, agreement and interval."""
import json
import os
import subprocess
import sys

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import rules as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "rules.py")],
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
    with open(os.path.join(DEMO_DIR, "results", "rules.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-097-delegated-action-rule-presence"
    assert data["positives"] == 8


def test_positive_sentence_is_coded():
    actions = m.load()["actions"]
    assert m.code("The AI system may act for the institution.", m.SUBJECT_1, m.MODAL_1, actions)
    assert m.code("AI tools may enrol students.", m.SUBJECT_1, m.MODAL_1, actions)


def test_student_subject_is_not_delegated_action():
    actions = m.load()["actions"]
    assert not m.code("Students may use AI tools.", m.SUBJECT_1, m.MODAL_1, actions)
    assert not m.code("Staff may act as advisors.", m.SUBJECT_1, m.MODAL_1, actions)


def test_bare_system_is_coder_1_only():
    actions = m.load()["actions"]
    text = "The system can admit applicants."
    assert m.code(text, m.SUBJECT_1, m.MODAL_1, actions)
    assert not m.code(text, m.SUBJECT_2, m.MODAL_2, actions)


def test_permitted_to_is_coder_1_only():
    actions = m.load()["actions"]
    text = "The AI system is permitted to act."
    assert m.code(text, m.SUBJECT_1, m.MODAL_1, actions)
    assert not m.code(text, m.SUBJECT_2, m.MODAL_2, actions)


def test_wilson_interval():
    assert m.wilson(8, 20) == (0.219, 0.613)


def test_kappa_and_agreement():
    assert m.cohen_kappa([1, 1, 0, 0], [1, 1, 0, 0]) == 1.0
    data = m.load()
    first, second = m.code_all(data["providers"], data["actions"])
    assert sum(first) == 8
    assert sum(second) == 6
    assert sum(int(a == b) for a, b in zip(first, second)) == 18
    assert m.cohen_kappa(first, second) == 0.783
