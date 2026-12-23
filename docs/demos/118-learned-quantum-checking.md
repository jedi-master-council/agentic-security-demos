# Demo 118: Learned Quantum Checking — Verify the Claim, Price the Check

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-118-learned-quantum-checking/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Check a learned model's claimed accuracy against an independent estimate within epsilon
- Distinguish honest, degraded and undecided claims
- Compare the cost of certifying a model with the cost of relearning it
- Recognise when verification is the expensive option

## Conceptual Explanation

A checker that never sees the training data estimates accuracy from fresh samples and accepts a claim only if the estimate is within epsilon of it. That catches degraded models, but sampling to a tight epsilon is costly: for small models, relearning from scratch can be cheaper than certifying someone else's claim. The honest lesson is to price both routes before choosing.

Target venue (option A): **Quantum** (rolling, to verify). Options B and C are sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every model, claim and cost is invented
- No network access, no credentials, standard library only
- No quantum hardware is contacted; nothing here is a measured result

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=118` |
| Output | `demo-118-learned-quantum-checking/results/` |

## Research Connection

This demo is the public teaching extract of a learned-quantum-model checking study in the author's research programme. This page uses invented claims and costs. Nothing here describes a publication, a venue result or a measured effect.

---

Source: [`demo-118-learned-quantum-checking`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-118-learned-quantum-checking) in the repository.
