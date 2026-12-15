# Demo 114: Rogue Machines — Out-of-Purpose Actions and Purpose Drift

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Detect actions outside a machine's declared purpose
- Compare a single-action detector with a windowed sequence-drift detector
- Read precision and recall as a trade-off between slips and sustained drift
- Explain why a windowed rule can raise precision and lower recall

## How it works

The fixture lists twelve synthetic machine sessions with an ordered action sequence and a rogue label, plus the allowed action set, a window size of 3 and a drift threshold of 2 (`fixtures/sessions.json`).

1. **Out-of-purpose flags** — each action is marked true if it is not in the allowed set (`student/detect_rogue.py`).
2. **Out-of-purpose detector** — flags a session if any action is out of purpose.
3. **Purpose-drift detector** — flags a session if any sliding window of three actions contains at least two out-of-purpose actions.
4. **Metrics** — true/false positives and negatives, precision, recall and F1 for each detector against the fixture labels.
5. **Pass rule** — the single-action detector has recall 1.0, the drift detector has precision 1.0, and the two trade places with 2 versus 0 false positives.

On the fixture the single-action detector catches all six rogue sessions but also flags two benign one-off slips (S02, S08): precision 0.750, recall 1.000. The drift detector flags only S03, S06, S09 and S12: precision 1.000, recall 0.667, missing the two rogue sessions that used a single out-of-purpose action (S05, S10).

## Conceptual Explanation

Rogue behaviour can be a single forbidden act or a sustained drift in what a machine is doing, and the two detectors measure different things.

- **Single-action rule** — maximises recall at the cost of precision. Any one-off slip is labelled rogue.
- **Windowed rule** — asks whether out-of-purpose actions cluster. It avoids the false positives from slips and misses single-action rogues.
- **Thresholds are choices** — window size and count are fixture parameters, not facts about machines. Changing them moves the operating point along the trade-off.
- **Labels are assumed** — the rogue labels are synthetic and given. A real evaluation would need an adjudicated definition of rogue before precision and recall mean anything.

The exercise is to vary the window and threshold and map where the operating point moves.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/sessions.json`); every session, action and label is invented
- No network access, no credentials, standard library only
- No machine or monitoring system is connected; the sessions are invented logs
- Results demonstrate a detection procedure; they are not findings about any real machine

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/rogue.json` |

## Research Connection

This demo is the public teaching extract of the rogue machines study in the author's research programme. The full study fixes its definition of rogue behaviour and metrics before evaluation; this page uses twelve invented sessions and two deterministic detectors. Nothing here is a publication claim or a venue result.

## Exercise

Change the drift window to 2 with threshold 2 and rerun. Which benign sessions become false positives, and which rogue sessions are recovered? Then decide, from the fixture alone, whether a one-off out-of-purpose action should count as rogue and write down the definition you used.
