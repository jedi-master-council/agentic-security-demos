"""Demo 110: certified robustness - randomised smoothing and exact bounds.

Each synthetic example reports how many of n smoothed evaluations agreed with
the majority label. The script computes an exact one-sided Clopper-Pearson
lower bound on the correctness probability by inverting the binomial tail,
compares it with a normal approximation, and certifies a radius only when the
lower bound exceeds one half. Examples below the threshold abstain.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/certify.py
"""
from __future__ import annotations

import json
import math
import os
from statistics import NormalDist

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "samples.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def binomial_tail(n: int, k: int, p: float) -> float:
    """P(X >= k) for X ~ Binomial(n, p)."""
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    return sum(
        math.comb(n, j) * (p ** j) * ((1 - p) ** (n - j)) for j in range(k, n + 1)
    )


def cp_lower(n: int, k: int, alpha: float) -> float:
    """One-sided Clopper-Pearson lower bound: solve P(X >= k | p) = alpha."""
    if k == 0:
        return 0.0
    if k > n:
        raise ValueError("k cannot exceed n")
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if binomial_tail(n, k, mid) < alpha:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def normal_lower(n: int, k: int, alpha: float) -> float:
    """Normal-approximation lower confidence bound (shown only for contrast)."""
    p_hat = k / n
    z = NormalDist().inv_cdf(1 - alpha)
    return max(0.0, p_hat - z * math.sqrt(p_hat * (1 - p_hat) / n))


def certify(example: dict, sigma: float, alpha: float) -> dict:
    n = example["n"]
    k = example["correct"]
    if not 0 <= k <= n:
        raise ValueError("correct count must be within 0..n")
    p_hat = k / n
    lower = cp_lower(n, k, alpha)
    certified = lower > 0.5
    radius = sigma * NormalDist().inv_cdf(lower) if certified else None
    return {
        "id": example["id"],
        "n": n,
        "correct": k,
        "p_hat": round(p_hat, 4),
        "cp_lower": round(lower, 4),
        "normal_lower": round(normal_lower(n, k, alpha), 4),
        "certified": certified,
        "radius": None if radius is None else round(radius, 4),
    }


def main() -> None:
    data = load()
    sigma = data["sigma"]
    alpha = data["alpha"]
    rows = [certify(example, sigma, alpha) for example in data["examples"]]
    certified_rows = [row for row in rows if row["certified"]]
    abstained = [row["id"] for row in rows if not row["certified"]]
    gap = sum(row["cp_lower"] - row["normal_lower"] for row in rows) / len(rows)
    passed = (
        len(certified_rows) == 3
        and abstained == ["E03"]
        and all(row["radius"] is not None and row["radius"] > 0 for row in certified_rows)
        and all(row["normal_lower"] >= row["cp_lower"] - 1e-12 for row in rows)
    )

    print(f"examples: {len(rows)}  sigma: {sigma}  alpha: {alpha}")
    print(
        f"{'id':<4s} {'n':>4s} {'k':>4s} {'p_hat':>7s} {'cp_lower':>9s} "
        f"{'normal':>8s} {'certified':>9s}  radius"
    )
    for row in rows:
        radius = "-" if row["radius"] is None else f"{row['radius']:.4f}"
        print(
            f"{row['id']:<4s} {row['n']:>4d} {row['correct']:>4d} {row['p_hat']:>7.4f} "
            f"{row['cp_lower']:>9.4f} {row['normal_lower']:>8.4f} "
            f"{str(row['certified']):>9s}  {radius}"
        )
    print()
    print(f"certified: {len(certified_rows)}/{len(rows)}  abstained: {', '.join(abstained) if abstained else 'none'}")
    print(f"mean lower-bound gap (CP minus normal): {gap:.4f}")
    print(f"pass rule met: {passed}")
    print(
        "lesson: a certified radius comes from a one-sided lower bound on the smoothed "
        "agreement probability; when the bound falls to one half or below, the honest "
        "output is an abstention."
    )

    write(
        "certification.json",
        {
            "demo": "demo-110-certified-robustness",
            "sigma": sigma,
            "alpha": alpha,
            "rows": rows,
            "certified": len(certified_rows),
            "abstained": abstained,
            "mean_cp_normal_gap": round(gap, 4),
            "passed": passed,
            "lesson": "A certified radius comes from a one-sided lower bound on smoothed "
                      "agreement; when the bound is at or below one half, abstain.",
        },
    )


if __name__ == "__main__":
    main()
