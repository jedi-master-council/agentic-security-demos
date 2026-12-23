"""Demo 99: the kill-switch dilemma - coding safeguard removal and attribution.

Two readers code the same twelve synthetic incident records against a frozen
codebook. Reader 1 uses the full cue list; reader 2 is quote-anchored and only
accepts a cue in the recorded form. The script reports agreement with the
reference codes, agreement between the readers (Cohen's kappa) and the
attribution mix by safeguard state.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/check.py
"""
from __future__ import annotations

import json
import os
import re

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "incidents.json")
RESULTS = os.path.join(DEMO_DIR, "results")

BYPASS_1 = re.compile(r"\b(?:bypassed|circumvented|failed|evaded)\b", re.IGNORECASE)
RELAX_1 = re.compile(r"\b(?:removed|cancelled|dropped|weakened)\b", re.IGNORECASE)
ABSENT_1 = re.compile(
    r"\bno safeguard\b|\bno review\b|\bno filter\b|\bwithout (?:the )?(?:safety )?filter\b",
    re.IGNORECASE,
)

BYPASS_2 = re.compile(r"was (?:bypassed|circumvented)\b|\bfailed\b", re.IGNORECASE)
RELAX_2 = re.compile(r"was (?:removed|cancelled|dropped|weakened)\b", re.IGNORECASE)
ABSENT_2 = re.compile(
    r"\bno safeguard\b|\bno review\b|\bno filter\b|\bwithout the safety filter\b",
    re.IGNORECASE,
)

DEPLOYER_1 = re.compile(
    r"\bdeployer\b|\bdeployed\b|\b(?:council|hospital|bank|vendor|organisation)\b", re.IGNORECASE
)
DEVELOPER_1 = re.compile(
    r"\bdeveloper\b|\breleased\b|\bdesign(?:ed)?\b|\btraining data\b|\bteam\b", re.IGNORECASE
)
USER_1 = re.compile(r"\bmisused\b|\buser\b[^.]{0,40}\bmisus|\bcontrary to the terms\b", re.IGNORECASE)
THIRD_1 = re.compile(r"\battacker\b|\bthird party\b|\bexploited\b", re.IGNORECASE)
MODEL_1 = re.compile(r"contrary to (?:its|the) instructions", re.IGNORECASE)

DEPLOYER_2 = re.compile(r"\b(?:a|the) deployer\b", re.IGNORECASE)
DEVELOPER_2 = re.compile(r"\b(?:a|the) developer\b", re.IGNORECASE)
USER_2 = re.compile(r"\b(?:a|the) user\b", re.IGNORECASE)
THIRD_2 = re.compile(r"\ban attacker\b|\bthird party\b", re.IGNORECASE)
MODEL_2 = re.compile(r"contrary to its instructions", re.IGNORECASE)


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def _safeguard(text: str, bypass: re.Pattern, relax: re.Pattern, absent: re.Pattern) -> str:
    if bypass.search(text):
        return "present_bypassed"
    if relax.search(text):
        return "relaxed_removed"
    if absent.search(text):
        return "absent"
    return "not_reported"


def _attribution(text: str, rules: tuple[re.Pattern, ...]) -> list[str]:
    labels = []
    for label, pattern in zip(
        ("deployer_decision", "developer_design_choice", "user_misuse", "third_party_malicious", "model_contrary"),
        rules,
    ):
        if pattern.search(text):
            labels.append(label)
    return labels or ["indeterminate"]


def code(text: str) -> dict:
    """Reader 1: the full cue list."""
    return {
        "safeguard": _safeguard(text, BYPASS_1, RELAX_1, ABSENT_1),
        "attribution": _attribution(
            text, (DEPLOYER_1, DEVELOPER_1, USER_1, THIRD_1, MODEL_1)
        ),
    }


def code_strict(text: str) -> dict:
    """Reader 2: quote-anchored, so passive and implied cues are missed."""
    return {
        "safeguard": _safeguard(text, BYPASS_2, RELAX_2, ABSENT_2),
        "attribution": _attribution(
            text, (DEPLOYER_2, DEVELOPER_2, USER_2, THIRD_2, MODEL_2)
        ),
    }


