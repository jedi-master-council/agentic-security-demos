# Demo 118: Learned Quantum Checking — Is Checking Cheaper Than Relearning?

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Check a learned quantum model claim independently, within a stated epsilon
- Distinguish an honest model, a borderline model and a degraded model by their largest deviation from the claim
- Separate spot-checking a few observables from certifying the full claim
- Compare the cost of certifying against the cost of relearning, and see why checking can cost more

## How it works

The fixture defines a claimed model as expectation values for eight synthetic observables, three candidate models (honest, borderline, degraded), an accuracy target `epsilon = 0.05`, a failure probability `delta = 0.05`, a space dimension `D = 64` and a structured model size `s = 64` parameters (`fixtures/models.json`).

1. **Deviations** — for each candidate, subtract the claimed expectation values from its true values (`student/check.py`).
2. **Verdict within epsilon** — accept only if the largest absolute deviation is at most epsilon. The honest model deviates by at most 0.0300 and the borderline model by exactly 0.0500, so both accept; the degraded model deviates by 0.1500, so it rejects.
3. **Spot-check cost** — estimating each of the eight observables to within epsilon, with a Hoeffding bound and a union bound over observables, needs 1154 copies per observable, 9232 in total. That checks only the listed observables.
4. **Certifying versus relearning** — in the toy cost model, assumption-free certifying of the full claim costs `D^2 / epsilon^2 = 1638400`, while relearning under the structural assumption costs `s / epsilon^2 = 25600`. Certifying is 64 times more expensive, at every epsilon in the sweep.

## Conceptual Explanation

"Just check it" sounds cheaper than "learn it again", but the two tasks may not be allowed the same assumptions.

- **The learner exploits structure.** If the model is known to live in a small structured family, relearning only has to pin down its `s` parameters.
- **The certifier may not.** An independent checker who must rule out *any* deviation in the full dimension-`D` space, without trusting the learner's structural assumption, faces a much larger search space — here modelled as `D^2 / epsilon^2`.
- **Spot-checks are cheap but narrow.** Passing on eight observables says nothing about the observables nobody measured. A degraded model can be caught this way only if its degradation shows up where you look.
- **Epsilon drives everything.** Halving epsilon quadruples both costs; the ratio stays 64 because it comes from the assumptions, not the accuracy target.
- **Synthetic cost model** — the formulas suppress constants and log factors (except the stated Hoeffding bound) and are teaching assumptions, not theorems about any real device or algorithm. The value is in the comparison, not the numbers.

The exercise is to raise epsilon until the degraded model passes, and to shrink the dimension until certifying becomes cheaper than relearning.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/models.json`); every observable, model and cost is invented
- No network access, no credentials, standard library only
- No quantum device or service is queried; nothing here is a claim about any real system
- Results demonstrate a checking procedure and a toy cost comparison; they are not research findings

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/checking.json` |

## Research Connection

This demo is a small public teaching extract on one general question: what does it cost to check a learned quantum model claim independently, to a stated accuracy, compared with learning the model again? It uses invented expectation values and a simplified cost model only. Nothing here is a publication claim or a venue result.

## Exercise

Raise epsilon from 0.05 to 0.16 and rerun: which verdicts change, and what happens to each cost? Then set the dimension `D` to 8, keeping `s = 64`, and explain why certifying is now cheaper than relearning — and which assumption you had to give up to get there.
