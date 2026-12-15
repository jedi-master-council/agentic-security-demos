# Demo 108: Atlas of Misalignment — Coverage and Gaps in a Case Matrix

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-108-atlas-misalignment/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Map synthetic cases onto a setting-by-divergence matrix
- Distinguish documented evidence from claimed-only evidence in the same cell
- Report documented coverage and empty cells separately
- Explain why a sparse atlas is defined as much by its gaps as by its entries

## Conceptual Explanation

The fixture lists five deployment settings and five divergence types, with twelve synthetic cases each marked `documented` or `claimed`.

- **Matrix** — each cell takes the strongest evidence supplied for its setting and divergence;
- **Coverage** — the number of cells with documented evidence, claimed-only evidence and no case at all;
- **Breakdowns** — documented cells counted by setting and by divergence;
- **Gaps** — every cell with no case is listed explicitly;
- **Pass rule** — at least eight documented cells, at least one empty cell, and every setting covered by at least one documented case.

9 of 25 cells are documented (0.360), 3 are claimed-only, and 13 are empty (0.520). Deception has no documented case in any setting. Consumer has three documented cells while education and security have one each.

Target venue (option A): **Computers & Security**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every case, setting and label is invented (`fixtures/cases.json`)
- No network access, no credentials, standard library only
- No benchmark or deployment dataset is used; the matrix is illustrative
- Results demonstrate a coverage procedure; they are not claims about any real system

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=108` |
| Output | `demo-108-atlas-misalignment/results/atlas.json` |

## Exercise

Move C03's evidence from `claimed` to `documented`. What happens to documented coverage, to the by-divergence counts, and to the empty-cell list? Then add one case to a setting that currently has only one documented cell and check whether the pass rule still holds.

## Research Connection

This demo is the public teaching extract of the misalignment atlas study in the author's research programme. The full study fixes its inclusion criteria and matrix before evidence is assembled; this page uses twelve invented cases and a deterministic status rule. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-108-atlas-misalignment`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-108-atlas-misalignment) in the repository.
