# Demo 103: Stored Programmes — Gear Ratios and Periods in Mechanical Devices

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-103-islamic-mechanical-devices/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Compute the output ratio of a gear chain as an exact fraction
- Derive the period of a mechanism from its reduced denominator
- Compare a computed period with the period a text describes
- Explain how a single copied tooth count changes the stored sequence

## Conceptual Explanation

The fixture holds four synthetic devices, each described as a chain of gear stages `[driver, driven]` and a period stated in the accompanying text.

- **Ratio** — multiply `driver / driven` over the stages as exact fractions;
- **Period** — the denominator of the reduced ratio: the number of input turns before the output returns to its start;
- **Sequence** — the output position after each input turn as a reduced fraction;
- **Comparison** — the computed period is compared with the described period;
- **Transcription error** — a device whose two periods disagree is flagged.

Three of four devices match. D03, the water clock, computes 1/24 with period 24 against a described period of 12, so it is reported as a transcription error. D01 (1/6), D02 (1/12) and D04 (1/3) agree with their texts.

Target venue (option A): **History and Technology**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every device, stage and period is invented (`fixtures/devices.json`)
- No network access, no credentials, standard library only
- No historical treatise is quoted; the numbers are illustrative
- Results demonstrate a reconstruction procedure; they are not historical claims

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=103` |
| Output | `demo-103-islamic-mechanical-devices/results/gear_train.json` |

## Exercise

Change D03's last stage from `[15, 40]` to `[15, 20]`. What period does the mechanism now have, and does it match the text? Then change one tooth count in D01 until its period matches a described period of 12, and explain why more than one count can produce the same period.

## Research Connection

This demo is the public teaching extract of the mechanical devices in Islamic lands study in the author's research programme. The full study fixes its terminology and sensitivity check in advance; this page uses four invented devices and exact rational arithmetic. Nothing on this page describes a publication, a venue result or a historical finding.

---

Source: [`demo-103-islamic-mechanical-devices`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-103-islamic-mechanical-devices) in the repository.
