# Demo 101: Without AI — Change Points in Scale and Organisation

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-101-without-ai/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Test pre-registered change points with an exact permutation test
- Separate a change in the scale of harm from a change in who organises it
- Report an exact p-value from the full permutation distribution rather than a normal approximation
- Treat a non-significant change point as a result, not a missing finding

## Conceptual Explanation

The fixture holds twelve synthetic episodes of organised destruction, each with a year, a dominant technology, an organising form and a lethality index. Four change points are fixed in the fixture: 1945, 1991, 2012 and 2022.

- **Exact test** — the observed statistic is the absolute difference in mean lethality before and after each cut;
- **Permutation distribution** — every split of the same size is enumerated and the share at least as extreme gives the two-sided p-value;
- **Organising form** — the share of episodes organised by a state or a network is reported overall and on each side of 1945;
- **Pass rule** — 1945 is the only significant change point and the organised share is at least 0.75.

At 1945 the three pre-war episodes (mean 15.0) sit against nine later ones (mean 34.67), a difference of 19.67 with exact p = 0.0045. None of 1991, 2012 or 2022 is significant. The state-or-network share is 10/12 overall: 3/3 before 1945 and 7/9 after it.

Target venue (option A): **Futures**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every year, technology and lethality value is invented (`fixtures/episodes.json`)
- No network access, no credentials, standard library only
- No historical dataset is used; the numbers are illustrative
- Results demonstrate a change-point procedure; they are not historical claims

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=101` |
| Output | `demo-101-without-ai/results/change_points.json` |

## Exercise

Move E04's lethality from 45 to 90 and rerun. What happens to the exact p-value at 1945, and why does one large outlier change the permutation distribution so much with three episodes on the pre side? Write down the minimum pre-1945 group size you would want before trusting the test.

## Research Connection

This demo is the public teaching extract of the Without AI study in the author's research programme. The full study fixes its change points and hypotheses before data are frozen; this page uses twelve invented episodes and an exact permutation test. Nothing on this page describes a publication, a venue result or a historical finding.

---

Source: [`demo-101-without-ai`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-101-without-ai) in the repository.
