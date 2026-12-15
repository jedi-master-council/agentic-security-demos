"""Tests for Demo 115: UTXO category exposure and quantum scenario table."""
import json
import os
import subprocess
import sys

import pytest

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import exposure as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "exposure.py")],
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
    with open(os.path.join(DEMO_DIR, "results", "exposure.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-115-bitcoin-quantum"
    assert data["passed"] is True


def test_totals_and_category_shares():
    data = m.load()
    totals = {
        "total_utxos": sum(c["utxos"] for c in data["categories"]),
        "total_btc": sum(c["btc"] for c in data["categories"]),
    }
    assert totals == {"total_utxos": 450, "total_btc": 4200.0}
    rows = {row["id"]: row for row in m.category_rows(data)}
    assert rows["p2pk"]["value_share"] == 0.2857
    assert rows["p2pk"]["utxo_share"] == 0.0444
    assert rows["p2pk"]["risk_ratio"] == 6.4286
    assert rows["p2wpkh"]["value_share"] == 0.1786
    assert rows["op_return"]["risk_ratio"] == 0.0


def test_zero_totals_are_rejected():
    with pytest.raises(ValueError):
        m.category_rows({"categories": []})


def test_scenario_rows_depend_on_weighted_btc():
    data = m.load()
    totals = {"total_btc": 4200.0}
    rows = {row["name"]: row for row in m.scenario_rows(data, totals)}
    assert rows["near_term"]["exposed_btc"] == 0.0
    assert rows["gate_2035"]["exposed_btc"] == 37.5
    assert rows["gate_2035"]["exposure_share"] == 0.0089
    assert rows["early_ft"]["exposed_btc"] == 468.75
    assert rows["full_ecdsa"]["exposed_btc"] == 1875.0
    assert rows["full_ecdsa"]["exposure_share"] == 0.4464


def test_invalid_break_share_is_rejected():
    data = m.load()
    data["scenarios"] = [{"name": "bad", "qubits": 1, "hours": 1, "break_share": 1.5}]
    with pytest.raises(ValueError):
        m.scenario_rows(data, {"total_btc": 4200.0})


def test_monotonicity_and_exposure_concentration():
    data = m.load()
    totals = {"total_btc": 4200.0}
    shares = [row["exposure_share"] for row in m.scenario_rows(data, totals)]
    assert shares == sorted(shares)
    rows = {row["id"]: row for row in m.category_rows(data)}
    assert rows["p2pk"]["public_key_exposed"] is True
    assert rows["p2pkh"]["public_key_exposed"] is False
    assert rows["p2tr"]["risk_ratio"] > 1.0


def test_pass_rule_and_output():
    out = run().stdout
    assert "p2pk         20  1200.0      0.2857     0.0444     6.4286  1.00  True" in out
    assert "full_ecdsa    1000000     1        1.00     1875.00         0.4464" in out
    assert "weighted btc at full ECDSA break: 1875.0 of 4200.0" in out
    assert "pass rule met: True" in out
