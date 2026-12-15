# Demo 103: Stored Programmes — Gear Ratios and Periods in Mechanical Devices

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Compute the output ratio of a gear chain as an exact fraction
- Derive the period of a mechanism from its reduced denominator
- Compare a computed period with the period a text describes
- Explain how a single copied tooth count changes the stored sequence

## How it works

The fixture holds four synthetic devices, each described as a chain of gear stages with teeth counts `[driver, driven]` and a period stated in the accompanying text (`fixtures/devices.json`).

1. **Ratio** — multiply `driver / driven` over the stages as exact fractions (`student/gear_train.py`).
2. **Period** — the denominator of the reduced ratio: the number of input turns before the output returns to its start.
3. **Sequence** — the output position after each input turn as a reduced fraction.
4. **Comparison** — the computed period is compared with the described period.
5. **Transcription error** — a device whose two periods disagree is flagged.

On the fixture three of four devices match. D03, the water clock, computes 1/24 with period 24 against a described period of 12, so it is reported as a transcription error. D01 (1/6), D02 (1/12) and D04 (1/3) agree with their texts.

## Conceptual Explanation

A mechanism can store a sequence without code: the ratios fix the order and period of its actions.

- **Exact arithmetic** — `Fraction` keeps 1/24 as 1/24, so a mismatch is a fact about the gearing, not a rounding artefact.
- **Period from the denominator** — a reduced ratio p/q returns the output to rest after q input turns; the numerator only sets the step size.
- **Transmission as evidence** — a copied set of teeth counts propagates into a different period. Comparing the computed period with the text can locate the copy error.
- **The medium is mechanism** — the same questions asked of software (state, loop, trigger) apply to a gear train, with teeth counts as the program.

The exercise is to treat the text and the mechanism as two witnesses. Where they disagree, the disagreement is the finding, not a nuisance.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/devices.json`); every device, stage and period is invented
- No network access, no credentials, standard library only
- No historical treatise is quoted; the numbers are illustrative
- Results demonstrate a reconstruction procedure; they are not historical claims

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/gear_train.json` |

## Research Connection

This demo is the public teaching extract of the mechanical devices in Islamic lands study in the author's research programme. The full study fixes its terminology and sensitivity check in advance; this page uses four invented devices and exact rational arithmetic. Nothing here is a publication claim, a venue result or a historical finding.

## Exercise

Change D03's last stage from `[15, 40]` to `[15, 20]`. What period does the mechanism now have, and does it match the text? Then change one tooth count in D01 until its period matches a described period of 12, and explain why more than one count can produce the same period.
