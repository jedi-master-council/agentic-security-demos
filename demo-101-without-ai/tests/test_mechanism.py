"""Tests for Demo 101: exact change-point test and organised share."""
import json
import os
import subprocess
import sys

import pytest

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import change_points as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "change_points.py")],
        cwd=DEMO_DIR,
        capture_output=True,
        text=True,
    )


def episodes():
    return sorted(m.load()["episodes"], key=lambda e: e["year"])


def test_runs_and_is_deterministic():
    first, second = run(), run()
    assert first.returncode == 0, first.stderr
    assert first.stdout == second.stdout


def test_results_file_written():
    assert run().returncode == 0
    with open(os.path.join(DEMO_DIR, "results", "change_points.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-101-without-ai"
    assert data["passed"] is True


def test_1945_is_a_significant_change_point():
    row = m.change_point(episodes(), 1945)
    assert row["significant"] is True
    assert row["p_value"] == 0.0045
    assert row["diff"] == 19.67


def test_1991_is_not_a_significant_change_point():
    row = m.change_point(episodes(), 1991)
    assert row["significant"] is False
    assert row["p_value"] > 0.05


def test_change_point_rejects_an_empty_side():
    with pytest.raises(ValueError):
        m.change_point(episodes(), 1900)
    with pytest.raises(ValueError):
        m.change_point(episodes(), 2030)


def test_organised_share_is_reported():
    data = episodes()
    assert round(m.organised_share(data), 3) == 0.833
    before = [e for e in data if e["year"] < 1945]
    after = [e for e in data if e["year"] >= 1945]
    assert m.organised_share(before) == 1.0
    assert round(m.organised_share(after), 3) == 0.778


def test_only_1945_is_significant():
    rows = [m.change_point(episodes(), cut) for cut in m.load()["change_points"]]
    assert [row["cut"] for row in rows if row["significant"]] == [1945]


def test_pass_rule_and_output():
    out = run().stdout
    assert "significant change points: [1945]" in out
    assert "organised share (state or network): 10/12 = 0.833" in out
    assert "pass rule met: True" in out
