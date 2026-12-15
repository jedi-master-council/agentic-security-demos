# Demo 113: Navigation Trust — Asymmetric Trust Updates on a Noisy Guide

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-113-navigation-trust/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Simulate a grid robot that receives noisy directional guidance
- Update trust asymmetrically: small gain for useful advice, large loss for useless advice
- Gate guidance on a trust threshold and fall back to a greedy route
- Compare follow rate and wrong-follow count across two policies

## Conceptual Explanation

The fixture defines a 5×5 grid, start `(0, 0)`, goal `(4, 4)`, trust parameters and a 24-step guide sequence that alternates useful and useless proposals.

- **Useful proposal** — a direction that moves in bounds and strictly reduces Manhattan distance to the goal;
- **Always-follow baseline** — the robot applies every guide proposal;
- **Trust-gated robot** — follows the guide while trust is at or above 0.5; otherwise moves greedily toward the goal;
- **Trust update** — useful proposals add 0.05, useless ones subtract 0.30, clamped to [0, 1], so one bad proposal costs six good ones;
- **Pass rule** — always-follow never reaches the goal, while the trust-gated robot reaches it within 10 steps with follow rate at most 0.25 and at most one wrong follow.

Always-follow oscillates between `(0, 0)` and `(1, 0)` for all 24 steps, following 12 useless proposals. The trust-gated robot follows the first proposal (trust 0.55), follows the second useless one (trust 0.25), then ignores the guide and reaches `(4, 4)` at step 10. Its follow rate is 2/10 = 0.200 and it made one wrong follow.

Target venue (option A): **Autonomous Robots**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- The grid and guide sequence are invented (`fixtures/course.json`)
- No network access, no credentials, standard library only
- No robot or navigation stack is used; the grid is an arithmetic model
- Results demonstrate a trust-update procedure; they are not claims about any real navigation system

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=113` |
| Output | `demo-113-navigation-trust/results/trust.json` |

## Exercise

Set reward and penalty both to 0.30 and rerun. When does the robot next follow the guide, how many wrong follows does it make, and what happens to its route to the goal? Then raise the threshold to 0.6 and explain the difference between starting trust below or above the threshold.

## Research Connection

This demo is the public teaching extract of the navigation trust study in the author's research programme. The full study fixes its trust model and scenarios before runs; this page uses a small invented grid and a deterministic guide script. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-113-navigation-trust`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-113-navigation-trust) in the repository.
