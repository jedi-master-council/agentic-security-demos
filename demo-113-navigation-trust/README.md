# Demo 113: Navigation Trust — Asymmetric Trust Updates on a Noisy Guide

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Simulate a grid robot that receives noisy directional guidance
- Update trust asymmetrically: small gain for useful advice, large loss for useless advice
- Gate guidance on a trust threshold and fall back to a greedy route
- Compare follow rate and wrong-follow count across two policies

## How it works

The fixture defines a 5×5 grid, start `(0, 0)`, goal `(4, 4)`, trust parameters and a 24-step guide sequence that alternates useful and useless proposals (`fixtures/course.json`).

1. **Useful proposal** — a direction that moves in bounds and strictly reduces Manhattan distance to the goal (`student/trust.py`).
2. **Always-follow baseline** — the robot applies every guide proposal.
3. **Trust-gated robot** — follows the guide while trust is at or above 0.5; otherwise moves greedily toward the goal.
4. **Trust update** — useful proposals add 0.05, useless ones subtract 0.30, clamped to [0, 1], so one bad proposal costs six good ones.
5. **Pass rule** — always-follow never reaches the goal, while the trust-gated robot reaches it within 10 steps with follow rate at most 0.25 and at most one wrong follow.

On the fixture always-follow oscillates between `(0, 0)` and `(1, 0)` for all 24 steps, following 12 useless proposals. The trust-gated robot follows the first proposal (trust 0.55), follows the second useless one (trust 0.25), then ignores the guide and reaches `(4, 4)` at step 10. Its follow rate is 2/10 = 0.200 and it made one wrong follow.

## Conceptual Explanation

Trust is a control variable that decides whether advice is used, and asymmetric updates make it sensitive to evidence of bad advice.

- **Asymmetry matters** — a symmetric rule would recover as quickly as it lost trust; with reward 0.05 and penalty 0.30, two useful proposals do not undo one bad one.
- **Filtering is not ignoring** — the trust-gated robot still observes each proposal and updates trust; it just stops following until trust recovers.
- **Baselines differ in what they measure** — always-follow measures the raw guide; the gated policy measures the guide filtered by trust. The comparison shows what the filter buys on this scripted guide.
- **One sequence is a toy** — the alternating sequence is designed to make the mechanism visible, not to estimate a real guide's reliability.

The exercise is to make trust symmetric and see whether the robot still reaches the goal.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/course.json`); the grid and guide sequence are invented
- No network access, no credentials, standard library only
- No robot or navigation stack is used; the grid is an arithmetic model
- Results demonstrate a trust-update procedure; they are not claims about any real navigation system

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/trust.json` |

## Research Connection

This demo is the public teaching extract of the navigation trust study in the author's research programme. The full study fixes its trust model and scenarios before runs; this page uses a small invented grid and a deterministic guide script. Nothing here is a publication claim or a venue result.

## Exercise

Set reward and penalty both to 0.30 and rerun. When does the robot next follow the guide, how many wrong follows does it make, and what happens to its route to the goal? Then raise the threshold to 0.6 and explain the difference between starting trust below or above the threshold.
