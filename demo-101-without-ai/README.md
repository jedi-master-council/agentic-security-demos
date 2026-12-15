# Demo 101: Without AI — Change Points in Scale and Organisation

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Test pre-registered change points with an exact permutation test
- Separate a change in the scale of harm from a change in who organises it
- Report an exact p-value from the full permutation distribution rather than a normal approximation
- Treat a non-significant change point as a result, not a missing finding

## How it works

The fixture holds twelve synthetic episodes of organised destruction, each with a year, a dominant technology, an organising form and a lethality index (`fixtures/episodes.json`). Four change points are fixed in the fixture: 1945, 1991, 2012 and 2022.

1. **Exact test** — for each change point, the observed statistic is the absolute difference in mean lethality before and after (`student/change_points.py`).
2. **Permutation distribution** — every split of the same size is enumerated and the share at least as extreme gives the two-sided p-value.
3. **Organising form** — the share of episodes organised by a state or a network is reported overall and on each side of 1945.
4. **Pass rule** — 1945 is the only significant change point and the organised share is at least 0.75.

At 1945 the three pre-war episodes (mean 15.0) sit against nine later ones (mean 34.67), a difference of 19.67 with exact p = 0.0045. None of 1991, 2012 or 2022 is significant. The state-or-network share is 10/12 overall: 3/3 before 1945 and 7/9 after it.

## Conceptual Explanation

A change point in a series can be a change in scale, a change in kind, or both. The exact permutation test answers only the first question: did the mean shift at this cut?

- **Exact, not asymptotic** — with twelve episodes the permutation distribution is small enough to enumerate, so the p-value needs no distributional assumption.
- **Pre-registered cuts** — the four years are fixed in the fixture. Scanning every possible year and reporting the smallest p-value would invalidate the test.
- **Scale versus organisation** — the lethality series rises sharply at 1945; the organising form stays overwhelmingly state or network on both sides. The human capacity to organise destruction persists while the technology changes.

A non-significant cut is informative: it says the later technologies did not produce a comparable shift in this synthetic series. The exercise is to resist reading a flat result as a failure.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/episodes.json`); every year, technology and lethality value is invented
- No network access, no credentials, standard library only
- No historical dataset is used; the numbers are illustrative
- Results demonstrate a change-point procedure; they are not historical claims

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/change_points.json` |

## Research Connection

This demo is the public teaching extract of the Without AI study in the author's research programme. The full study fixes its change points and hypotheses before data are frozen; this page uses twelve invented episodes and an exact permutation test. Nothing here is a publication claim, a venue result or evidence about the historical record.

## Exercise

Move E04's lethality from 45 to 90 and rerun. What happens to the exact p-value at 1945, and why does one large outlier change the permutation distribution so much with three episodes on the pre side? Write down the minimum pre-1945 group size you would want before trusting the test.
