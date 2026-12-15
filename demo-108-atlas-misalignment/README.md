# Demo 108: Atlas of Misalignment — Coverage and Gaps in a Case Matrix

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Map synthetic cases onto a setting-by-divergence matrix
- Distinguish documented evidence from claimed-only evidence in the same cell
- Report documented coverage and empty cells separately
- Explain why a sparse atlas is defined as much by its gaps as by its entries

## How it works

The fixture lists five deployment settings and five divergence types, with twelve synthetic cases each marked `documented` or `claimed` (`fixtures/cases.json`).

1. **Matrix** — each cell takes the strongest evidence supplied for its setting and divergence (`student/atlas.py`).
2. **Coverage** — the number of cells with documented evidence, claimed-only evidence and no case at all.
3. **Breakdowns** — documented cells counted by setting and by divergence.
4. **Gaps** — every cell with no case is listed explicitly.
5. **Pass rule** — at least eight documented cells, at least one empty cell, and every setting covered by at least one documented case.

On the fixture 9 of 25 cells are documented (0.360), 3 are claimed-only, and 13 are empty (0.520). Deception has no documented case in any setting. Consumer has three documented cells while education and security have one each.

## Conceptual Explanation

A misalignment atlas is a coverage claim: which settings and which failures have been documented?

- **Documented versus claimed** — a claimed case is a hypothesis or anecdote, not evidence. The matrix keeps the two apart rather than merging them.
- **Empty cells are findings** — 13 of 25 cells have no case at all. Listing them prevents a sparse matrix from reading as broad coverage.
- **Two marginals** — documented coverage can be reported by setting or by divergence; both are shown because a reader may care about either.
- **Pass rule as a design choice** — the threshold of eight cells and one per setting is a teaching choice fixed in the script, not a substantive standard.

The exercise is to treat the unpopulated cells as the research agenda, not as numerical zeros.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/cases.json`); every case, setting and label is invented
- No network access, no credentials, standard library only
- No benchmark or deployment dataset is used; the matrix is illustrative
- Results demonstrate a coverage procedure; they are not claims about any real system

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/atlas.json` |

## Research Connection

This demo is the public teaching extract of the misalignment atlas study in the author's research programme. The full study fixes its inclusion criteria and matrix before evidence is assembled; this page uses twelve invented cases and a deterministic status rule. Nothing here is a publication claim or a venue result.

## Exercise

Move C03's evidence from `claimed` to `documented`. What happens to documented coverage, to the by-divergence counts, and to the empty-cell list? Then add one case to a setting that currently has only one documented cell and check whether the pass rule still holds.
