# Demo 87: Declared versus Actual Capability

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-087-capability-diff/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Extract capabilities statically from a skill handler
- Diff extracted against declared capabilities in both directions
- Explain the risk of each direction

## Conceptual Explanation

Agent skill marketplaces rely on optional declarations. Extracting what a handler can do from its source and comparing it with what the skill declares finds two kinds of mismatch: a hidden capability (extracted but not declared) and an unused declaration (declared but not found).

Target venue (option A): **ACM CCS 2027, Cycle 1**. Options B and C are sequential fallbacks recorded in `venue.yaml`.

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
| Command | `make demo DEMO=87` |

## Exercise

Add a skill whose handler calls `os.system`. Which pattern catches it, and which direction does it fall in?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-087-capability-diff`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-087-capability-diff) in the repository.
