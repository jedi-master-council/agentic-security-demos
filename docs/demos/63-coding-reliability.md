# Demo 63: Policy-Coding Reliability

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-063-coding-reliability/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Compute Krippendorff's alpha for two coders on nominal data
- Report reliability per dimension rather than as one number
- Detect code drift on text that did not change

## Conceptual Explanation

Two language models of different families code the same institutional AI policies on four dimensions. Agreement is computed per dimension with Krippendorff's alpha, which corrects for agreement expected by chance. Re-coding policies whose text did not change between two archive waves shows whether a model is stable.

Target venue (option A): **Science and Engineering Ethics** (rolling journal). The sequential fallbacks are recorded in the venue plan.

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
| Command | `make demo DEMO=63` |

## Exercise

Make model B agree with model A on `assessment_rules` for u2 and u3. How far does alpha rise? Why does a dimension where almost every code is 1 give a fragile alpha?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-063-coding-reliability`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-063-coding-reliability) in the repository.
