# Demo 110: Certified Robustness — Randomised Smoothing and Exact Bounds

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Compute a one-sided Clopper-Pearson lower bound by inverting the binomial tail
- Compare the exact bound with a normal approximation and see which is more conservative
- Certify a radius only when the lower bound exceeds one half
- Abstain when the bound does not support a certificate

## How it works

The fixture gives four synthetic examples with the number of smoothed evaluations that agreed with the majority label, a smoothing sigma and a confidence level alpha (`fixtures/samples.json`).

1. **Binomial tail** — `P(X >= k)` is summed with `math.comb` for each candidate probability (`student/certify.py`).
2. **Clopper-Pearson lower bound** — bisection finds the p where that tail equals alpha; this is the exact one-sided lower confidence bound.
3. **Normal comparison** — `p_hat - z * sqrt(p_hat(1-p_hat)/n)` with `z` from `NormalDist().inv_cdf` is printed alongside.
4. **Certification** — if the exact lower bound exceeds 0.5, the radius is `sigma * Phi^{-1}(lower)`; otherwise the example abstains.
5. **Pass rule** — three examples certify, E03 abstains, and the normal approximation is not below the exact bound.

On the fixture E01 (184/200) has lower bound 0.8810 and radius 0.5901; E02 (78/100) has 0.7010 and radius 0.2636; E04 (126/200) scrapes through with 0.5702 and radius 0.0884. E03 (28/50) has lower bound 0.4343 and abstains. The mean gap of CP minus normal is -0.0080, so the normal approximation runs slightly optimistic here.

## Conceptual Explanation

A randomised-smoothing certificate is a claim with a stated confidence level, not a guarantee about every input.

- **Exact lower bound** — the Clopper-Pearson bound inverts the binomial tail exactly. It is conservative: with finitely many samples, the true agreement probability can be lower than the point estimate by more than a symmetric interval suggests.
- **Abstention** — when the lower bound is at or below one half, no positive radius follows. Reporting an abstention is the correct output, not a failure of the code.
- **Radius** — the certified radius grows with sigma and with the inverse normal of the bound; E04 shows how little radius a borderline lower bound buys.
- **Normal approximation is for contrast** — it is easier to compute but can fall below the exact bound; the demo reports both so the difference is visible.

The exercise is to change the sample counts and watch where the certification boundary sits.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/samples.json`); every count is invented
- No network access, no credentials, standard library only
- No model is smoothed or evaluated; the counts are fixture data
- Results demonstrate a certification calculation; they are not claims about any real model

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/certification.json` |

## Research Connection

This demo is the public teaching extract of the certified robustness study in the author's research programme. The full study fixes its sampling and confidence rules before evaluation; this page uses four invented count records and exact binomial arithmetic. Nothing here is a publication claim or a venue result.

## Exercise

Change E03 from 28 correct out of 50 to 30 correct out of 50. Does it certify, and what radius does it earn? Then lower alpha from 0.05 to 0.01 and check whether E04 still certifies; explain why the exact bound reacts to alpha the way it does.
