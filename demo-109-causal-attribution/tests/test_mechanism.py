"""Tests for Demo 109: exact Shapley attribution versus first-cause blame."""
import json
import os
import subprocess
import sys
from fractions import Fraction

import pytest

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import attribute as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "attribute.py")],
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
    with open(os.path.join(DEMO_DIR, "results", "attribution.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-109-causal-attribution"
    assert data["passed"] is True


def test_values_sum_to_one_and_match_hand_calculation():
    shap = m.shapley(m.load())
    assert sum(shap.values()) == 1
    assert shap["weak_credential"] == Fraction(2, 3)
    assert shap["misconfig"] == Fraction(1, 6)
    assert shap["unpatched"] == Fraction(1, 6)


def test_null_cause_has_zero_shapley_value():
    shap = m.shapley(m.load())
    assert shap["muted_alert"] == 0
    assert shap["muted_alert"] in m.shapley(m.load()).values()


def test_value_function_is_monotone():
    data = m.load()
    v = m.value_function(data)
    assert v(set()) == 0
    assert v({"misconfig"}) == 0
    assert v({"misconfig", "weak_credential"}) == 1
    assert v({"misconfig", "unpatched", "weak_credential"}) == 1


def test_first_cause_blames_earliest_present_cause():
    first = m.first_cause_blame(m.load())
    assert first["misconfig"] == 1
    assert first["unpatched"] == 0
    assert first["weak_credential"] == 0
    data = m.load()
    data["incident_causes"] = ["unpatched", "weak_credential"]
    assert m.first_cause_blame(data)["unpatched"] == 1


def test_distance_between_attributions():
    data = m.load()
    shap = m.shapley(data)
    first = m.first_cause_blame(data)
    assert m.distance(shap, first) == Fraction(5, 3)


def test_bad_fixture_and_output():
    data = m.load()
    data["minimal_winning"].append(["ghost"])
    with pytest.raises(ValueError):
        m.value_function(data)
    bad = m.load()
    bad["incident_causes"] = []
    with pytest.raises(ValueError):
        m.first_cause_blame(bad)
    out = run().stdout
    assert "misconfig          0.1667       1.0000" in out
    assert "weak_credential    0.6667       0.0000" in out
    assert "L1 distance from first-cause blame: 1.6667" in out
    assert "pass rule met: True" in out
