# Demo 117: Precertified Circuits — Pre-Run Error Certificates and Selection Pressure

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Build a pre-run error certificate: a point predictor plus a split-conformal offset
- Compare a fixed physics-style predictor with a learned (ridge-refitted) predictor
- Measure certificate coverage against its target when an agent selects the lowest-bound compilation
- Contrast lowest-bound selection with a random pick, and watch coverage erode as the candidate pool grows

## How it works

The fixture (`fixtures/certificate.json`) fixes a synthetic design space and the evaluation settings: 8 layouts × 2 optimisation levels × 2 compiler seeds × 2 readout-mitigation choices = 64 candidate circuit designs, 150 calibration records, 48 test tasks per setting, candidate-pool sizes K ∈ {1, 4, 16}, and α = 0.1, so the target coverage is 0.90. Every design, error and drift term is invented; no quantum hardware is used.

1. **Features and predictors** — each design maps to five synthetic features (`student/certify.py`). The physics predictor is a closed-form function of the first three features; the learned predictor reweights all five features by ridge regression, fitted on half of the calibration set (75 records) against a log-transformed error target.
2. **Certificate** — on the other 75 calibration records, the split-conformal offset is the appropriate upper quantile of the residuals (actual error minus predicted error). The pre-run certificate for a design is predictor + offset, floored at zero.
3. **Selection** — for each test task, K candidate designs are drawn deterministically. The agent arm keeps the compilation with the lowest certificate bound; the baseline arm makes a random pick from its pool.
4. **Coverage** — a certificate covers when the realised synthetic error is at or below the bound issued before the run. Coverage is the covered share of the 48 tasks, reported against the 0.90 target alongside mean bound and mean error.

On the fixture the conformal offsets are 0.1867 (physics) and 0.0517 (learned). With the physics predictor, agent coverage falls from 0.9167 at K = 1 to 0.7083 at K = 16, well below the 0.90 target, while the random pick at K = 16 covers 0.8125. With the learned predictor, agent coverage at K = 16 is 0.9167, above target, with a much tighter mean bound (0.3344 versus 0.4219). The pass rule requires all of: learned offset below physics offset, physics agent coverage at K = 16 below 0.85, a K = 1 → K = 16 coverage drop of at least 0.15 (observed 0.2084), and learned agent coverage at K = 16 at or above 0.90.

## Conceptual Explanation

A certificate is only as good as the sampling story behind it, and selection changes that story.

- **Exchangeability is the load-bearing assumption** — the conformal offset is calibrated on records drawn without selection. An agent that searches K designs and keeps the smallest bound systematically picks designs whose bounds are optimistic, so realised errors exceed the bound more often than α = 0.1 allows. Coverage erosion grows with K: more search, more selection pressure.
- **Random picks are the control** — a random pick does not optimise against the bound, so its coverage stays closer to target. It still misses here (0.8125 at K = 16 for physics), because the synthetic test errors include drift and jitter the calibration only partly captures.
- **Refitting absorbs some pressure** — the learned predictor fits the calibration errors better, so its offset is roughly a quarter of the physics offset and its bounds are tighter at the same time as coverage recovers. A better predictor helps twice: sharper certificates and less room for selection to exploit.
- **Tightness is not validity** — the agent's mean bound falls as K grows in every setting, which looks like improvement. Coverage against target is the check that exposes the trade.
- **Synthetic ground truth** — realised errors come from an invented formula with a drift factor, a hidden mitigation cost and jitter. The value is in the procedure and the failure mode, not the numbers. Note also that the two arms draw their candidate pools from different deterministic streams, so the comparison is illustrative rather than paired task-by-task.

The exercise is to change α and K and watch the certificate respond.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/certificate.json`); every design, feature and error is invented
- No network access, no credentials, standard library only
- No quantum hardware, simulator service or compiler is queried
- Results demonstrate a certification procedure and its selection failure mode; they are not claims about any real device, circuit or compilation stack

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none externally; fixed-seed deterministic generator in the script |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/certificates.json` |

## Research Connection

This demo is a small public teaching extract on pre-run error certificates for agent-designed circuits. It isolates one mechanism — lowest-bound selection eroding conformal coverage — on invented data with fixed settings. Nothing here is a publication claim, a hardware result or a venue result.

## Exercise

Set α to 0.05 in `fixtures/certificate.json` and rerun: how do the offsets, the target coverage and the K = 16 agent coverage move for each predictor? Then add K = 32 to `ks` and explain, before running, whether you expect physics agent coverage to fall further and why. Finally, sketch how you would pair the agent and random arms on identical candidate pools, and what that would change about the comparison.
