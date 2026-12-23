"""Tests for Demo 119: size and verification budgets for delegation chains."""
import json
import os
import subprocess
import sys

import pytest

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import delegation as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "delegation.py")],
        cwd=DEMO_DIR,
        capture_output=True,
        text=True,
    )


def fixture():
    params = m.load()
    return params, {s["name"]: s for s in params["schemes"]}


def test_runs_and_is_deterministic():
    first, second = run(), run()
    assert first.returncode == 0, first.stderr
    assert first.stdout == second.stdout


def test_results_file_written():
    assert run().returncode == 0
    path = os.path.join(DEMO_DIR, "results", "delegation.json")
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-119-pq-delegation-chains"
    assert data["passed"] is True
    assert data["first_hop_over_cap"] == 5


def test_per_hop_and_chain_arithmetic():
    params, schemes = fixture()
    assert m.per_hop_bytes(schemes["classical"], params) == 224
    assert m.per_hop_bytes(schemes["pq_lattice"], params) == 3860
    assert m.per_hop_bytes(schemes["pq_hash"], params) == 8016
    assert m.per_hop_bytes(schemes["hybrid"], params) == 3956
    assert m.chain_bytes(schemes["classical"], 6, params) == 1600


def test_invalid_hops_rejected():
    params, schemes = fixture()
    with pytest.raises(ValueError):
        m.chain_bytes(schemes["classical"], 0, params)
    with pytest.raises(ValueError):
        m.verify_ms(schemes["classical"], 0)


def test_max_hops_are_the_last_that_fit():
    params, schemes = fixture()
    for scheme in schemes.values():
        by_size = m.max_hops_by_size(scheme, params)
        assert m.chain_bytes(scheme, by_size, params) <= params["size_cap_bytes"]
        assert m.chain_bytes(scheme, by_size + 1, params) > params["size_cap_bytes"]
        by_time = m.max_hops_by_time(scheme, params)
        assert m.verify_ms(scheme, by_time) <= params["verify_budget_ms"] + m.EPS
        assert m.verify_ms(scheme, by_time + 1) > params["verify_budget_ms"]


def test_binding_constraints():
    params, schemes = fixture()
    got = {n: m.evaluate(s, params)["binding_constraint"] for n, s in schemes.items()}
    assert got == {
        "classical": "time",
        "pq_lattice": "size",
        "pq_hash": "both",
        "hybrid": "size",
    }


def test_post_quantum_fails_size_but_not_time():
    params, schemes = fixture()
    row = m.evaluate(schemes["pq_lattice"], params)
    assert row["fits_size"] is False and row["fits_time"] is True
    assert row["bytes_over_cap"] == 7032


def test_pass_rule_and_documented_output():
    out = run().stdout
    assert "pass rule met: True" in out
    with open(os.path.join(DEMO_DIR, "INSTRUCTIONS.md"), encoding="utf-8") as fh:
        documented = fh.read().split("```text\n", 1)[1].split("```", 1)[0]
    assert [line.split() for line in out.splitlines()] == [
        line.split() for line in documented.splitlines()
    ]
