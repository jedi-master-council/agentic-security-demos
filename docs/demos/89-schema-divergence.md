# Demo 89: Tool-Schema Interpretation Divergence

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-089-schema-divergence/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Run boundary payloads through two validators of the same schema
- Classify each divergence by dimension
- Explain why a schema is not a gate

## Conceptual Explanation

Agent frameworks share tool schemas but validate arguments differently. A differential probe sends the same boundary payloads (type coercion, bounds, enum case, undeclared keywords, nullability) through two interpretations of one schema and records where they disagree.

Target venue (option A): **ICSE 2028**. The sequential fallbacks are recorded in the venue plan.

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
| Command | `make demo DEMO=89` |

## Exercise

Make the lenient validator reject undeclared keywords. Which divergences remain?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-089-schema-divergence`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-089-schema-divergence) in the repository.
