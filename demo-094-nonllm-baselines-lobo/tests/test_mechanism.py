"""Tests for Demo 94: baseline ranking under leave-one-presentation-out evaluation."""
import json
import os
import subprocess
import sys
from collections import Counter

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import baselines as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "baselines.py")],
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
    with open(os.path.join(DEMO_DIR, "results", "baselines.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-094-nonllm-baselines-lobo"
    assert set(data["baselines"]) == {"persistence", "majority", "global"}


def test_fixture_shape():
    data = m.load()
    assert len(data["presentations"]) == 3
    assert len(data["learners"]) == 36
    assert {row["presentation"] for row in data["learners"]} == set(data["presentations"])


def test_cell_distribution_sums_to_one():
    data = m.load()
    for cell in data["cells"]:
        assert abs(sum(m.cell_dist(data["learners"], cell).values()) - 1.0) < 1e-9


def test_tvd_properties():
    assert m.tvd({"pass": 1.0}, {"pass": 1.0}) == 0.0
    assert m.tvd({"pass": 1.0}, {"fail": 1.0}) == 1.0
    assert m.tvd({"pass": 0.5, "fail": 0.5}, {"pass": 1.0}) == 0.5


def test_majority_tie_break_is_fixed():
    rows = [{"final": "pass"}, {"final": "fail"}]
    assert m.majority(rows) == "fail"
    assert m.majority([{"final": "withdraw"}, {"final": "pass"}]) == "pass"


def test_persistence_copies_the_last_donor_in_the_cell():
    data = m.load()
    training = [row for row in data["learners"] if row["presentation"] != "P3"]
    learner = next(row for row in data["learners"] if row["id"] == "P3-01")
    donor = max(
        (row for row in training if row["cell"] == learner["cell"]),
        key=lambda row: row["id"],
    )
    assert m.predict("persistence", learner, training) == donor["final"]


def test_floor_is_below_every_baseline():
    data = m.load()
    scores = m.evaluate(data)
    floor = m.sampling_floor(data)
    assert floor < min(scores.values())
    assert scores["majority"] < scores["global"]
    assert Counter(scores).most_common(1)[0][0] in {"majority", "persistence", "global"}
