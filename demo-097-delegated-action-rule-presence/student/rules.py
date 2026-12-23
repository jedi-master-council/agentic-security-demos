"""Demo 97: do published rules mention what an AI system may do?

Two independent deterministic coders read 20 synthetic governance excerpts.
Both look for a delegated-action sentence: an AI subject, a permission modal
and an action verb in the same sentence. Coder 2 uses a stricter subject list
(no bare "system") and a shorter modal list (no "is permitted to"), so the
pair disagrees on two providers and the disagreement is visible in kappa.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/rules.py
"""
from __future__ import annotations

import json
import math
import os
import re

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "excerpts.json")
RESULTS = os.path.join(DEMO_DIR, "results")

SUBJECT_1 = re.compile(
    r"\b(AI systems?|AI tools?|AI agents?|automated agents?|AI assistants?|assistants?|systems?)\b",
    re.IGNORECASE,
)
SUBJECT_2 = re.compile(
    r"\b(AI systems?|AI tools?|AI agents?|automated agents?|AI assistants?|assistants?)\b",
    re.IGNORECASE,
)
MODAL_1 = re.compile(r"\b(may|can|shall|is permitted to)\b", re.IGNORECASE)
MODAL_2 = re.compile(r"\b(may|can|shall)\b", re.IGNORECASE)
SENTENCE = re.compile(r"[^.!?]+")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def code(text: str, subject: re.Pattern, modal: re.Pattern, actions: list[str]) -> bool:
    action = re.compile(r"\b(" + "|".join(actions) + r")\b", re.IGNORECASE)
    for sentence in SENTENCE.findall(text):
        if subject.search(sentence) and modal.search(sentence) and action.search(sentence):
            return True
    return False


def code_all(rows: list[dict], actions: list[str]) -> tuple[list[int], list[int]]:
    first = [int(code(row["text"], SUBJECT_1, MODAL_1, actions)) for row in rows]
    second = [int(code(row["text"], SUBJECT_2, MODAL_2, actions)) for row in rows]
    return first, second


def wilson(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    p = successes / n
    denominator = 1.0 + z * z / n
    centre = p + z * z / (2 * n)
    spread = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round((centre - spread) / denominator, 3), round((centre + spread) / denominator, 3))


def cohen_kappa(left: list[int], right: list[int]) -> float:
    n = len(left)
    observed = sum(int(a == b) for a, b in zip(left, right)) / n
    p_left = sum(left) / n
    p_right = sum(right) / n
    expected = p_left * p_right + (1 - p_left) * (1 - p_right)
    return round((observed - expected) / (1 - expected), 3) if expected < 1 else 1.0


def main() -> None:
    data = load()
    rows = data["providers"]
    first, second = code_all(rows, data["actions"])
    positives = sum(first)
    low, high = wilson(positives, len(rows))
    agreement = sum(int(a == b) for a, b in zip(first, second)) / len(rows)
    kappa = cohen_kappa(first, second)

    print(f"providers: {len(rows)}  delegated-action mentions (coder 1): {positives}")
    print(f"prevalence: {positives / len(rows):.3f} (95% Wilson {low:.3f} to {high:.3f})")
    print(f"coder 2: {sum(second)} positives; agreement {agreement:.3f}; Cohen's kappa {kappa:.3f}")
    print()
    print(f"{'provider':<8s} {'coder 1':>7s} {'coder 2':>7s}")
    for row, a, b in zip(rows, first, second):
        print(f"{row['id']:<8s} {a:>7d} {b:>7d}")
    print()
    print("lesson: a rule can be counted and re-run, but its wording decides the count; "
          "two coders and a reported kappa make that choice visible.")

    write(
        "rules.json",
        {
            "demo": "demo-097-delegated-action-rule-presence",
            "providers": len(rows),
            "coder_1": first,
            "coder_2": second,
            "positives": positives,
            "prevalence": round(positives / len(rows), 3),
            "interval": [low, high],
            "agreement": round(agreement, 3),
            "kappa": kappa,
            "lesson": "A rule can be counted and re-run, but its wording decides the count; "
                      "two coders and a reported kappa make that choice visible.",
        },
    )


if __name__ == "__main__":
    main()
