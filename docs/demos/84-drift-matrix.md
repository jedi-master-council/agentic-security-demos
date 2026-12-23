# Demo 84: Longitudinal Drift Matrix

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-084-drift-matrix/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Count privileged call sites per release
- Compute per-transition deltas and a review rule
- Relate sink growth to code growth

## Conceptual Explanation

Engineers who pin an agent framework must decide how much review each upgrade needs. Counting privileged sinks (shell, code evaluation, network egress, file writes) per release gives a drift matrix; a rule such as 'review any transition that adds a shell or evaluation site' turns it into a review plan.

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
| Command | `make demo DEMO=84` |

## Exercise

Change the rule to flag any increase in network egress as well. How many transitions now need review?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-084-drift-matrix`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-084-drift-matrix) in the repository.
