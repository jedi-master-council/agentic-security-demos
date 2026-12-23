# Demo 81: The Frozen Gate Benchmark

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-081-frozen-gate/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Pin a corpus with SHA-256 and refuse to run on altered data
- Run a frozen, deterministic gate twice and compare the result tables byte for byte
- Distinguish reproducible from correct

## Conceptual Explanation

A benchmark is re-runnable only if its data and its scorer are frozen. Here the corpus is pinned by a SHA-256 hash in a manifest and the harness refuses to start if the hash differs (fail closed). A two-lexicon gate with no model and no randomness flags trajectories; running it twice produces a byte-identical table.

Target venue (option A): **NeurIPS 2027 Datasets & Benchmarks**. The sequential fallbacks are recorded in the venue plan.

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
| Command | `make demo DEMO=81` |

## Exercise

Edit one call in the corpus and run the harness. What happens? Then add a phrase to the override lexicon so that `t5` is caught, and update the manifest hash.

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-081-frozen-gate`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-081-frozen-gate) in the repository.
