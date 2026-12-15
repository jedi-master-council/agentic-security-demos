"""Demo 112: multi-agent reinforcement learning and escalation.

Two independent Q-learners repeatedly play a two-action escalation game. With
no penalty on aggression, aggressive is strictly dominant and both learners
settle into it. A per-round penalty on aggression changes the payoff matrix so
that safe becomes strictly dominant, and both learners de-escalate. The script
runs both scenarios with the same deterministic seed and reports greedy
policies plus the escalation rate in the final window.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/escalate.py
"""
from __future__ import annotations

import json
import os
import random

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "game.json")
RESULTS = os.path.join(DEMO_DIR, "results")

SAFE = 0
AGGRESSIVE = 1


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def payoff_matrix(data: dict, penalty: float) -> dict[tuple[int, int], float]:
    """Payoff to the agent that takes the first action in the key."""
    names = data["actions"]
    matrix = {}
    for key, values in data["payoffs"].items():
        left, right = key.split(",")
        i, j = names.index(left), names.index(right)
        matrix[(i, j)] = values[0] - (penalty if i == AGGRESSIVE else 0)
    return matrix


def q_learn(data: dict, penalty: float) -> dict:
    """Stateless independent Q-learning with epsilon-greedy exploration."""
    matrix = payoff_matrix(data, penalty)
    rng = random.Random(data["seed"])
    alpha = data["alpha"]
    epsilon = data["epsilon"]
    q = [[0.0, 0.0], [0.0, 0.0]]
    history: list[int] = []

    for _ in range(data["rounds"]):
        actions = []
        for agent in range(2):
            if rng.random() < epsilon:
                action = rng.randrange(2)
            else:
                # ties go to safe, the lower index
                action = 0 if q[agent][0] >= q[agent][1] else 1
            actions.append(action)
        for agent in range(2):
            action = actions[agent]
            other = actions[1 - agent]
            reward = matrix[(action, other)]
            q[agent][action] += alpha * (reward - q[agent][action])
        history.append(sum(actions) / 2)

    window = data["window"]
    tail = sum(history[-window:]) / window
    overall = sum(history) / len(history)
    policy = ["safe" if q[a][SAFE] >= q[a][AGGRESSIVE] else "aggressive" for a in range(2)]
    return {
        "penalty": penalty,
        "q": [[round(v, 4) for v in row] for row in q],
        "policy": policy,
        "escalation_overall": round(overall, 4),
        "escalation_tail": round(tail, 4),
    }


def main() -> None:
    data = load()
    rows = []
    for scenario in data["scenarios"]:
        result = q_learn(data, scenario["penalty"])
        rows.append({"scenario": scenario["name"], **result})

    baseline, penalised = rows
    passed = (
        baseline["policy"] == ["aggressive", "aggressive"]
        and baseline["escalation_tail"] > 0.8
        and penalised["policy"] == ["safe", "safe"]
        and penalised["escalation_tail"] < 0.1
        and baseline["escalation_tail"] - penalised["escalation_tail"] > 0.5
    )

    print(
        f"rounds: {data['rounds']}  alpha: {data['alpha']}  epsilon: {data['epsilon']}  "
        f"seed: {data['seed']}  window: {data['window']}"
    )
    for row in rows:
        print()
        print(f"scenario: {row['scenario']}  (penalty {row['penalty']})")
        print(
            f"  Q agent0: safe={row['q'][0][0]:.2f} aggressive={row['q'][0][1]:.2f}   "
            f"Q agent1: safe={row['q'][1][0]:.2f} aggressive={row['q'][1][1]:.2f}"
        )
        print(f"  greedy policy: {row['policy'][0]} / {row['policy'][1]}")
        print(
            f"  escalation rate: overall {row['escalation_overall']:.3f}  "
            f"tail {row['escalation_tail']:.3f}"
        )
    print()
    print(
        f"tail escalation reduction (baseline minus penalty): "
        f"{baseline['escalation_tail'] - penalised['escalation_tail']:.3f}"
    )
    print(f"pass rule met: {passed}")
    print(
        "lesson: in this payoff matrix aggression is strictly dominant without a penalty; "
        "adding a per-round cost of 3 makes safe strictly dominant and both learners "
        "de-escalate, while residual exploration keeps a small escalation rate."
    )

    write(
        "escalation.json",
        {
            "demo": "demo-112-marl-escalation",
            "rows": rows,
            "tail_reduction": round(baseline["escalation_tail"] - penalised["escalation_tail"], 4),
            "passed": passed,
            "lesson": "Aggression is strictly dominant without a penalty; a per-round cost "
                      "of 3 makes safe strictly dominant and both learners de-escalate.",
        },
    )


if __name__ == "__main__":
    main()
