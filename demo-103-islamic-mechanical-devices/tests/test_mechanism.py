"""Tests for Demo 103: gear ratios, periods and transcription mismatch."""
import json
import os
import subprocess
import sys
from fractions import Fraction

import pytest

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import gear_train as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "gear_train.py")],
        cwd=DEMO_DIR,
        capture_output=True,
        text=True,
    )


def device(did):
    return next(row for row in m.load()["devices"] if row["id"] == did)


def test_runs_and_is_deterministic():
    first, second = run(), run()
    assert first.returncode == 0, first.stderr
    assert first.stdout == second.stdout


def test_results_file_written():
    assert run().returncode == 0
    with open(os.path.join(DEMO_DIR, "results", "gear_train.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-103-islamic-mechanical-devices"
    assert data["passed"] is True


def test_lamp_ratio_and_period():
    stages = device("D01")["stages"]
    assert m.ratio(stages) == Fraction(1, 6)
    assert m.period(stages) == 6


def test_water_clock_ratio_and_period():
    stages = device("D03")["stages"]
    assert m.ratio(stages) == Fraction(1, 24)
    assert m.period(stages) == 24


def test_transcription_mismatch_is_reported():
    assert m.analyse(device("D02"))["match"] is True
    result = m.analyse(device("D03"))
    assert result["match"] is False
    assert result["period"] == 24
    assert result["described"] == 12


def test_sequence_returns_to_rest_after_one_period():
    stages = device("D01")["stages"]
    positions = m.sequence(stages, 6)
    assert positions[:3] == ["1/6", "1/3", "1/2"]
    assert positions[-1] == "1"


def test_only_one_transcription_error():
    data = m.load()
    errors = [m.analyse(d)["id"] for d in data["devices"] if not m.analyse(d)["match"]]
    assert errors == ["D03"]
    with open(os.path.join(DEMO_DIR, "results", "gear_train.json"), encoding="utf-8") as fh:
        assert json.load(fh)["transcription_errors"] == ["D03"]


def test_teeth_must_be_positive_and_output_matches():
    with pytest.raises(ValueError):
        m.ratio([[0, 12]])
    out = run().stdout
    assert "period match: 3/4" in out
    assert "transcription error detected: D03 (computed 24, described 12)" in out
    assert "pass rule met: True" in out
