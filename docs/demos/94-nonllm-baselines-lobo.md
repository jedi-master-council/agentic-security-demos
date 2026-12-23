# Demo 94: Non-LLM Baselines — Leave One Presentation Out

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-094-nonllm-baselines-lobo/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Read a leave-one-presentation-out evaluation of simple simulators
- Use a size-weighted total variation distance to compare distributions
- Separate a real baseline difference from the sampling floor at a small cell size
- See why pooling every presentation hides demographic composition

## Conceptual Explanation

The fixture holds 36 synthetic learners in three presentations and four demographic cells. Each presentation is held out in turn; the other two are the training set. Three deterministic baselines predict every held-out learner:

- **Persistence** — copy the last learner in the same cell;
- **Majority** — take the most common final result in the same cell;
- **Global** — take the most common final result across all training learners.

The metric is the size-weighted total variation distance between predicted and observed final-result distributions, `TVD = 0.5 * sum |p - q|`, computed inside each cell. A sampling floor draws from each cell's observed distribution 200 times, so a perfect simulator's distance at three learners per cell is visible.

On the fixture the cell-level majority has the lowest distance (0.278), persistence is next (0.389) and the global answer is worst (0.444). The floor is 0.164, below every baseline, so the ranking is not a sampling artefact.

Target venue (option A): **Computers & Education**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every learner, cell and result is invented (`fixtures/fixtures.json`)
- No network access, no credentials, standard library only
- The fixture is not the OULAD dataset and no real learner record is used
- Results demonstrate an evaluation calculation; they are not evidence about real cohorts

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | seeded sampling floor (`seed = 94`) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=94` |
| Output | `demo-094-nonllm-baselines-lobo/results/baselines.json` |

## Exercise

Add a fourth cell with one learner. How does the sampling floor move, and why does a single-learner cell make the comparison unstable?

## Research Connection

This demo distils, in simplified form, the procedure of the SAFE-ED-AGENT non-LLM baseline pilot (P1) in the author's research programme. The full pilot uses the nine 2013 OULAD presentations and 200 replicates per simulator; this page uses invented learners and a smaller replicate count. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-094-nonllm-baselines-lobo`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-094-nonllm-baselines-lobo) in the repository.
