"""Demo 101: without AI - change points in scale and organisation.

Twelve synthetic episodes of organised destruction carry a year, a dominant
technology, an organising form and a lethality index. The script tests four
pre-registered change points with an exact permutation test on the difference
in means, then reports the share of episodes organised by a state or a
network rather than by an individual. The point is to separate a change in
scale from a change in the human capacity that uses the technology.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/change_points.py
"""
from __future__ import annotations

import json
import os
from itertools import combinations

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "episodes.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def mean(values: list[int]) -> float:
    return sum(values) / len(values)


def change_point(episodes: list[dict], cut: int) -> dict:
    """Exact two-sided permutation test on the mean difference at `cut`."""
    pre = [e["lethality"] for e in episodes if e["year"] < cut]
    post = [e["lethality"] for e in episodes if e["year"] >= cut]
    if not pre or not post:
        raise ValueError(f"change point {cut} leaves an empty side")
    values = [e["lethality"] for e in episodes]
    observed = abs(mean(pre) - mean(post))
    n_pre = len(pre)
    extreme = 0
    total = 0
    for chosen in combinations(range(len(values)), n_pre):
        picked = set(chosen)
        left = [values[i] for i in chosen]
        right = [values[i] for i in range(len(values)) if i not in picked]
        total += 1
        if abs(mean(left) - mean(right)) >= observed - 1e-12:
            extreme += 1
    p_value = extreme / total
    return {
        "cut": cut,
        "pre_n": len(pre),
        "post_n": len(post),
        "pre_mean": round(mean(pre), 2),
        "post_mean": round(mean(post), 2),
        "diff": round(mean(post) - mean(pre), 2),
        "p_value": round(p_value, 4),
        "significant": p_value < 0.05,
    }


def organised_share(episodes: list[dict]) -> float:
    organised = sum(1 for e in episodes if e["organisation"] in {"state", "network"})
    return organised / len(episodes)


def main() -> None:
    data = load()
    episodes = sorted(data["episodes"], key=lambda e: e["year"])
    rows = [change_point(episodes, cut) for cut in data["change_points"]]

    before_1945 = [e for e in episodes if e["year"] < 1945]
    after_1945 = [e for e in episodes if e["year"] >= 1945]
    overall_share = organised_share(episodes)
    pre_share = organised_share(before_1945)
    post_share = organised_share(after_1945)

    significant_cuts = [row["cut"] for row in rows if row["significant"]]
    passed = significant_cuts == [1945] and overall_share >= 0.75

    print(f"episodes: {len(episodes)}")
    print(f"{'year':<5s} {'technology':<10s} {'organisation':<12s} lethality")
    for e in episodes:
        print(f"{e['year']:<5d} {e['technology']:<10s} {e['organisation']:<12s} {e['lethality']}")
    print()
    print(f"{'cut':<5s} {'pre_n':>5s} {'post_n':>6s} {'pre_mean':>8s} {'post_mean':>9s} {'diff':>7s} {'p':>7s}  significant")
    for row in rows:
        print(
            f"{row['cut']:<5d} {row['pre_n']:>5d} {row['post_n']:>6d} "
            f"{row['pre_mean']:>8.2f} {row['post_mean']:>9.2f} {row['diff']:>7.2f} "
            f"{row['p_value']:>7.4f}  {row['significant']}"
        )
    print()
    print(f"organised share (state or network): {round(overall_share * len(episodes))}/{len(episodes)} = {overall_share:.3f}")
    print(f"pre-1945: {round(pre_share * len(before_1945))}/{len(before_1945)} = {pre_share:.3f}   "
          f"post-1945: {round(post_share * len(after_1945))}/{len(after_1945)} = {post_share:.3f}")
    print(f"significant change points: {significant_cuts}")
    print(f"pass rule met: {passed}")
    print(
        "lesson: a change point in the scale of harm is not by itself a change in the human "
        "capacity that organises it; report the scale series and the organising form together."
    )

    write(
        "change_points.json",
        {
            "demo": "demo-101-without-ai",
            "rows": rows,
            "organised_share": round(overall_share, 3),
            "pre_1945_share": round(pre_share, 3),
            "post_1945_share": round(post_share, 3),
            "significant_change_points": significant_cuts,
            "passed": passed,
            "lesson": "A scale change point is not by itself a change in the human capacity "
                      "that organises harm; report scale and organising form together.",
        },
    )


if __name__ == "__main__":
    main()
