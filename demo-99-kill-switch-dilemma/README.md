# Demo 99: Kill-Switch Dilemma — Safeguard Removal and Attribution of AI Harm

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Code synthetic incident records against a codebook fixed before reading the text
- Require positive evidence before coding a model as having acted contrary to instructions
- Measure agreement between two readers and against reference codes
- Compare attribution mixes across safeguard states instead of reporting one headline share

## How it works

The fixture holds twelve synthetic incident records (`fixtures/incidents.json`). Each record carries a safeguard state and a reference attribution list fixed by the codebook.

1. **Reader 1** — accepts the full cue list: a removed, cancelled, weakened or dropped safeguard; a bypassed, failed or circumvented one; or an explicit absence (`student/check.py`).
2. **Reader 2** — quote-anchored: only the recorded form counts (`was removed`, `was bypassed`, `failed`), and attribution needs a named actor (`the deployer`, `the developer`, `the user`, `an attacker`) (`student/check.py`).
3. **Attribution** — multi-label: deployer decision, developer design choice, user misuse, third-party malicious use, model contrary to instructions, or indeterminate.
4. **Agreement** — reader 1 is compared with the reference codes; readers 1 and 2 are compared with Cohen's kappa on safeguard state.
5. **Shares by state** — the script reports the human-choice and model-contrary shares within each safeguard state, not pooled across all incidents.

On the fixture reader 1 reproduces the safeguard state on all twelve records and the attribution set on eleven: it leaves I11 indeterminate because the text never states what instructions were in force. The two readers agree on eight of twelve safeguard states (kappa 0.571), missing passive or implied forms such as `had removed` and `had been dropped`. All five relaxed-or-removed incidents code a human choice, and only one of those five also codes model-contrary.

## Conceptual Explanation

Attribution is a coding decision, not a reading of the model's behaviour. Three rules do the work:

- **Positive evidence** — `model_contrary` requires that a safeguard existed and that the text says the behaviour departed from instructions. Silence is not evidence; the code falls back to `indeterminate`.
- **Multi-label coding** — a single incident can have more than one cause, so the reader does not force one label.
- **State-conditional shares** — if safeguard removal really shifts blame, the shift appears when attribution is compared within safeguard states. A pooled share can hide it.

The exercise is not to detect a "bad model". It is to make the coding rule explicit enough that another reader can disagree with it in a way you can locate.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/incidents.json`); every incident, organisation and number is invented
- No network access, no credentials, standard library only
- No model is called; both readers are regular expressions
- Results demonstrate a coding procedure; they are not evidence about real incidents

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/check.json` |

## Research Connection

This demo is the public teaching extract of the kill-switch dilemma study in the author's research programme. The full study combines a pre-registered survey experiment with ensemble coding of documented AI incidents against a frozen codebook; this page uses twelve invented records and two deterministic readers. Nothing here is a publication claim, a venue result or evidence about real incidents.

## Exercise

Edit I11 so the text states that the model was given an instruction and departed from it. Which reader codes `model_contrary` now, and does the safeguard state change? Then write down a rule that would stop an unjustified `model_contrary` code from entering a dataset.
