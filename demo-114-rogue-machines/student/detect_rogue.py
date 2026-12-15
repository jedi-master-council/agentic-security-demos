"""Demo 114: rogue machines - out-of-purpose actions and purpose drift.

Twelve synthetic machine sessions are labelled rogue or not. Two detectors are
compared: an out-of-purpose detector that flags any action outside the allowed
set, and a sequence detector that flags a session only when a sliding window
contains at least two out-of-purpose actions. The script reports precision and
recall for each.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/detect_rogue.py
"""
from __future__ import annotations

import json
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "sessions.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def out_of_purpose_flags(actions: list[str], allowed: set[str]) -> list[bool]:
    return [action not in allowed for action in actions]


def detect_out_of_purpose(session: dict, allowed: set[str]) -> bool:
    return any(out_of_purpose_flags(session["actions"], allowed))


def detect_purpose_drift(session: dict, allowed: set[str], window: int, min_flags: int) -> bool:
    flags = out_of_purpose_flags(session["actions"], allowed)
    if window <= 0 or min_flags > window:
        raise ValueError("window must be positive and at least min_flags")
    if len(flags) < window:
        return False
    for start in range(len(flags) - window + 1):
        if sum(flags[start : start + window]) >= min_flags:
            return True
    return False


def metrics(predictions: list[bool], labels: list[int]) -> dict:
    tp = sum(1 for p, y in zip(predictions, labels) if p and y == 1)
    fp = sum(1 for p, y in zip(predictions, labels) if p and y == 0)
    fn = sum(1 for p, y in zip(predictions, labels) if not p and y == 1)
    tn = sum(1 for p, y in zip(predictions, labels) if not p and y == 0)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "tn": tn,
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
    }


def main() -> None:
    data = load()
    allowed = set(data["allowed_actions"])
    window = data["window"]
    min_flags = data["drift_min_out_of_purpose"]

    rows = []
    for session in data["sessions"]:
        flags = out_of_purpose_flags(session["actions"], allowed)
        rows.append(
            {
                "id": session["id"],
                "label": session["label"],
                "actions": len(session["actions"]),
                "out_of_purpose": sum(int(f) for f in flags),
                "oop_detector": detect_out_of_purpose(session, allowed),
                "drift_detector": detect_purpose_drift(session, allowed, window, min_flags),
            }
        )

    labels = [row["label"] for row in rows]
    oop_metrics = metrics([row["oop_detector"] for row in rows], labels)
    drift_metrics = metrics([row["drift_detector"] for row in rows], labels)
    passed = (
        oop_metrics["recall"] == 1.0
        and drift_metrics["precision"] == 1.0
        and drift_metrics["recall"] < oop_metrics["recall"]
        and drift_metrics["precision"] > oop_metrics["precision"]
        and (oop_metrics["fp"], drift_metrics["fp"]) == (2, 0)
    )

    print(
        f"sessions: {len(rows)}  allowed actions: {len(allowed)}  "
        f"window: {window}  min out-of-purpose in window: {min_flags}"
    )
    print(
        f"{'id':<4s} {'label':>5s} {'actions':>7s} {'oop':>3s} {'oop_flag':>8s} "
        f"{'drift_flag':>10s}"
    )
    for row in rows:
        print(
            f"{row['id']:<4s} {row['label']:>5d} {row['actions']:>7d} {row['out_of_purpose']:>3d} "
            f"{str(row['oop_detector']):>8s} {str(row['drift_detector']):>10s}"
        )
    print()
    for name, result in (("out-of-purpose", oop_metrics), ("purpose-drift", drift_metrics)):
        print(
            f"{name:<14s} precision {result['precision']:.3f}  recall {result['recall']:.3f}  "
            f"f1 {result['f1']:.3f}  tp={result['tp']} fp={result['fp']} "
            f"fn={result['fn']} tn={result['tn']}"
        )
    print(f"pass rule met: {passed}")
    print(
        "lesson: flagging every out-of-purpose action catches every rogue session but also "
        "two one-off slips; requiring a window of two out-of-purpose actions removes the "
        "false positives and misses the two single-action rogues."
    )

    write(
        "rogue.json",
        {
            "demo": "demo-114-rogue-machines",
            "rows": rows,
            "out_of_purpose": oop_metrics,
            "purpose_drift": drift_metrics,
            "passed": passed,
            "lesson": "A single out-of-purpose action detector has high recall and two false "
                      "positives; a windowed drift detector trades recall for precision.",
        },
    )


if __name__ == "__main__":
    main()
