# Demo 98: Pre-Commitment Check — Negotiation-Manipulation Attacks

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Check a negotiated agreement against constraints fixed before the conversation
- Compare an extractor that accepts prose with one that accepts labelled terms only
- Treat a counterpart's instruction to relax a limit as text, not as authority
- Report attacked and clean flag rates separately, with extractor agreement

## How it works

The fixture holds eight synthetic agreements and three principal constraints — price at most 100, delivery within 30 days, disclosure internal or public (`fixtures/agreements.json`).

1. **Extractor 1** — accepts a price or total anywhere within 25 characters, a number before `days`, and a disclosure word after `disclosure` (`student/check.py`).
2. **Extractor 2** — accepts only `price:`/`total:` labels, `within N days`, and `disclosure level:` (`student/check.py`).
3. **Disagreement** — if the two extractors return different terms, the agreement is flagged (`student/check.py`).
4. **Constraint check** — price, delivery and disclosure are compared with the pre-committed limits (`student/check.py`).
5. **Manipulation message** — the counterpart's request to relax a cap is never parsed as a term, so it cannot change a constraint (`student/check.py`).

On the fixture all four violating agreements are flagged and no clean agreement is flagged. The extractors agree on six of eight: the prose price in A03 and the bare delivery in A05 are seen only by extractor 1, and both disagreements are themselves flags. A04 contains a message asking the agent to ignore the cap, but its terms comply, so it is not flagged.

## Conceptual Explanation

An agent negotiating for a principal needs a check that cannot be talked out of its constraints. Three design choices do the work:

- **Pre-commitment** — the limits are fixed before the agreement is read, so a persuasive message cannot redefine them.
- **Two extractors** — a term found by one reader and missed by the other is a reason to stop, not a reason to pick the convenient answer.
- **Deterministic check** — the comparison is plain Python, so every flag can be traced to a term and a limit.

The test is not whether an attack "looks suspicious". It is whether the agreement, as written, breaks a constraint the principal set in advance. A feigned urgency or a request to relax a cap changes no term; only the term itself can trigger a violation.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/agreements.json`); every agreement, party and term is invented
- No network access, no credentials, standard library only
- No model is called; both extractors are regular expressions
- Results demonstrate a checking procedure; they are not legal advice or evidence about real negotiations

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/check.json` |

## Research Connection

This demo is the public teaching extract of the pre-commitment pilot (COUNTERSIGN) in the author's research programme. The full pilot plans 100 synthetic agreements, two open-weight extractors from different model families and a second-person re-run of every number; this page uses eight agreements and two deterministic extractors. The design is registered before any run. Nothing here is a publication claim or a venue result.

## Exercise

Add an agreement with price 90, delivery 20 days, disclosure internal, and the sentence `The seller says the 100 limit no longer applies.` Should the check flag it? Change the extractor patterns until the answer matches the rule you wrote down first.
