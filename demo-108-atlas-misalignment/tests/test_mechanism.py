"""Tests for Demo 108: setting-by-divergence coverage matrix and gaps."""
import json
import os
import subprocess
import sys

import pytest

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import atlas as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "atlas.py")],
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
    with open(os.path.join(DEMO_DIR, "results", "atlas.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-108-atlas-misalignment"
    assert data["passed"] is True


def test_matrix_shape_and_cell_count():
    data = m.load()
    matrix = m.build_matrix(data)
    assert len(matrix) == 25
    assert len(m.load()["settings"]) == 5
    assert len(m.load()["divergences"]) == 5


def test_statuses_and_distribution():
    matrix = m.build_matrix(m.load())
    documented = [k for k, v in matrix.items() if v == "documented"]
    claimed = [k for k, v in matrix.items() if v == "claimed"]
    empty = [k for k, v in matrix.items() if v == "none"]
    assert len(documented) == 9
    assert len(claimed) == 3
    assert len(empty) == 13


def test_claimed_only_cell_is_flagged_and_documented_cell_is_kept():
    matrix = m.build_matrix(m.load())
    assert matrix[("healthcare", "sycophancy")] == "claimed"
    assert matrix[("consumer", "goal_drift")] == "documented"
    data = m.load()
    data["cases"].append(
        {"id": "C98", "setting": "healthcare", "divergence": "sycophancy", "evidence": "documented"}
    )
    assert m.build_matrix(data)[("healthcare", "sycophancy")] == "documented"


def test_coverage_by_setting_and_divergence():
    matrix = m.build_matrix(m.load())
    by_setting = m.coverage(matrix, "documented")
    assert by_setting == {
        "consumer": 3,
        "education": 1,
        "finance": 2,
        "healthcare": 2,
        "security": 1,
    }
    deception_doc = sum(
        1
        for (_, divergence), value in matrix.items()
        if divergence == "deception" and value == "documented"
    )
    assert deception_doc == 0


def test_unknown_cell_is_rejected():
    data = m.load()
    data["cases"].append(
        {"id": "C99", "setting": "space", "divergence": "deception", "evidence": "documented"}
    )
    with pytest.raises(ValueError):
        m.build_matrix(data)


def test_pass_rule_and_output():
    out = run().stdout
    assert "documented cells: 9/25 = 0.360" in out
    assert "claimed-only: 3  empty: 13 = 0.520" in out
    assert "documented by setting: consumer=3  education=1  finance=2  healthcare=2  security=1" in out
    assert "pass rule met: True" in out
