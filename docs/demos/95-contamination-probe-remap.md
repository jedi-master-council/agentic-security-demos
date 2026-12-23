# Demo 95: Contamination Probe — A Keyed Remap

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-095-contamination-probe-remap/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Measure a memorisation advantage on member, non-member and remapped rows
- Build a keyed remap that changes every label an adapter could memorise
- Read a false-positive rate on remapped rows, not just an accuracy figure
- See why a remap tests labels rather than table structure

## Conceptual Explanation

A toy adapter memorises the 16 member rows of a 20-row table. Completion asks for the score given the student id, module and presentation.

- **Adapter** — a dictionary from `(module, presentation, id_student)` to score, built from member rows only;
- **Fallback** — the mean member score in the row's module, used when the key is absent;
- **Three arms** — members, non-members and every row after a keyed remap;
- **Remap** — module and presentation labels replaced, student ids offset by 9000; scores unchanged.

The adapter scores 16 of 16 on members, 0 of 4 on non-members and 0 of 20 after the remap. Every remapped prediction comes from the fallback, so the false-positive rate is 0.000. The advantage came from the labels, not from a reusable model of the table.

Target venue (option A): **Journal of Machine Learning Research**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every student id, module and score is invented (`fixtures/table.json`)
- No network access, no credentials, standard library only
- No model weights, no training run and no real data are used
- Results demonstrate a probe calculation; they are not evidence about a real model

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=95` |
| Output | `demo-095-contamination-probe-remap/results/probe.json` |

## Exercise

Change the remap so that modules keep their names but student ids and presentations change. Which arm still shows an advantage, and what does that tell you about which field carried the memorisation?

## Research Connection

This demo distils, in simplified form, the contamination probe pilot (P2) of SAFE-ED-AGENT in the author's research programme. The full pilot fits a LoRA adapter to five OULAD tables and scores four completion tests on 100 batches per arm; this page replaces the model with a dictionary and the tables with 20 invented rows. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-095-contamination-probe-remap`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-095-contamination-probe-remap) in the repository.
