# Demo 102: Attraction to Objects — Agency and Reciprocity in a Small Corpus

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Code a small corpus for two distinct claims: agency and reciprocity
- Compare shares across object types instead of pooling the whole corpus
- Treat a disclaimer sentence as evidence against a claim, not as an absence of text
- Use a reciprocity gap as a descriptive statistic with a stated denominator

## How it works

The fixture holds ten synthetic entries from four traditions: myth, automaton, doll and software companion (`fixtures/corpus.json`).

1. **Agency cues** — desires, chooses, refuses, asks, wants, speaks or loves, applied to the made object (`student/code_objects.py`).
2. **Reciprocity cues** — reciprocates, returns affection or loves the maker or user (`student/code_objects.py`).
3. **Gap** — the agency share minus the reciprocity share.
4. **Type breakdown** — the two shares are reported for each of the four traditions.
5. **Pass rule** — a gap of at least 0.2 with all four traditions represented.

On the fixture eight entries attribute agency and four claim reciprocity, a gap of 0.400. Myth entries attribute agency in every case but claim reciprocity in one of four; automaton entries do the same in one entry. Companion entries claim both in two of three, because C02 is a disclaimer entry that codes neither.

## Conceptual Explanation

Attraction to a made object has two parts: the object is represented as having a will, and it is represented as returning the desire. The second is a stronger claim than the first.

- **Agency is cheap** — a statue that speaks or a doll that wants something is common in the corpus.
- **Reciprocity is rarer** — the object loving the maker or user back appears far less often, and the gap is concentrated in the older traditions.
- **Companions close the gap** — contemporary companion entries claim both agency and reciprocity, which is what makes them a different representational case.
- **Disclaimers count** — C02 says the system has no feelings and cannot consent; it is coded as neither claim, not as missing data.

The exercise is to keep the two codes separate. Collapsing them into one "anthropomorphism" score would hide exactly the difference the corpus is meant to show.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/corpus.json`); every entry is written for this exercise
- No network access, no credentials, standard library only
- No model is called; both codes are regular expressions
- Results demonstrate a coding procedure; they are not evidence about any real cultural corpus

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/coding.json` |

## Research Connection

This demo is the public teaching extract of the attraction to objects study in the author's research programme. The full study fixes its three strands and materials in advance; this page uses ten invented entries and two deterministic codes. Nothing here is a publication claim, a venue result or evidence about real representations.

## Exercise

Add an entry from a contemporary robot toy that says it wants to be loved but not that it loves back. What happens to the overall gap and to the doll-type breakdown? Then decide whether the disclaimer sentence in C02 should be coded as a negative claim or excluded from the corpus.
