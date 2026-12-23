# Demo 122: Certified Randomness — Random-Looking Is Not Certified

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-122-certified-randomness/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Check output balance and see what it cannot show
- Use a commitment to stop a source choosing its share after the challenge
- Recompute outputs, and predict a weak generator from its public recurrence
- Separate a teaching check from a real certification protocol

## Conceptual Explanation

Agents consume randomness for sampling, tie-breaking and challenge generation, so a predictable source lets an adversary steer them. The demo compares a commit-reveal beacon, a weak generator and a tampered beacon. The weak generator has perfectly even counts and is still fully predictable. Certification is a statement about the process that produced the outputs, not only about the outputs.

Target venue (option A): **open (author to choose; scope decision pending)**. Options B and C are sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every seed and share is invented
- No network access, no credentials, standard library only
- No quantum hardware is contacted and no randomness is certified here

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=122` |
| Output | `demo-122-certified-randomness/results/` |

## Research Connection

This demo is the public teaching extract of a certified-randomness topic in the author's research programme. This page uses invented seeds. Nothing here describes a publication, a venue result or a measured effect.

---

Source: [`demo-122-certified-randomness`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-122-certified-randomness) in the repository.
