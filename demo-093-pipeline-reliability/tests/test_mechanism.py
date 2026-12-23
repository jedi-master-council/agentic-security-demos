"""Tests for Demo 93: hazard, failure-mode and lever behaviour on the synthetic fixture."""
import json
import os
import subprocess
import sys

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import reliability as m  # noqa: E402


def run():
    return subprocess.run([sys.executable, os.path.join("student", "reliability.py")],
                          cwd=DEMO_DIR, capture_output=True, text=True)


def prepared():
    data = m.load()
    data["stages_stats"] = m.stage_stats(data)
    return data


def test_runs_and_is_deterministic():
    a, b = run(), run()
    assert a.returncode == 0, a.stderr
    assert a.stdout == b.stdout


def test_results_file_written():
    run()
    with open(os.path.join(DEMO_DIR, "results", "reliability.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-093-pipeline-reliability"
    assert data["success"]["rate"] == 0.6


def test_fixture_shape():
    data = m.load()
    assert len(data["tasks"]) == 30
    assert len(data["stages"]) == 5
    for task in data["tasks"]:
        if not task["trace"][-1]["ok"]:
            assert task["trace"][-1]["mode"] in data["failure_modes"]


def test_hazards_compound_to_the_observed_success_rate():
    data = prepared()
    product = 1.0
    for row in data["stages_stats"]:
        product *= 1.0 - row["hazard"]
    assert abs(product - m.success(data)["rate"]) < 0.001


def test_failure_modes_sum_to_the_failures():
    data = m.load()
    modes = m.failure_modes(data)
    assert modes == {
        "planning": 2,
        "environment_fault": 4,
        "tool_misuse": 3,
        "verification_gap": 2,
        "budget_exhaustion": 1,
    }
    assert sum(modes.values()) == 12


def test_lever_ranking():
    data = prepared()
    base = m.success(data)["rate"]
    levers = {lever["name"]: m.lever_success(data, lever, base) - base for lever in data["levers"]}
    assert levers["retries"] > levers["verifier gate"] > levers["redundancy (adjusted)"]


def test_common_cause_halves_the_naive_redundancy_gain():
    data = prepared()
    base = m.success(data)["rate"]
    adjusted = m.lever_success(
        data, {"stage": "retrieve", "factor": data["common_cause"]["adjusted_factor"]}, base
    ) - base
    naive = m.lever_success(
        data, {"stage": "retrieve", "factor": data["common_cause"]["naive_factor"]}, base
    ) - base
    assert abs(naive - 2 * adjusted) < 0.002


def test_all_levers_beat_every_single_lever():
    data = prepared()
    base = m.success(data)["rate"]
    combined = m.combined_success(data, data["levers"], base)
    assert combined > max(m.lever_success(data, lever, base) for lever in data["levers"])
