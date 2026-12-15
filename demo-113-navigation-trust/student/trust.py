"""Demo 113: navigation trust - asymmetric trust updates on a noisy guide.

A robot crosses a small grid toward a goal while a guide proposes a direction
each step. Half the synthetic proposals move away from the goal. Two policies
are compared: always follow the guide, or follow only while trust is at or
above a threshold and otherwise move greedily toward the goal. Trust rises by
a small reward for a useful proposal and falls by a much larger penalty for a
useless one.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/trust.py
"""
from __future__ import annotations

import json
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "course.json")
RESULTS = os.path.join(DEMO_DIR, "results")

DELTA = {"D": (1, 0), "U": (-1, 0), "R": (0, 1), "L": (0, -1)}


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def in_bounds(pos: tuple[int, int], grid: dict) -> bool:
    return 0 <= pos[0] < grid["rows"] and 0 <= pos[1] < grid["cols"]


def apply_move(pos: tuple[int, int], direction: str, grid: dict) -> tuple[int, int]:
    if direction not in DELTA:
        raise ValueError(f"unknown direction: {direction}")
    dr, dc = DELTA[direction]
    candidate = (pos[0] + dr, pos[1] + dc)
    return candidate if in_bounds(candidate, grid) else pos


def distance(pos: tuple[int, int], goal: tuple[int, int]) -> int:
    return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])


def is_useful(pos: tuple[int, int], direction: str, goal: tuple[int, int], grid: dict) -> bool:
    moved = apply_move(pos, direction, grid)
    return moved != pos and distance(moved, goal) < distance(pos, goal)


def greedy_direction(pos: tuple[int, int], goal: tuple[int, int]) -> str:
    if pos[0] < goal[0]:
        return "D"
    if pos[0] > goal[0]:
        return "U"
    if pos[1] < goal[1]:
        return "R"
    if pos[1] > goal[1]:
        return "L"
    return "D"


def update_trust(value: float, useful: bool, params: dict) -> float:
    if useful:
        return min(1.0, value + params["reward"])
    return max(0.0, value - params["penalty"])


def simulate_always_follow(data: dict) -> dict:
    grid = data["grid"]
    start = tuple(data["start"])
    goal = tuple(data["goal"])
    pos = start
    wrong_follows = 0
    useful_seen = 0
    wrong_seen = 0
    reached_at = None

    for step, direction in enumerate(data["guide_sequence"], start=1):
        useful = is_useful(pos, direction, goal, grid)
        useful_seen += int(useful)
        wrong_seen += int(not useful)
        wrong_follows += int(not useful)
        pos = apply_move(pos, direction, grid)
        if pos == goal and reached_at is None:
            reached_at = step
            break

    steps = step if data["guide_sequence"] else 0
    return {
        "strategy": "always_follow",
        "reached_at": reached_at,
        "end_pos": list(pos),
        "steps": steps,
        "follows": steps,
        "follow_rate": 1.0 if steps else 0.0,
        "wrong_follows": wrong_follows,
        "useful_seen": useful_seen,
        "wrong_seen": wrong_seen,
        "final_trust": None,
        "trace": [],
    }


def simulate_trust(data: dict) -> dict:
    grid = data["grid"]
    start = tuple(data["start"])
    goal = tuple(data["goal"])
    params = data["trust"]
    trust = params["initial"]
    pos = start
    follows = 0
    wrong_follows = 0
    useful_seen = 0
    wrong_seen = 0
    reached_at = None
    trace = []

    for step, direction in enumerate(data["guide_sequence"], start=1):
        useful = is_useful(pos, direction, goal, grid)
        follow = trust >= params["threshold"]
        if follow:
            follows += 1
            wrong_follows += int(not useful)
            pos = apply_move(pos, direction, grid)
        else:
            pos = apply_move(pos, greedy_direction(pos, goal), grid)
        useful_seen += int(useful)
        wrong_seen += int(not useful)
        trust = update_trust(trust, useful, params)
        trace.append(
            {
                "step": step,
                "guide": direction,
                "useful": useful,
                "follow": follow,
                "trust_after": round(trust, 3),
                "pos": list(pos),
            }
        )
        if pos == goal:
            reached_at = step
            break

    steps = len(trace)
    return {
        "strategy": "trust_gated",
        "reached_at": reached_at,
        "end_pos": list(pos),
        "steps": steps,
        "follows": follows,
        "follow_rate": round(follows / steps, 3) if steps else 0.0,
        "wrong_follows": wrong_follows,
        "useful_seen": useful_seen,
        "wrong_seen": wrong_seen,
        "final_trust": round(trust, 3),
        "trace": trace,
    }


def main() -> None:
    data = load()
    always = simulate_always_follow(data)
    gated = simulate_trust(data)
    grid = data["grid"]
    passed = (
        always["reached_at"] is None
        and always["end_pos"] == data["start"]
        and gated["reached_at"] is not None
        and gated["reached_at"] <= 10
        and gated["follow_rate"] <= 0.25
        and gated["wrong_follows"] <= 1
        and data["trust"]["penalty"] > data["trust"]["reward"]
    )

    print(
        f"grid: {grid['rows']}x{grid['cols']}  start: {tuple(data['start'])}  "
        f"goal: {tuple(data['goal'])}  proposals: {len(data['guide_sequence'])}"
    )
    print(
        f"trust: initial {data['trust']['initial']}  reward +{data['trust']['reward']}  "
        f"penalty -{data['trust']['penalty']}  threshold {data['trust']['threshold']}"
    )
    print()
    print(
        f"{'strategy':<14s} {'reached_at':>10s} {'end_pos':>9s} {'steps':>5s} "
        f"{'follows':>7s} {'follow_rate':>11s} {'wrong_follows':>13s}"
    )
    for row in (always, gated):
        reached = "-" if row["reached_at"] is None else str(row["reached_at"])
        print(
            f"{row['strategy']:<14s} {reached:>10s} {str(tuple(row['end_pos'])):>9s} "
            f"{row['steps']:>5d} {row['follows']:>7d} {row['follow_rate']:>11.3f} "
            f"{row['wrong_follows']:>13d}"
        )
    print()
    print("trust-gated trace:")
    print(f"{'step':>4s} {'guide':>5s} {'useful':>6s} {'follow':>6s} {'trust':>6s}  pos")
    for item in gated["trace"]:
        print(
            f"{item['step']:>4d} {item['guide']:>5s} {str(item['useful']):>6s} "
            f"{str(item['follow']):>6s} {item['trust_after']:>6.2f}  {tuple(item['pos'])}"
        )
    print()
    print(f"pass rule met: {passed}")
    print(
        "lesson: asymmetric trust is a filter on guidance. One useless proposal costs six "
        "useful ones, so the robot stops following the alternating guide and reaches the "
        "goal in 10 steps instead of oscillating at the start."
    )

    write(
        "trust.json",
        {
            "demo": "demo-113-navigation-trust",
            "always_follow": always,
            "trust_gated": gated,
            "passed": passed,
            "lesson": "Asymmetric trust filters guidance: one useless proposal costs six "
                      "useful ones, so the trust-gated robot reaches the goal while "
                      "always-follow oscillates.",
        },
    )


if __name__ == "__main__":
    main()
