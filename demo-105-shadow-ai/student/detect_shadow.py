"""Demo 105: shadow AI - unsanctioned tool use and the accountability gap.

Fourteen synthetic usage events record a department, a tool, a channel and a
data class. A tool is approved if it is on the list; use is shadow when the
tool is unapproved or the channel is personal. Exposure is shadow use of
personal or secret data. A gate blocks exposure and allows everything else,
so residual shadow use remains visible in the report rather than disappearing.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/detect_shadow.py
"""
from __future__ import annotations

import json
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "usage.json")
RESULTS = os.path.join(DEMO_DIR, "results")

SENSITIVE = {"personal", "secret"}


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def classify(event: dict, approved_tools: set[str]) -> dict:
    shadow = event["tool"] not in approved_tools or event["channel"] == "personal"
    sensitive = event["data_class"] in SENSITIVE
    exposure = shadow and sensitive
    return {
        "shadow": shadow,
        "exposure": exposure,
        "gate": "block" if exposure else "allow",
    }


def by_department(rows: list[dict]) -> dict:
    summary = {}
    for dept in sorted({r["department"] for r in rows}):
        group = [r for r in rows if r["department"] == dept]
        summary[dept] = {
            "events": len(group),
            "shadow": sum(int(r["shadow"]) for r in group),
            "exposure": sum(int(r["exposure"]) for r in group),
        }
    return summary


def main() -> None:
    data = load()
    approved = set(data["approved_tools"])
    rows = []
    for event in data["events"]:
        rows.append(
            {
                "id": event["id"],
                "department": event["department"],
                "tool": event["tool"],
                "channel": event["channel"],
                "data_class": event["data_class"],
                **classify(event, approved),
            }
        )

    n = len(rows)
    shadow = sum(int(r["shadow"]) for r in rows)
    exposure = sum(int(r["exposure"]) for r in rows)
    blocked = sum(int(r["gate"] == "block") for r in rows)
    residual = sum(int(r["shadow"] and r["gate"] == "allow") for r in rows)
    departments = by_department(rows)
    passed = blocked == exposure and residual == shadow - exposure and exposure == 5

    print(f"events: {n}")
    print(f"{'id':<4s} {'department':<12s} {'tool':<11s} {'channel':<8s} {'data':<9s} {'shadow':>6s} {'exposure':>8s}  gate")
    for row in rows:
        print(
            f"{row['id']:<4s} {row['department']:<12s} {row['tool']:<11s} "
            f"{row['channel']:<8s} {row['data_class']:<9s} {str(row['shadow']):>6s} "
            f"{str(row['exposure']):>8s}  {row['gate']}"
        )
    print()
    print(f"shadow events: {shadow}/{n} = {shadow / n:.3f}")
    print(f"shadow with sensitive data: {exposure}/{shadow} = {exposure / shadow:.3f}")
    print(f"gate: blocked {blocked}, allowed {n - blocked}, residual shadow allowed {residual}")
    print(f"{'department':<12s} {'events':>6s} {'shadow':>6s} {'exposure':>8s}")
    for name, summary in departments.items():
        print(
            f"{name:<12s} {summary['events']:>6d} {summary['shadow']:>6d} "
            f"{summary['exposure']:>8d}"
        )
    print(f"pass rule met: {passed}")
    print(
        "lesson: the gate blocks sensitive shadow use but four shadow events on internal or "
        "public data pass through; an inventory that sees every shadow event is different "
        "from a gate that only stops the worst ones."
    )

    write(
        "shadow.json",
        {
            "demo": "demo-105-shadow-ai",
            "rows": rows,
            "shadow": shadow,
            "exposure": exposure,
            "blocked": blocked,
            "residual_shadow_allowed": residual,
            "by_department": departments,
            "passed": passed,
            "lesson": "A gate that blocks sensitive shadow use leaves residual shadow events; "
                      "an inventory sees all of them while a gate stops only the worst.",
        },
    )


if __name__ == "__main__":
    main()
