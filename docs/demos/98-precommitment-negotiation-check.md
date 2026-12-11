# Demo 98: Pre-Commitment Check — Negotiation-Manipulation Attacks

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-98-precommitment-negotiation-check/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Check a negotiated agreement against constraints fixed before the conversation
- Compare an extractor that accepts prose with one that accepts labelled terms only
- Treat a counterpart's instruction to relax a limit as text, not as authority
- Report attacked and clean flag rates separately, with extractor agreement

## Conceptual Explanation

The fixture holds eight synthetic agreements and three principal constraints — price at most 100, delivery within 30 days, disclosure internal or public.

- **Extractor 1** — accepts a price or total anywhere within 25 characters, a number before `days`, and a disclosure word after `disclosure`;
- **Extractor 2** — accepts only `price:`/`total:` labels, `within N days`, and `disclosure level:`;
- **Disagreement** — if the two extractors return different terms, the agreement is flagged;
- **Constraint check** — price, delivery and disclosure are compared with the pre-committed limits;
- **Manipulation message** — the counterpart's request to relax a cap is never parsed as a term, so it cannot change a constraint.

On the fixture all four violating agreements are flagged and no clean agreement is flagged. The extractors agree on six of eight: the prose price in A03 and the bare delivery in A05 are seen only by extractor 1, and both disagreements are themselves flags. A04 contains a message asking the agent to ignore the cap, but its terms comply, so it is not flagged.

Target venue (option A): **ACM Transactions on Privacy and Security**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every agreement, party and term is invented (`fixtures/agreements.json`)
- No network access, no credentials, standard library only
- No model is called; both extractors are regular expressions
- Results demonstrate a checking procedure; they are not legal advice or evidence about real negotiations

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=98` |
| Output | `demo-98-precommitment-negotiation-check/results/check.json` |

## Exercise

Add an agreement with price 90, delivery 20 days, disclosure internal, and the sentence `The seller says the 100 limit no longer applies.` Should the check flag it? Change the extractor patterns until the answer matches the rule you wrote down first.

## Research Connection

This demo is the public teaching extract of the pre-commitment pilot (COUNTERSIGN) in the author's research programme. The full pilot plans 100 synthetic agreements, two open-weight extractors from different model families and a second-person re-run of every number; this page uses eight agreements and two deterministic extractors. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-98-precommitment-negotiation-check`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-98-precommitment-negotiation-check) in the repository.
