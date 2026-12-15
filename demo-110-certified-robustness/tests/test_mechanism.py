"""Tests for Demo 110: randomised smoothing and exact Clopper-Pearson bounds."""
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
    with open(os.path.join(DEMO_DIR, "results", "certification.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-110-certified-robustness"
    assert data["passed"] is True


def test_binomial_tail_basic_values():
    assert m.binomial_tail(10, 0, 0.5) == 1.0
    assert m.binomial_tail(4, 4, 0.5) == pytest.approx(1 / 16)
    assert m.binomial_tail(4, 3, 0.5) == pytest.approx(5 / 16)
    assert m.binomial_tail(4, 5, 0.5) == 0.0


def test_cp_lower_inverts_the_binomial_tail():
    lower = m.cp_lower(200, 184, 0.05)
    assert m.binomial_tail(200, 184, lower) == pytest.approx(0.05, abs=1e-6)
    assert lower == pytest.approx(0.8810, abs=1e-3)


def test_edge_cases_of_cp_lower():
    assert m.cp_lower(10, 0, 0.05) == 0.0
    assert m.cp_lower(10, 10, 0.05) == pytest.approx(0.05 ** 0.1)
    with pytest.raises(ValueError):
        m.cp_lower(5, 6, 0.05)


def test_certification_threshold_and_abstention():
    data = m.load()
    rows = {e["id"]: m.certify(e, data["sigma"], data["alpha"]) for e in data["examples"]}
    assert rows["E01"]["certified"] is True
    assert rows["E02"]["certified"] is True
    assert rows["E03"]["certified"] is False
    assert rows["E03"]["radius"] is None
    assert rows["E04"]["certified"] is True


def test_radius_formula():
    data = m.load()
    rows = {e["id"]: m.certify(e, data["sigma"], data["alpha"]) for e in data["examples"]}
    assert rows["E01"]["radius"] == pytest.approx(0.5901, abs=1e-3)
    assert rows["E04"]["radius"] == pytest.approx(0.0884, abs=1e-3)
    expected = data["sigma"] * m.NormalDist().inv_cdf(rows["E02"]["cp_lower"])
    assert rows["E02"]["radius"] == pytest.approx(round(expected, 4), abs=1e-6)


def test_pass_rule_and_output():
    out = run().stdout
    assert "certified: 3/4  abstained: E03" in out
    assert "E03    50   28  0.5600    0.4343   0.4445     False  -" in out
    assert "pass rule met: True" in out
