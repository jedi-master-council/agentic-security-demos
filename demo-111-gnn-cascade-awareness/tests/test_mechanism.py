"""Tests for Demo 111: fixed-weight message passing versus degree baseline."""
import json
import os
import subprocess
import sys

import pytest

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import cascade as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "cascade.py")],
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
    with open(os.path.join(DEMO_DIR, "results", "cascade.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-111-gnn-cascade-awareness"
    assert data["passed"] is True


def test_adjacency_and_unknown_edge():
    data = m.load()
    adj = m.adjacency(data)
    assert adj["H1"] == ["L1", "L2"]
    assert adj["N1"] == ["N2", "N3"]
    bad = m.load()
    bad["edges"].append(["H1", "ZZ"])
    with pytest.raises(ValueError):
        m.adjacency(bad)


def test_first_layer_stress_propagation():
    data = m.load()
    h1, _ = m.pass_messages(data)
    assert round(h1["H1"], 4) == 0.51
    assert round(h1["L1"], 4) == 0.5
    assert round(h1["H2"], 4) == 0.465
    assert h1["N1"] == 0
    assert h1["N2"] == 0


def test_second_layer_separates_failed_nodes():
    data = m.load()
    _, scores = m.pass_messages(data)
    labels = {node["id"]: node["label"] for node in data["nodes"]}
    positives = [scores[n] for n, y in labels.items() if y == 1]
    negatives = [scores[n] for n, y in labels.items() if y == 0]
    assert min(positives) > max(negatives)
    assert round(scores["H1"], 4) == 0.505
    assert round(scores["L2"], 4) == 0.5075
    assert round(scores["N1"], 4) == 0.2689


def test_auc_rank_sum_and_ties():
    scores = {"a": 0.9, "b": 0.5, "c": 0.5, "d": 0.1}
    labels = {"a": 1, "b": 0, "c": 0, "d": 1}
    # a beats b and c (2); d beats neither -> 2/4
    assert m.auc(scores, labels) == pytest.approx(0.5)
    tied = {"a": 0.5, "b": 0.5, "c": 0.1, "d": 0.9}
    tied_labels = {"a": 1, "b": 0, "c": 0, "d": 1}
    # a: 1 > c, tie b, lose d -> 1.5; d: beats b,c -> 2; total 3.5/4
    assert m.auc(tied, tied_labels) == pytest.approx(3.5 / 4)


def test_auc_rejects_missing_classes():
    with pytest.raises(ValueError):
        m.auc({"a": 0.9, "b": 0.1}, {"a": 1, "b": 1})


def test_pass_rule_and_output():
    out = run().stdout
    assert "GNN AUC: 1.0000" in out
    assert "degree baseline AUC: 0.1667" in out
    assert "H1     2    0.90  0.5100  0.5050     1" in out
    assert "pass rule met: True" in out
