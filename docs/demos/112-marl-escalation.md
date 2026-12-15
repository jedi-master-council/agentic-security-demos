# Demo 112: MARL Escalation — Q-Learning and the Cost of Aggression

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-112-marl-escalation/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Run two independent Q-learners on a repeated two-action escalation game
- Identify when an action is strictly dominant in a payoff matrix
- Show how a per-round penalty on aggression can flip the dominant strategy
- Distinguish residual exploration from converged escalation

## Conceptual Explanation

The fixture defines a two-player payoff matrix, learning rate, exploration rate, round count and seed.

- **Payoff matrix** — safe/safe pays 3 each; aggressive against safe pays 5 to the aggressor and 1 to the other; aggressive/aggressive pays 2 each;
- **Q-learning** — each agent keeps a value per action and updates it after every round with learning rate 0.1 and discount 0 (the game is stateless);
- **Exploration** — each agent picks a random action with probability 0.1 and the greedy action otherwise, seeded deterministically;
- **Scenarios** — the same learners are run with a penalty of 0 and of 3 deducted from an aggressive player's payoff;
- **Pass rule** — baseline converges to aggressive/aggressive with tail escalation above 0.8, the penalised run converges to safe/safe below 0.1, and the reduction exceeds 0.5.

The baseline ends with greedy policy aggressive/aggressive and a tail escalation rate of 0.948 (overall 0.926). With the penalty of 3, both learners choose safe and the tail rate falls to 0.054, the residual coming from the 10% random exploration. The tail reduction is 0.894.

Target venue (option A): **Machine Learning**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- The payoff matrix is invented (`fixtures/game.json`)
- No network access, no credentials, standard library only
- No real multi-agent system is trained or connected
- Results demonstrate a learning calculation; they are not claims about any real deployment

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | deterministic PRNG (`random.Random(11)`) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=112` |
| Output | `demo-112-marl-escalation/results/escalation.json` |

## Exercise

Rerun with penalties 1, 2 and 2.5. At which penalty do the greedy policies switch from aggressive/aggressive to safe/safe, and does the switch match the point where safe becomes weakly or strictly dominant? Then change epsilon to 0.0 and compare the tail rates.

## Research Connection

This demo is the public teaching extract of the MARL escalation study in the author's research programme. The full study fixes its environment, seeds and analysis before runs; this page uses one invented payoff matrix and a fixed-seed Q-learner. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-112-marl-escalation`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-112-marl-escalation) in the repository.
