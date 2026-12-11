# Demo 94: Non-LLM Baselines — Leave One Presentation Out

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Read a leave-one-presentation-out evaluation of simple simulators
- Use a size-weighted total variation distance to compare predicted and observed distributions
- Separate a real baseline difference from the sampling floor at a small cell size
- See why pooling every presentation hides demographic composition

## How it works

The fixture holds 36 synthetic learners in three presentations and four demographic cells. Each presentation is held out in turn; the other two are the training set. Three deterministic baselines predict every held-out learner:

1. **Persistence** — copy the final result of the last learner in the same cell (`student/baselines.py`).
2. **Majority** — take the most common final result in the same cell (`student/baselines.py`).
3. **Global** — take the most common final result across all training learners (`student/baselines.py`).
4. **Distance** — compare predicted and observed cell distributions with `TVD = 0.5 * sum |p - q|`, weighted by cell size (`student/baselines.py`).
5. **Floor** — draw from each cell's observed distribution 200 times to show the distance a perfect simulator still carries at three learners per cell (`student/baselines.py`).

On the fixture the cell-level majority has the lowest distance. Persistence copies one donor and is worse; the global answer ignores the cells and is worst. The floor is lower than every baseline, so the ranking is not a sampling artefact.

## Conceptual Explanation

The research question is whether a simulator reproduces the **final-result distribution** of a held-out presentation, not whether it predicts individual learners. Three choices follow:

- **Hold out a whole presentation.** Random row splits leak the same presentation into training and test.
- **Score inside cells.** A model can match the overall pass rate while missing every cell.
- **Compare with a floor.** At three learners per cell, even a perfect draw differs from the observed distribution. A baseline that does not clear the floor has shown nothing.

The baselines are deliberately weak. A weak baseline that is hard to beat is useful: it sets the bar an LLM simulator has to clear before its cost is justified.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixtures (`fixtures/fixtures.json`); every learner, cell and result is invented
- No network access, no credentials, standard library only
- The fixture is not the OULAD dataset and no real learner record is used
- Results demonstrate an evaluation calculation; they are not evidence about real cohorts

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | seeded sampling floor (`seed = 94`) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/baselines.json` |

## Research Connection

This demo distils, in simplified form, the procedure of the SAFE-ED-AGENT non-LLM baseline pilot (P1) in the author's research programme. The full pilot uses the nine 2013 OULAD presentations and 200 replicates per simulator; this page uses invented learners and a smaller replicate count. Nothing here is a publication claim or a venue result.

## Exercise

Add a fourth cell with one learner. How does the sampling floor move, and why does a single-learner cell make the comparison unstable?