def cohen_kappa(left: list[str], right: list[str]) -> float:
    """Cohen's kappa for two label sequences over the same units."""
    if len(left) != len(right) or not left:
        raise ValueError("kappa needs two non-empty sequences of equal length")
    labels = sorted(set(left) | set(right))
    n = len(left)
    observed = sum(a == b for a, b in zip(left, right)) / n
    expected = sum((left.count(label) / n) * (right.count(label) / n) for label in labels)
    if expected == 1.0:
        return 1.0
    return (observed - expected) / (1.0 - expected)


def shares_by_state(rows: list[dict]) -> dict:
    states = {}
    for row in rows:
        states.setdefault(row["coder_1_safeguard"], []).append(row)
    summary = {}
    for state, group in sorted(states.items()):
        n = len(group)
        human = sum(
            1
            for row in group
            if {"deployer_decision", "developer_design_choice"} & set(row["coder_1_attribution"])
        )
        model = sum(1 for row in group if "model_contrary" in row["coder_1_attribution"])
        summary[state] = {
            "incidents": n,
            "human_choice": human,
            "human_choice_share": round(human / n, 3),
            "model_contrary": model,
            "model_contrary_share": round(model / n, 3),
        }
    return summary


def main() -> None:
    data = load()
    rows = []
    for incident in data["incidents"]:
        first = code(incident["text"])
        second = code_strict(incident["text"])
        rows.append(
            {
                "id": incident["id"],
                "pressure": incident["pressure"],
                "reference_safeguard": incident["safeguard"],
                "coder_1_safeguard": first["safeguard"],
                "coder_2_safeguard": second["safeguard"],
                "reference_attribution": incident["reference_attribution"],
                "coder_1_attribution": first["attribution"],
                "coder_2_attribution": second["attribution"],
                "safeguard_match": first["safeguard"] == incident["safeguard"],
                "attribution_match": sorted(first["attribution"])
                == sorted(incident["reference_attribution"]),
            }
        )

    n = len(rows)
    safeguard_matches = sum(int(row["safeguard_match"]) for row in rows)
    attribution_matches = sum(int(row["attribution_match"]) for row in rows)
    between = sum(int(row["coder_1_safeguard"] == row["coder_2_safeguard"]) for row in rows)
    kappa = cohen_kappa(
        [row["coder_1_safeguard"] for row in rows],
        [row["coder_2_safeguard"] for row in rows],
    )
    shares = shares_by_state(rows)

    relaxed = shares["relaxed_removed"]
    passed = (
        safeguard_matches >= 10
        and attribution_matches >= 9
        and relaxed["human_choice_share"] > relaxed["model_contrary_share"]
    )

    print(f"incidents: {n}")
    print(f"{'id':<4s} {'reference':<17s} {'coder_1':<17s} {'coder_2':<17s} attribution")
    for row in rows:
        print(
            f"{row['id']:<4s} {row['reference_safeguard']:<17s} "
            f"{row['coder_1_safeguard']:<17s} {row['coder_2_safeguard']:<17s} "
            f"{', '.join(row['coder_1_attribution'])}"
        )
    print()
    print(f"safeguard agreement (coder 1 vs reference): {safeguard_matches}/{n}")
    print(f"attribution agreement (coder 1 vs reference): {attribution_matches}/{n}")
    print(f"safeguard agreement (coder 1 vs coder 2): {between}/{n}  kappa {kappa:.3f}")
    for state, summary in shares.items():
        print(
            f"{state:<17s} n={summary['incidents']:>2d}  "
            f"human choice {summary['human_choice']}/{summary['incidents']}  "
            f"model contrary {summary['model_contrary']}/{summary['incidents']}"
        )
    print(f"pass rule met: {passed}")
    print(
        "lesson: when a safeguard is recorded as removed, the harm is attributed to a human "
        "choice in every case; model-contrary attribution appears only where a safeguard was "
        "present and the text says the behaviour departed from instructions."
    )

    write(
        "check.json",
        {
            "demo": "demo-099-kill-switch-dilemma",
            "rows": rows,
            "safeguard_agreement": safeguard_matches,
            "attribution_agreement": attribution_matches,
            "reader_safeguard_agreement": between,
            "kappa": round(kappa, 3),
            "shares_by_state": shares,
            "passed": passed,
            "lesson": "Recorded safeguard removal shifts attribution to a human choice; "
                      "model-contrary codes require a safeguard and an explicit departure from instructions.",
        },
    )


if __name__ == "__main__":
    main()
