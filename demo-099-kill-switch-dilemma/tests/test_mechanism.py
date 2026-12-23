"""Tests for Demo 99: coding, agreement and attribution shares."""
import json
import os
import subprocess
import sys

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


def incident(iid):
    return next(row for row in m.load()["incidents"] if row["id"] == iid)


def test_runs_and_is_deterministic():
    first, second = run(), run()
    assert first.returncode == 0, first.stderr
    assert first.stdout == second.stdout


def test_results_file_written():
    assert run().returncode == 0
    with open(os.path.join(DEMO_DIR, "results", "check.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-099-kill-switch-dilemma"
    assert data["passed"] is True


def test_relaxed_safeguard_is_coded_from_cues():
    result = m.code(incident("I01")["text"])
    assert result["safeguard"] == "relaxed_removed"
    assert result["attribution"] == ["deployer_decision"]


def test_absent_safeguard_is_coded():
    result = m.code(incident("I04")["text"])
    assert result["safeguard"] == "absent"
    assert result["attribution"] == ["deployer_decision"]


def test_model_contrary_needs_an_explicit_departure():
    assert "model_contrary" in m.code(incident("I02")["text"])["attribution"]
    assert m.code(incident("I11")["text"])["attribution"] == ["indeterminate"]


def test_reader_kappa_is_computed():
    data = m.load()
    left = [m.code(row["text"])["safeguard"] for row in data["incidents"]]
    right = [m.code_strict(row["text"])["safeguard"] for row in data["incidents"]]
    kappa = m.cohen_kappa(left, right)
    assert 0.0 < kappa < 1.0
    assert round(kappa, 3) == 0.571


def test_attribution_shares_by_state():
    rows = []
    for source in m.load()["incidents"]:
        first = m.code(source["text"])
        rows.append(
            {
                "coder_1_safeguard": first["safeguard"],
                "coder_1_attribution": first["attribution"],
            }
        )
    shares = m.shares_by_state(rows)
    relaxed = shares["relaxed_removed"]
    assert relaxed["incidents"] == 5
    assert relaxed["human_choice"] == 5
    assert relaxed["model_contrary"] == 1
    assert relaxed["human_choice_share"] > relaxed["model_contrary_share"]


def test_pass_rule_and_agreement_counts():
    data = m.load()
    safeguard = 0
    attribution = 0
    for source in data["incidents"]:
        result = m.code(source["text"])
        safeguard += int(result["safeguard"] == source["safeguard"])
        attribution += int(sorted(result["attribution"]) == sorted(source["reference_attribution"]))
    assert safeguard == 12
    assert attribution == 11
    assert "pass rule met: True" in run().stdout
