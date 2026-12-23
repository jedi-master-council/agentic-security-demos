# Demo 119: PQ Delegation Chains — Signature Size Across Hops

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-119-pq-delegation-chains/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Accumulate signature size across a multi-hop agent delegation chain
- Compare classical and post-quantum signature overhead per hop
- Check a chain against a size cap and a verification-time budget
- Read a failed cap as a design constraint, not a rounding error

## Conceptual Explanation

Every delegation hop appends a signature. Post-quantum signatures are far larger than classical ones, so a chain that fits comfortably with classical signatures can breach a message-size cap after a few PQ hops, even when verification stays fast. The exercise is to find the hop where the cap breaks and decide what to drop, compress or re-issue.

Target venue (option A): **open (author to choose)**. Options B and C are sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Signature sizes are published parameter sizes; every timing, cap and budget is invented
- No network access, no credentials, standard library only
- No real keys or signatures are generated

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=119` |
| Output | `demo-119-pq-delegation-chains/results/` |

## Research Connection

This demo is the public teaching extract of a post-quantum delegation study in the author's research programme. This page uses published signature sizes with invented timings and limits. Nothing here describes a publication, a venue result or a measured effect.

---

Source: [`demo-119-pq-delegation-chains`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-119-pq-delegation-chains) in the repository.
