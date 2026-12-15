"""Tests for Demo 116: bridge-graph exposure propagation and single points of failure."""
import json
import os
import subprocess
import sys

import pytest

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import propagate as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "propagate.py")],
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
    with open(os.path.join(DEMO_DIR, "results", "propagation.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-116-crosschain-quantum"
    assert data["passed"] is True


def test_adjacency_and_unknown_bridge():
    data = m.load()
    adj = m.adjacency(data)
    assert adj["C2"] == ["C1", "C3", "C4"]
    assert adj["C5"] == ["C1", "C3", "C6"]
    bad = m.load()
    bad["bridges"].append(["C1", "C9"])
    with pytest.raises(ValueError):
        m.adjacency(bad)


def test_distances_from_core_and_leaf():
    adj = m.adjacency(m.load())
    d1 = m.distances(adj, "C1")
    assert d1 == {"C1": 0, "C2": 1, "C4": 1, "C5": 1, "C3": 2, "C6": 2}
    d6 = m.distances(adj, "C6")
    assert d6 == {"C6": 0, "C5": 1, "C1": 2, "C3": 2, "C2": 3, "C4": 3}


def test_reach_values_and_systemic_chains():
    data = m.load()
    reach = m.reach_values(data)
    assert round(reach["C1"], 2) == 1887.5
    assert round(reach["C2"], 2) == 1781.25
    assert round(reach["C3"], 2) == 1350.0
    assert round(reach["C4"], 2) == 1456.25
    assert round(reach["C5"], 2) == 1412.5
    assert round(reach["C6"], 2) == 893.75
    assert sorted(n for n, amount in reach.items() if amount > 1550.0) == ["C1", "C2"]


def test_cut_edges_and_articulation_nodes():
    data = m.load()
    assert m.cut_edges(data) == ["C5-C6"]
    assert m.articulation_nodes(data) == ["C5"]


def test_components_after_cuts_and_shared_exposure():
    data = m.load()
    components = m.components_after_cuts(data)
    assert components == [["C1", "C2", "C3", "C4", "C5"], ["C6"]]
    values = {chain["id"]: chain["value"] for chain in data["chains"]}
    shared = sum(values[node] for c in components if len(c) > 1 for node in c)
    assert shared == 2850.0
    assert round(shared / 3100.0, 4) == 0.9194


def test_pass_rule_and_output():
    out = run().stdout
    assert "C1  Core L1           1000.0   1887.50  0.6089  True" in out
    assert "C2  Execution hub      800.0   1781.25  0.5746  True" in out
    assert "single-point bridge edges: C5-C6" in out
    assert "articulation chains: C5" in out
    assert "shared exposure (2-edge-connected core): 2850.0/3100.0 = 0.9194" in out
    assert "pass rule met: True" in out
