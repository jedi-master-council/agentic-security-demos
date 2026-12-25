# Demo 78: Sequential Covering Decision Lists for Lexical URL Features

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-078-sequential-covering/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Explain the measurement question of this teaching demonstration
- Run the offline procedure on the labelled synthetic fixture
- Distinguish the teaching output from a confirmatory research result

## Conceptual Explanation

Greedy sequential covering that learns an ordered list of single-feature rules. The fixture holds 8 labelled synthetic cases.
Running `student/run_covering.py` prints one row per case and writes
`results/covering.json`. Every number produced here belongs to the
toy fixture; it is not evidence about a live system or an external corpus.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- No real vulnerabilities, credentials, or production systems
- No network access (standard library only)
- All cases and verdicts are hand-built toys
- Results demonstrate a mechanism; they are not evidence about real deployments

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Seed | 78 (fixed; no randomness used) |
| Python | 3.11+ (stdlib only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=78` |

## Research Connection

This demo illustrates the measurement question of a separate study.
That study has collected no confirmatory data; every
quantity there is `[RESULT PENDING]`. Nothing here describes a publication,
a venue result, or a measured effect size.

---

Source: [`demo-078-sequential-covering`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-078-sequential-covering) in the repository.
