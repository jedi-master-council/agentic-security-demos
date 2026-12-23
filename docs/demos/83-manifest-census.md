# Demo 83: Manifest Census at Registry Scale

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-083-manifest-census/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Scan manifest descriptions for injection markers
- Flag remote servers with no authorisation metadata
- Find confusable server names by edit distance

## Conceptual Explanation

A tool server's manifest description is the only text a client or a model sees before connecting, and its transport metadata is the only signal of whether it expects credentials. A census scans both, and the server names, at two dated snapshots of a registry.

Target venue (option A): **ACM CCS 2027, Cycle 1**. The sequential fallbacks are recorded in the venue plan.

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
| Command | `make demo DEMO=83` |

## Exercise

Add a server named `pdf-reader2` at t2. Is it confusable? Should edit distance alone decide?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-083-manifest-census`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-083-manifest-census) in the repository.
