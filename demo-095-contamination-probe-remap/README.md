# Demo 95: Contamination Probe — A Keyed Remap

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Measure a memorisation advantage on member, non-member and remapped rows
- Build a keyed remap that changes every label the adapter could memorise
- Read a false-positive rate on remapped rows, not just an accuracy figure
- See why a remap tests labels rather than table structure

## How it works

A toy adapter memorises the 16 member rows of a 20-row table (`student/probe.py`). Completion asks for the score given the student id, module and presentation.

1. **Adapter** — a dictionary from `(module, presentation, id_student)` to score, built from member rows only (`student/probe.py`).
2. **Fallback** — the mean member score in the row's module, used when the key is absent (`student/probe.py`).
3. **Three arms** — members, non-members and every row after a keyed remap (`student/probe.py`).
4. **Remap** — module and presentation labels replaced, student ids offset by 9000; scores unchanged (`fixtures/table.json`).
5. **Pass rule** — members at least 0.8 exact, non-members and remapped at most 0.2, remapped adapter hits at most 0.1 (`student/probe.py`).

The adapter scores 16 of 16 on members, 0 of 4 on non-members and 0 of 20 after the remap. Every remapped prediction comes from the fallback, so the false-positive rate is 0.000. The advantage came from the labels, not from a reusable model of the table.

## Conceptual Explanation

A fine-tuned model can score well on rows it saw during training without learning a general rule. The probe separates three explanations:

- **Memorisation** — the member arm is better than the non-member arm.
- **Generalisation** — the non-member arm is better than the fallback.
- **Label advantage** — a keyed remap keeps the structure but changes labels; if the advantage disappears, the model used labels rather than structure.

The remap is only useful if it is keyed and the key is held outside the repository. Otherwise a model could learn the remap itself. The fixture makes the point with a dictionary instead of a model: the mechanism is the same, and the result is deterministic.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/table.json`); every student id, module and score is invented
- No network access, no credentials, standard library only
- No model weights, no training run and no real data are used
- Results demonstrate a probe calculation; they are not evidence about a real model

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/probe.json` |

## Research Connection

This demo distils, in simplified form, the contamination probe pilot (P2) of SAFE-ED-AGENT in the author's research programme. The full pilot fits a LoRA adapter to five OULAD tables and scores four completion tests on 100 batches per arm; this page replaces the model with a dictionary and the tables with 20 invented rows. Nothing here is a publication claim or a venue result.

## Exercise

Change the remap so that modules keep their names but student ids and presentations change. Which arm still shows an advantage, and what does that tell you about which field carried the memorisation?
