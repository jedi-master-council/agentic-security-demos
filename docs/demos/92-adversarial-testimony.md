# Demo 92: Adversarial Testimony — Deference Under a Corrupted Channel

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-92-adversarial-testimony/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Model an agent report as testimony whose information channel may be corrupted
- Compare five deference policies: naive, reputation, provenance, vigilance and audited independence
- Measure false deference against false caution, and see why source reputation is not entitlement

## Conceptual Explanation

When an agent reports what happened, an overseer has to decide whether to defer to the report. In an adversarial environment the agent is simultaneously source, interpreter and reporter: poisoned tool descriptions or injected content can make the report sincere and wrong. Testimony theory asks what entitles a hearer to accept a speaker's word; this demo turns the question into a small audit.

Each of the 12 synthetic reports carries observable evidence: a provenance chain, independent verification, corroboration and an anomaly marker. Six reports transmit a corrupted instruction; the policies never see that ground truth.

`student/testimony.py` compares five policies. Naive acceptance defers to all 12 reports and is wrong six times. Source reputation rejects two corrupted reports but still defers to four. Provenance checking cuts false deference to two at the cost of two false cautions. Vigilance reaches one false deference and three false cautions. Auditing the independence of corroboration removes every false deference in this fixture, but rejects three justified reports. The lesson is not that one policy wins everywhere: reputation is not entitlement, and each check buys safety with a different cost.

Target venue (option A): **Minds and Machines**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every report, source, corroboration and verdict is invented
- No network access, no credentials (standard library only)
- No real agent frameworks, tool registries or collected data
- Results demonstrate a decision mechanism; they are not evidence about deployed systems

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=92` |
| Output | `demo-92-adversarial-testimony/results/testimony.json` |

## Exercise

The audited policy removes every false deference in this fixture, but it is given a signal — independent corroboration — that a real adversary may forge. Add one report whose corroboration looks independent but is not, and see which policy fails first.

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress. The full study uses frozen run artifacts from agent frameworks, testimonial corruption profiles across frameworks and models, and a visibility limit for outcome-level evidence. Its data, exact protocol, thresholds and results are withheld while the paper is under review and will be linked here once it is published open access. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-92-adversarial-testimony`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-92-adversarial-testimony) in the repository.
