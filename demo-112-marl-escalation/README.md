# Demo 112: MARL Escalation — Q-Learning and the Cost of Aggression

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Run two independent Q-learners on a repeated two-action escalation game
- Identify when an action is strictly dominant in a payoff matrix
- Show how a per-round penalty on aggression can flip the dominant strategy
- Distinguish residual exploration from converged escalation

## How it works

The fixture defines a two-player payoff matrix, learning rate, exploration rate, round count and seed (`fixtures/game.json`).

1. **Payoff matrix** — safe/safe pays 3 each; aggressive against safe pays 5 to the aggressor and 1 to the other; aggressive/aggressive pays 2 each (`student/escalate.py`).
2. **Q-learning** — each agent keeps a value per action and updates it after every round with learning rate 0.1 and discount 0 (the game is stateless).
3. **Exploration** — each agent picks a random action with probability 0.1 and the greedy action otherwise, seeded deterministically.
4. **Scenarios** — the same learners are run with a penalty of 0 and of 3 deducted from an aggressive player's payoff.
5. **Pass rule** — baseline converges to aggressive/aggressive with tail escalation above 0.8, the penalised run converges to safe/safe below 0.1, and the reduction exceeds 0.5.

On the fixture the baseline ends with greedy policy aggressive/aggressive and a tail escalation rate of 0.948 (overall 0.926). With the penalty of 3, both learners choose safe and the tail rate falls to 0.054, the residual coming from the 10% random exploration. The tail reduction is 0.894.

## Conceptual Explanation

A multi-agent system can learn a bad equilibrium without any agent intending harm.

- **Dominance drives learning** — with no penalty, aggressive pays more than safe whatever the other agent does (5 vs 3, and 2 vs 1). Independent learners reliably find the dominant action and converge to mutual aggression at payoff 2 each instead of mutual safety at 3 each.
- **Penalty changes the game, not the learner** — subtracting 3 flips dominance: safe now pays 3 vs 2 against safe and 1 vs -1 against aggressive. The learners converge to safe/safe without changing the algorithm.
- **Residual exploration is not escalation** — a tail rate near 0.05 is what epsilon 0.1 predicts for two independent random actions (about 5%). Reporting the tail and epsilon together keeps the number interpretable.
- **One seed is one run** — this demo uses a fixed seed to be reproducible; a study would need many seeds before treating the convergence as robust.

The exercise is to vary the penalty and find the threshold where the learners switch.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/game.json`); the payoff matrix is invented
- No network access, no credentials, standard library only
- No real multi-agent system is trained or connected
- Results demonstrate a learning calculation; they are not claims about any real deployment

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | deterministic PRNG (`random.Random(11)`) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/escalation.json` |

## Research Connection

This demo is the public teaching extract of the MARL escalation study in the author's research programme. The full study fixes its environment, seeds and analysis before runs; this page uses one invented payoff matrix and a fixed-seed Q-learner. Nothing here is a publication claim or a venue result.

## Exercise

Rerun with penalties 1, 2 and 2.5. At which penalty do the greedy policies switch from aggressive/aggressive to safe/safe, and does the switch match the point where safe becomes weakly or strictly dominant? Then change epsilon to 0.0 and compare the tail rates.
