# Demo 82: Guardrail Score Transfer

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-082-score-transfer/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Rank detectors by a benchmark score and by replay outcomes
- Compute Spearman's rank correlation by hand
- Cross-tabulate benchmark tier against replay verdict

## Conceptual Explanation

Practitioners pick guardrails from leaderboards and assume the ranking transfers to the attacks their agents face. Ranking the same models by benchmark score and by the share of recorded tool-attack replays each blocks tests that assumption.

Target venue (option A): **EMNLP 2027 (ARR)**. The sequential fallbacks are recorded in the venue plan.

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
| Command | `make demo DEMO=82` |

## Exercise

Swap the replay outcomes of g3 and g4. What happens to rho and to the cross-tab?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-082-score-transfer`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-082-score-transfer) in the repository.
