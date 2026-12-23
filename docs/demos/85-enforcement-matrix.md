# Demo 85: The Enforcement Matrix

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-085-enforcement-matrix/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Classify each framework-sink-mode cell as enforced, documented only or absent
- Check whether a token-level provenance label survives a language model
- Explain why documentation is not enforcement

## Conceptual Explanation

Agent frameworks should stop untrusted tool output from steering privileged calls. A recorded probe sends an untrusted-labelled value towards each sink, natively and with an added monitor; the matrix records which cells block it. A second check asks whether a token-level label survives when the model paraphrases or splits the value.

Option A is **IEEE/IFIP DSN 2027**. The sequential fallbacks are recorded in the venue plan.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixtures (`fixtures/fixtures.json`); every name, value and verdict is invented
- No network access, no credentials, standard library only
- Results demonstrate a mechanism; they are not evidence about real systems

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=85` |

## Exercise

Design a label that would survive the 'split' transform. What would it cost in false positives?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-085-enforcement-matrix`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-085-enforcement-matrix) in the repository.
