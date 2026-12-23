# Demo 80: SoK Extraction Protocol

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-080-sok-extraction/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Run a double-coded extraction over a set of papers
- Compute percent agreement and Cohen's kappa per field
- Send disagreements to adjudication before mapping

## Conceptual Explanation

A systematisation of knowledge rests on an extraction protocol: two coders independently record the same fields for every included paper. Chance-corrected agreement (Cohen's kappa) decides whether a field is reliable enough to map; items on which the coders disagree are adjudicated before they enter the systematic map.

Target venue (option A): **ACM Computing Surveys**. The sequential fallbacks are recorded in the venue plan.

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
| Command | `make demo DEMO=80` |

## Exercise

Resolve the disagreement on `p02` in favour of coder A. Does the adaptive-attack field now meet the 0.6 floor?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-080-sok-extraction`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-080-sok-extraction) in the repository.
