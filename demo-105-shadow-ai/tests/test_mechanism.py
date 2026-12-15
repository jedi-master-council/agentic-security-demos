"""Tests for Demo 105: shadow-use detection and the residual after gating."""
import json
import os
import subprocess
import sys

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import detect_shadow as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "detect_shadow.py")],
        cwd=DEMO_DIR,
        capture_output=True,
        text=True,
    )


def event(eid):
    return next(row for row in m.load()["events"] if row["id"] == eid)


def approved():
    return set(m.load()["approved_tools"])


def test_runs_and_is_deterministic():
    first, second = run(), run()
    assert first.returncode == 0, first.stderr
    assert first.stdout == second.stdout


def test_results_file_written():
    assert run().returncode == 0
    with open(os.path.join(DEMO_DIR, "results", "shadow.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-105-shadow-ai"
    assert data["passed"] is True


def test_approved_tool_on_personal_channel_is_shadow():
    result = m.classify(event("E03"), approved())
    assert result["shadow"] is True
    assert result["exposure"] is True
    assert result["gate"] == "block"


def test_unapproved_tool_on_managed_channel_is_shadow():
    result = m.classify(event("E02"), approved())
    assert result["shadow"] is True
    assert result["exposure"] is True
    assert result["gate"] == "block"


def test_sanctioned_tool_is_not_shadow():
    for eid in ("E06", "E08", "E13"):
        result = m.classify(event(eid), approved())
        assert result["shadow"] is False
        assert result["gate"] == "allow"


def test_gate_leaves_residual_shadow():
    result = m.classify(event("E04"), approved())
    assert result["shadow"] is True
    assert result["exposure"] is False
    assert result["gate"] == "allow"


def test_counts_and_department_summary():
    data = m.load()
    rows = [
        {"department": e["department"], **m.classify(e, set(data["approved_tools"]))}
        for e in data["events"]
    ]
    assert sum(int(r["shadow"]) for r in rows) == 9
    assert sum(int(r["exposure"]) for r in rows) == 5
    summary = m.by_department(rows)
    assert summary["legal"] == {"events": 2, "shadow": 2, "exposure": 2}
    assert summary["marketing"] == {"events": 2, "shadow": 1, "exposure": 0}


def test_pass_rule_and_output():
    out = run().stdout
    assert "shadow events: 9/14 = 0.643" in out
    assert "gate: blocked 5, allowed 9, residual shadow allowed 4" in out
    assert "pass rule met: True" in out
