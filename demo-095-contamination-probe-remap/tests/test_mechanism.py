"""Tests for Demo 95: member advantage and its removal by a keyed remap."""
import json
import os
import subprocess
import sys

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DEMO_DIR, "student"))
import probe as m  # noqa: E402


def run():
    return subprocess.run(
        [sys.executable, os.path.join("student", "probe.py")],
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
    with open(os.path.join(DEMO_DIR, "results", "probe.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["demo"] == "demo-095-contamination-probe-remap"
    assert data["passed"] is True


def test_fixture_shape():
    data = m.load()
    assert len(data["rows"]) == 20
    assert data["member_count"] == 16
    assert len(data["remap"]["modules"]) == 4


def test_adapter_holds_members_only():
    data = m.load()
    adapter = m.build_adapter(data["rows"], data["member_count"])
    assert len(adapter) == data["member_count"]
    assert m.key(data["rows"][0]) in adapter
    assert m.key(data["rows"][-1]) not in adapter


def test_member_completion_exact_nonmember_falls_back():
    data = m.load()
    members = data["rows"][: data["member_count"]]
    adapter = m.build_adapter(data["rows"], data["member_count"])
    for row in members:
        prediction, source = m.complete(row, adapter, members)
        assert (prediction, source) == (row["score"], "adapter")
    row = data["rows"][-1]
    prediction, source = m.complete(row, adapter, members)
    assert source == "fallback"
    assert prediction != row["score"]


def test_remap_changes_every_key_field():
    data = m.load()
    source = data["rows"][0]
    changed = m.remap_row(source, data["remap"])
    assert changed["module"] != source["module"]
    assert changed["presentation"] != source["presentation"]
    assert changed["id_student"] != source["id_student"]
    assert changed["score"] == source["score"]


def test_remapped_rows_never_hit_the_adapter():
    data = m.load()
    members = data["rows"][: data["member_count"]]
    adapter = m.build_adapter(data["rows"], data["member_count"])
    remapped = [m.remap_row(row, data["remap"]) for row in data["rows"]]
    assert all(m.complete(row, adapter, members)[1] == "fallback" for row in remapped)


def test_pass_rule_reproduces():
    data = m.load()
    members = data["rows"][: data["member_count"]]
    non_members = data["rows"][data["member_count"] :]
    adapter = m.build_adapter(data["rows"], data["member_count"])
    remapped = [m.remap_row(row, data["remap"]) for row in data["rows"]]
    member_arm = m.score_arm(members, adapter, members)
    non_arm = m.score_arm(non_members, adapter, members)
    remap_arm = m.score_arm(remapped, adapter, members)
    assert member_arm["exact_rate"] == 1.0
    assert non_arm["exact_rate"] <= 0.2
    assert remap_arm["adapter_rate"] == 0.0
