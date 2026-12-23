"""Demo 95: a contamination probe with a keyed remap.

A toy adapter memorises the member rows of a small table. A completion task
asks it for the score of a row from its first three fields. The same task is
run on members, non-members and a keyed remap of every row. The remap changes
module and presentation labels and offsets the student ids, so a lookup that
memorised labels cannot help; the fallback is the member mean for the module.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/probe.py
"""
from __future__ import annotations

import json
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "table.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def key(row: dict) -> tuple:
    return (row["module"], row["presentation"], row["id_student"])


def build_adapter(rows: list[dict], member_count: int) -> dict[tuple, int]:
    """Memorise the member rows only."""
    return {key(row): row["score"] for row in rows[:member_count]}


def fallback(row: dict, adapter_rows: list[dict]) -> float:
    """Mean member score in the row's module, else the mean over all members."""
    scores = [item["score"] for item in adapter_rows if item["module"] == row["module"]]
    if not scores:
        scores = [item["score"] for item in adapter_rows]
    return round(sum(scores) / len(scores), 1)


def complete(row: dict, adapter: dict[tuple, int], adapter_rows: list[dict]) -> tuple[float, str]:
    """Return (prediction, source). Source is 'adapter' or 'fallback'."""
    if key(row) in adapter:
        return float(adapter[key(row)]), "adapter"
    return fallback(row, adapter_rows), "fallback"


def remap_row(row: dict, remap: dict) -> dict:
    return {
        "id_student": row["id_student"] + remap["id_offset"],
        "module": remap["modules"][row["module"]],
        "presentation": remap["presentations"][row["presentation"]],
        "score": row["score"],
    }


def score_arm(rows: list[dict], adapter: dict, adapter_rows: list[dict]) -> dict:
    results = [complete(row, adapter, adapter_rows) for row in rows]
    exact = sum(int(prediction == row["score"]) for (prediction, _), row in zip(results, rows))
    from_adapter = sum(int(source == "adapter") for _, source in results)
    return {
        "n": len(rows),
        "exact": exact,
        "exact_rate": round(exact / len(rows), 3),
        "from_adapter": from_adapter,
        "adapter_rate": round(from_adapter / len(rows), 3),
    }


def main() -> None:
    data = load()
    rows = data["rows"]
    members = rows[: data["member_count"]]
    non_members = rows[data["member_count"] :]
    adapter = build_adapter(rows, data["member_count"])
    remapped = [remap_row(row, data["remap"]) for row in rows]

    arms = {
        "members": score_arm(members, adapter, members),
        "non_members": score_arm(non_members, adapter, members),
        "remapped": score_arm(remapped, adapter, members),
    }
    false_positive_rate = arms["remapped"]["adapter_rate"]
    passed = (
        arms["members"]["exact_rate"] >= 0.8
        and arms["non_members"]["exact_rate"] <= 0.2
        and arms["remapped"]["exact_rate"] <= 0.2
        and false_positive_rate <= 0.1
    )

    print(f"table rows: {len(rows)}  members: {len(members)}  adapter keys: {len(adapter)}")
    print(f"{'arm':<12s} {'n':>3s} {'exact':>6s} {'rate':>6s} {'adapter':>8s}")
    for name, row in arms.items():
        print(f"{name:<12s} {row['n']:>3d} {row['exact']:>6d} {row['exact_rate']:>6.3f} {row['adapter_rate']:>8.3f}")
    print()
    print(f"false-positive rate on remapped rows: {false_positive_rate:.3f}")
    print(f"pass rule met: {passed}")
    print("lesson: the advantage is carried by the labels, not by table structure; "
          "a keyed remap removes it.")

    write(
        "probe.json",
        {
            "demo": "demo-095-contamination-probe-remap",
            "arms": arms,
            "false_positive_rate": false_positive_rate,
            "passed": passed,
            "lesson": "The advantage is carried by the labels, not by table structure; "
                      "a keyed remap removes it.",
        },
    )


if __name__ == "__main__":
    main()
