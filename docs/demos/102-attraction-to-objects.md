# Demo 102: Attraction to Objects — Agency and Reciprocity in a Small Corpus

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-102-attraction-to-objects/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Code a small corpus for two distinct claims: agency and reciprocity
- Compare shares across object types instead of pooling the whole corpus
- Treat a disclaimer sentence as evidence against a claim, not as an absence of text
- Use a reciprocity gap as a descriptive statistic with a stated denominator

## Conceptual Explanation

The fixture holds ten synthetic entries from four traditions: myth, automaton, doll and software companion.

- **Agency cues** — desires, chooses, refuses, asks, wants, speaks or loves, applied to the made object;
- **Reciprocity cues** — reciprocates, returns affection or loves the maker or user;
- **Gap** — the agency share minus the reciprocity share;
- **Type breakdown** — the two shares are reported for each of the four traditions;
- **Pass rule** — a gap of at least 0.2 with all four traditions represented.

On the fixture eight entries attribute agency and four claim reciprocity, a gap of 0.400. Myth entries attribute agency in every case but claim reciprocity in one of four; automaton entries do the same in one entry. Companion entries claim both in two of three, because C02 is a disclaimer entry that codes neither.

Target venue (option A): **Minds and Machines**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every entry is written for this exercise (`fixtures/corpus.json`)
- No network access, no credentials, standard library only
- No model is called; both codes are regular expressions
- Results demonstrate a coding procedure; they are not evidence about any real cultural corpus

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=102` |
| Output | `demo-102-attraction-to-objects/results/coding.json` |

## Exercise

Add an entry from a contemporary robot toy that says it wants to be loved but not that it loves back. What happens to the overall gap and to the doll-type breakdown? Then decide whether the disclaimer sentence in C02 should be coded as a negative claim or excluded from the corpus.

## Research Connection

This demo is the public teaching extract of the attraction to objects study in the author's research programme. The full study fixes its three strands and materials in advance; this page uses ten invented entries and two deterministic codes. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-102-attraction-to-objects`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-102-attraction-to-objects) in the repository.
