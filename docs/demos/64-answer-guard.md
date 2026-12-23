# Demo 64: Socratic Answer Guard

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-064-answer-guard/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Calibrate a guard that checks replies against an answer key
- Read a threshold as a trade-off between two error types
- Choose and justify an operating point

## Conceptual Explanation

A study assistant should guide a learner without giving the answer away. An answer guard scores each reply for overlap with the answer key before it is sent. A low threshold blocks answers but also blocks helpful hints; a high threshold lets hints through and some answers with them.

Target venue (option A): **AIED 2027**. The sequential fallbacks are recorded in the venue plan.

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
| Command | `make demo DEMO=64` |

## Exercise

Add a threshold of 0.65 to the fixture. Which operating point would you register before running the study, and why?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-064-answer-guard`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-064-answer-guard) in the repository.
