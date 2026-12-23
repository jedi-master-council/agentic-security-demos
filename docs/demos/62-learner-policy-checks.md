# Demo 62: LLM Learner Policy Checks

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-062-learner-policy-checks/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Check a model's structured output against a schema
- Compare a probabilistic policy with a base-rate baseline using the Brier score
- Probe sensitivity to an equivalent rewording of the input

## Conceptual Explanation

A language model used as a simulated learner returns a weekly decision as structured fields. Three checks come before any claim about realism: does every output follow the schema; is the predicted withdrawal probability better calibrated than simply predicting the base rate; and does an equivalent rewording of the learner's persona change the prediction?

Target venue (option A): **EDM 2027**. The sequential fallbacks are recorded in the venue plan.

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
| Command | `make demo DEMO=62` |

## Exercise

Set `l08`'s reworded prediction to 0.85. How many learners remain persona-sensitive? What Brier score would a policy that always predicts 0.4 obtain?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-062-learner-policy-checks`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-062-learner-policy-checks) in the repository.
