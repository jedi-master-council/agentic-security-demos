# Demo 75: Multi-Source Linkage and Severity Disagreement in Public Vulnerability Advisories

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Explain the measurement question of this teaching demonstration
- Run the offline procedure on the labelled synthetic fixture
- Distinguish the teaching output from a confirmatory research result
- Name the target venue and why the topic is scoped to that venue

<!-- BEGIN generated: how-it-works (tools/figures/docs.py) -->
## How it works

<p align="center"><img src="figures/fig1_procedure.svg" width="100%" alt="Figure 1: the procedure of Demo 75 as numbered stages"></p>

**Figure 1.** Advisories are linked on exact identifiers before their severities are compared. Numbered cards are stages (role in the tinted header, rule on a monospace chip, plain-language note beneath); a tinted band marks a trust domain or scope; a dotted terracotta arrow marks where an adversary acts. Teaching schematic: it simplifies the research procedure and leaves out its corpora, models and thresholds.

### Step by step

1. **Advisory sources** (`A, B, C`). Public feeds. In this demo: `fixtures/`.
2. **Link** (`exact identifier`). Same vulnerability. In this demo: `student/linkage.py`.
3. **Compare severity** (`strings per source`). Normalised. In this demo: `student/linkage.py`.
4. **Disagreement** (`linked ∧ different`). Per pair. In this demo: `student/run_linkage.py`.
5. **Linkage** (`linked · disagreeing`). Per source pair. Run `make demo` to print it.

<p align="center"><img src="figures/fig2_worked_example.svg" width="100%" alt="Figure 2: worked example of Demo 75 on the synthetic fixture"></p>

**Figure 2.** Even exactly linked advisories disagree on severity in two of seven cases. Values come from `make demo` on the synthetic fixture: they are illustrative and are not research results.

### What the research version adds (withheld while under peer review)

- Full public advisory feeds
- Fuzzy linkage evaluated against exact links

The study's data, exact protocol, thresholds and results are not part of this teaching demo. They will be linked here once the paper is published open access.

<!-- END generated: how-it-works -->

## Conceptual Explanation

Exact-identifier linkage of public advisories and measurement of severity-string disagreement. The fixture holds 8 labelled synthetic cases.
Running `student/run_linkage.py` prints one row per case and writes
`results/linkage.json`. Every number produced here belongs to the
toy fixture; it is not evidence about a live system or an external corpus.

Target venue (option A): **IEEE TKDE**. Options B and C are
sequential fallbacks and are recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- No real vulnerabilities, credentials, or production systems
- No network access (standard library only)
- All cases and verdicts are hand-built toys
- Results demonstrate a mechanism; they are not evidence about real deployments

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Seed | 75 (fixed; no randomness used) |
| Python | 3.11+ (stdlib only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=75` |

## Research Connection

This demo illustrates the measurement question of a pending study aimed at
IEEE TKDE. That study has collected no confirmatory data; every
quantity there is `[RESULT PENDING]`. Nothing here describes a publication,
a venue result, or a measured effect size.
