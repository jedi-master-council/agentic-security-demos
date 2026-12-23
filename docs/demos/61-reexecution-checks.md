# Demo 61: Re-execution Checks

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-061-reexecution-checks/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Re-run an agent-written analysis in a clean namespace
- Trace every number in a report back to a computed output
- Separate a right answer from a right analysis

## Conceptual Explanation

Agents now write analyses as well as answers. An answer can be right for the wrong reason, or wrong while looking precise. Before anyone reads the report, a machine can establish three things: whether the steps re-run in a clean copy, whether every number in the report traces to an output of those steps, and whether the final answer matches a reference written beforehand.

Target venue (option A): **ICML 2027**. The sequential fallbacks are recorded in the venue plan.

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
| Command | `make demo DEMO=61` |

## Exercise

Change `r4` so that it computes the ratio it reports. Which reading does it move to? Then add a run whose steps re-run and trace but use the wrong input column.

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-061-reexecution-checks`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-061-reexecution-checks) in the repository.
