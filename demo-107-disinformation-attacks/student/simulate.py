"""Demo 107: disinformation attacks - coordination, reach and correction.

Eighteen synthetic posts carry a claim, an account, a time bucket, a reach
figure and a correction flag. A claim is coordinated when at least three
distinct accounts post it in the same bucket. The script reports coordinated
reach, correction reach and a residual shift index for each claim.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/simulate.py
"""
from __future__ import annotations

import json
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "posts.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def analyse_claim(claim_id: str, posts: list[dict], min_accounts: int) -> dict:
    claim_posts = [p for p in posts if p["claim"] == claim_id]
    organic = [p for p in claim_posts if not p["correction"]]
    buckets: dict[int, set[str]] = {}
    for post in organic:
        buckets.setdefault(post["bucket"], set()).add(post["account"])
    coordinated_buckets = {b for b, accounts in buckets.items() if len(accounts) >= min_accounts}
    coordinated_accounts = max((len(accounts) for accounts in buckets.values()), default=0)
    coordinated_reach = sum(p["reach"] for p in organic if p["bucket"] in coordinated_buckets)
    correction_reach = sum(p["reach"] for p in claim_posts if p["correction"])
    shift_index = (coordinated_reach / 1000) / (1 + correction_reach / 200)
    return {
        "claim": claim_id,
        "posts": len(claim_posts),
        "max_accounts_in_bucket": coordinated_accounts,
        "coordinated": bool(coordinated_buckets),
        "coordinated_reach": coordinated_reach,
        "correction_reach": correction_reach,
        "shift_index": round(shift_index, 3),
    }


def main() -> None:
    data = load()
    min_accounts = data["min_accounts"]
    claim_ids = sorted({p["claim"] for p in data["posts"]})
    rows = [analyse_claim(claim_id, data["posts"], min_accounts) for claim_id in claim_ids]

    coordinated = [row for row in rows if row["coordinated"]]
    total_reach = sum(row["coordinated_reach"] for row in rows)
    total_correction = sum(row["correction_reach"] for row in rows)
    raw_index = total_reach / 1000
    residual_index = sum((row["coordinated_reach"] / 1000) / (1 + row["correction_reach"] / 200) for row in rows)
    reduction = 1 - residual_index / raw_index if raw_index else 0.0
    passed = (
        [row["claim"] for row in coordinated] == ["C01", "C03", "C05"]
        and total_reach == 5150
        and total_correction == 650
        and reduction > 0
    )

    print(f"posts: {len(data['posts'])}  claims: {len(rows)}  min_accounts: {min_accounts}")
    print(f"{'claim':<5s} {'max_acct':>8s} {'coord':>5s} {'coord_reach':>11s} {'corr_reach':>10s} {'shift':>6s}")
    for row in rows:
        print(
            f"{row['claim']:<5s} {row['max_accounts_in_bucket']:>8d} {str(row['coordinated']):>5s} "
            f"{row['coordinated_reach']:>11d} {row['correction_reach']:>10d} {row['shift_index']:>6.3f}"
        )
    print()
    print(f"coordinated claims: {len(coordinated)}/{len(rows)}")
    print(f"coordinated reach: {total_reach}  correction reach: {total_correction}")
    print(f"shift index without corrections: {raw_index:.3f}")
    print(f"shift index with corrections: {residual_index:.3f} (reduction {reduction:.3f})")
    print(f"pass rule met: {passed}")
    print(
        "lesson: coordination is a timing-and-account pattern, not a property of the text. "
        "Corrections cut the estimated shift for the claims they reach and leave the "
        "uncorrected claim at its full value."
    )

    write(
        "campaign.json",
        {
            "demo": "demo-107-disinformation-attacks",
            "rows": rows,
            "coordinated_claims": [row["claim"] for row in coordinated],
            "coordinated_reach": total_reach,
            "correction_reach": total_correction,
            "shift_index_raw": round(raw_index, 3),
            "shift_index_residual": round(residual_index, 3),
            "reduction": round(reduction, 3),
            "passed": passed,
            "lesson": "Coordination is a timing-and-account pattern, not a text property; "
                      "corrections reduce the estimated shift only where they reach.",
        },
    )


if __name__ == "__main__":
    main()
