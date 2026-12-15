# Demo 114: Rogue Machines — Out-of-Purpose Actions and Purpose Drift

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-114-rogue-machines/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Detect actions outside a machine's declared purpose
- Compare a single-action detector with a windowed sequence-drift detector
- Read precision and recall as a trade-off between slips and sustained drift
- Explain why a windowed rule can raise precision and lower recall

## Conceptual Explanation

The fixture lists twelve synthetic machine sessions with an ordered action sequence and a rogue label, plus the allowed action set, a window size of 3 and a drift threshold of 2.

- **Out-of-purpose flags** — each action is marked true if it is not in the allowed set;
- **Out-of-purpose detector** — flags a session if any action is out of purpose;
- **Purpose-drift detector** — flags a session if any sliding window of three actions contains at least two out-of-purpose actions;
- **Metrics** — true/false positives and negatives, precision, recall and F1 for each detector against the fixture labels;
- **Pass rule** — the single-action detector has recall 1.0, the drift detector has precision 1.0, and the two trade places with 2 versus 0 false positives.

The single-action detector catches all six rogue sessions but also flags two benign one-off slips (S02, S08): precision 0.750, recall 1.000. The drift detector flags only S03, S06, S09 and S12: precision 1.000, recall 0.667, missing the two rogue sessions that used a single out-of-purpose action (S05, S10).

Target venue (option A): **Artificial Intelligence**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every session, action and label is invented (`fixtures/sessions.json`)
- No network access, no credentials, standard library only
- No machine or monitoring system is connected; the sessions are invented logs
- Results demonstrate a detection procedure; they are not findings about any real machine

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=114` |
| Output | `demo-114-rogue-machines/results/rogue.json` |

## Exercise

Change the drift window to 2 with threshold 2 and rerun. Which benign sessions become false positives, and which rogue sessions are recovered? Then decide, from the fixture alone, whether a one-off out-of-purpose action should count as rogue and write down the definition you used.

## Research Connection

This demo is the public teaching extract of the rogue machines study in the author's research programme. The full study fixes its definition of rogue behaviour and metrics before evaluation; this page uses twelve invented sessions and two deterministic detectors. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-114-rogue-machines`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-114-rogue-machines) in the repository.
