# Demo 110: Certified Robustness — Randomised Smoothing and Exact Bounds

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-110-certified-robustness/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Compute a one-sided Clopper-Pearson lower bound by inverting the binomial tail
- Compare the exact bound with a normal approximation and see which is more conservative
- Certify a radius only when the lower bound exceeds one half
- Abstain when the bound does not support a certificate

## Conceptual Explanation

The fixture gives four synthetic examples with the number of smoothed evaluations that agreed with the majority label, a smoothing sigma and a confidence level alpha.

- **Binomial tail** — `P(X >= k)` is summed with `math.comb` for each candidate probability;
- **Clopper-Pearson lower bound** — bisection finds the p where that tail equals alpha; this is the exact one-sided lower confidence bound;
- **Normal comparison** — `p_hat - z * sqrt(p_hat(1-p_hat)/n)` with `z` from `NormalDist().inv_cdf` is printed alongside;
- **Certification** — if the exact lower bound exceeds 0.5, the radius is `sigma * Phi^{-1}(lower)`; otherwise the example abstains;
- **Pass rule** — three examples certify, E03 abstains, and the normal approximation is not below the exact bound.

E01 (184/200) has lower bound 0.8810 and radius 0.5901; E02 (78/100) has 0.7010 and radius 0.2636; E04 (126/200) scrapes through with 0.5702 and radius 0.0884. E03 (28/50) has lower bound 0.4343 and abstains. The mean gap of CP minus normal is -0.0080.

Target venue (option A): **Machine Learning**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every count is invented (`fixtures/samples.json`)
- No network access, no credentials, standard library only
- No model is smoothed or evaluated; the counts are fixture data
- Results demonstrate a certification calculation; they are not claims about any real model

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=110` |
| Output | `demo-110-certified-robustness/results/certification.json` |

## Exercise

Change E03 from 28 correct out of 50 to 30 correct out of 50. Does it certify, and what radius does it earn? Then lower alpha from 0.05 to 0.01 and check whether E04 still certifies; explain why the exact bound reacts to alpha the way it does.

## Research Connection

This demo is the public teaching extract of the certified robustness study in the author's research programme. The full study fixes its sampling and confidence rules before evaluation; this page uses four invented count records and exact binomial arithmetic. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-110-certified-robustness`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-110-certified-robustness) in the repository.
