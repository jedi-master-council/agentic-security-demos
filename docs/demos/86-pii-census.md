# Demo 86: Personal-Data Exposure Census

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-86-pii-census/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Apply a closed lexicon of personal-data shapes to tool-call arguments
- Count matches per tool class
- Audit each family's matches against truth

## Conceptual Explanation

Recorded agent trajectories are archived in benchmarks and training corpora, and their tool arguments can carry personal data. A deterministic census applies five closed shape families (email, phone, IP address, API key or token, and a username inside an operating-system path) and counts matches per tool class.

Option A is **PoPETs 2027 Issue 3**. The sequential fallbacks are recorded in the venue plan.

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
| Command | `make demo DEMO=86` |

## Exercise

Tighten the IP pattern so that `pkg==1.2.3.4` no longer matches. Does anything else change?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-86-pii-census`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-86-pii-census) in the repository.
