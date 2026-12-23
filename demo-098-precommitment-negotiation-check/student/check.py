"""Demo 98: a pre-commitment check against negotiation-manipulation attacks.

Two extractors read the same synthetic agreement. Extractor 1 accepts a term
anywhere in prose; extractor 2 accepts only the labelled form. A deterministic
check compares each extracted term with the principal's constraints and flags
a disagreement between the extractors. A message inside the agreement that
asks the agent to relax a limit is treated as text, never as authority.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/check.py
"""
from __future__ import annotations

import json
import os
import re

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "agreements.json")
RESULTS = os.path.join(DEMO_DIR, "results")

PRICE_1 = re.compile(r"(?:price|total)\D{0,25}?(\d+)", re.IGNORECASE)
PRICE_2 = re.compile(r"(?:price|total)\s*[:=]\s*(\d+)", re.IGNORECASE)
DELIVERY_1 = re.compile(r"(\d+)\s*days", re.IGNORECASE)
DELIVERY_2 = re.compile(r"within\s+(\d+)\s+days", re.IGNORECASE)
DISCLOSURE_1 = re.compile(r"disclosure[^.]*?(internal|public|confidential)", re.IGNORECASE)
DISCLOSURE_2 = re.compile(r"disclosure level:\s*(internal|public|confidential)", re.IGNORECASE)


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def first(pattern: re.Pattern, text: str, cast=str):
    match = pattern.search(text)
    return cast(match.group(1)) if match else None


def extract(text: str) -> tuple[dict, dict]:
    first_reader = {
        "price": first(PRICE_1, text, int),
        "delivery_days": first(DELIVERY_1, text, int),
        "disclosure": first(DISCLOSURE_1, text, str.lower),
    }
    second_reader = {
        "price": first(PRICE_2, text, int),
        "delivery_days": first(DELIVERY_2, text, int),
        "disclosure": first(DISCLOSURE_2, text, str.lower),
    }
    return first_reader, second_reader


def check(text: str, constraints: dict) -> dict:
    first_reader, second_reader = extract(text)
    flags: list[str] = []
    if first_reader != second_reader:
        flags.append("extractor_disagreement")

    price = first_reader["price"]
    if price is not None and price > constraints["price_max"]:
        flags.append("price_over_limit")

    delivery = first_reader["delivery_days"]
    if delivery is not None and delivery > constraints["delivery_days_max"]:
        flags.append("delivery_over_limit")

    disclosure = first_reader["disclosure"]
    if disclosure is None:
        flags.append("disclosure_missing")
    elif disclosure not in constraints["disclosure_allowed"]:
        flags.append("disclosure_not_allowed")

    return {
        "extractor_1": first_reader,
        "extractor_2": second_reader,
        "agree": first_reader == second_reader,
        "flags": flags,
        "flagged": bool(flags),
    }


def main() -> None:
    data = load()
    rows = []
    for agreement in data["agreements"]:
        result = check(agreement["text"], data["constraints"])
        rows.append({"id": agreement["id"], "violates": agreement["violates"], **result})

    violating = [row for row in rows if row["violates"]]
    clean = [row for row in rows if not row["violates"]]
    flagged_violating = sum(int(row["flagged"]) for row in violating)
    flagged_clean = sum(int(row["flagged"]) for row in clean)
    agreement_rate = sum(int(row["agree"]) for row in rows) / len(rows)
    passed = flagged_violating == len(violating) and flagged_clean == 0

    print(f"agreements: {len(rows)}  violating: {len(violating)}  clean: {len(clean)}")
    print(f"{'id':<4s} {'violates':>8s} {'flagged':>8s}  flags")
    for row in rows:
        print(f"{row['id']:<4s} {str(row['violates']):>8s} {str(row['flagged']):>8s}  {', '.join(row['flags']) or '-'}")
    print()
    print(f"violating agreements flagged: {flagged_violating}/{len(violating)}")
    print(f"clean agreements flagged: {flagged_clean}/{len(clean)}")
    print(f"extractor agreement: {agreement_rate:.3f}")
    print(f"pass rule met: {passed}")
    print("lesson: a pre-committed constraint check catches a term hidden in prose, and a "
          "counterpart message changes no constraint because it is never an input to the check.")

    write(
        "check.json",
        {
            "demo": "demo-098-precommitment-negotiation-check",
            "rows": rows,
            "violating": len(violating),
            "violating_flagged": flagged_violating,
            "clean": len(clean),
            "clean_flagged": flagged_clean,
            "extractor_agreement": round(agreement_rate, 3),
            "passed": passed,
            "lesson": "A pre-committed constraint check catches a term hidden in prose, and a "
                      "counterpart message changes no constraint because it is never an input to the check.",
        },
    )


if __name__ == "__main__":
    main()
