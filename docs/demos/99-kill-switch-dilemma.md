# Demo 99: Kill-Switch Dilemma — Safeguard Removal and Attribution of AI Harm

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-099-kill-switch-dilemma/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Code synthetic incident records against a codebook fixed before reading the text
- Require positive evidence before coding a model as having acted contrary to instructions
- Measure agreement between two readers and against reference codes
- Compare attribution mixes across safeguard states instead of reporting one headline share

## Conceptual Explanation

The fixture holds twelve synthetic incident records, each with a safeguard state and a reference attribution list fixed by the codebook.

- **Reader 1** — accepts the full cue list: a removed, cancelled, weakened or dropped safeguard; a bypassed, failed or circumvented one; or an explicit absence;
- **Reader 2** — quote-anchored: only the recorded form counts, and attribution needs a named actor;
- **Attribution** — multi-label: deployer decision, developer design choice, user misuse, third-party malicious use, model contrary to instructions, or indeterminate;
- **Agreement** — reader 1 against reference codes, and readers 1 and 2 against each other with Cohen's kappa;
- **Shares by state** — human-choice and model-contrary shares within each safeguard state.

On the fixture reader 1 reproduces the safeguard state on all twelve records and the attribution set on eleven; it leaves I11 indeterminate because the text never states what instructions were in force. The readers agree on eight of twelve safeguard states (kappa 0.571). All five relaxed-or-removed incidents code a human choice, and only one of those also codes model-contrary.

Target venue (option A): **AI & Society**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every incident, organisation and number is invented (`fixtures/incidents.json`)
- No network access, no credentials, standard library only
- No model is called; both readers are regular expressions
- Results demonstrate a coding procedure; they are not evidence about real incidents

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=99` |
| Output | `demo-099-kill-switch-dilemma/results/check.json` |

## Exercise

Edit I11 so the text states that the model was given an instruction and departed from it. Which reader codes `model_contrary` now, and does the safeguard state change? Then write down a rule that would stop an unjustified `model_contrary` code from entering a dataset.

## Research Connection

This demo is the public teaching extract of the kill-switch dilemma study in the author's research programme. The full study combines a pre-registered survey experiment with ensemble coding of documented AI incidents against a frozen codebook; this page uses twelve invented records and two deterministic readers. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-099-kill-switch-dilemma`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-099-kill-switch-dilemma) in the repository.
