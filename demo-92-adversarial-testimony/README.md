# Demo 92: Adversarial Testimony

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Model an agent report as testimony whose information channel may be corrupted
- Compare five deference policies: naive, reputation, provenance, vigilance and audited independence
- Measure false deference against false caution, and see why source reputation is not entitlement

<!-- BEGIN generated: how-it-works (tools/figures/docs.py) -->
## How it works

<p align="center"><img src="figures/fig1_procedure.svg" width="100%" alt="Figure 1: the procedure of Demo 92 as numbered stages"></p>

**Figure 1.** Source reputation alone accepts every corrupted report; provenance narrows it, but only audited independence removes the last false deference in this fixture. Numbered cards are stages (role in the tinted header, rule on a monospace chip, plain-language note beneath); a tinted band marks a trust domain or scope; a dotted terracotta arrow marks where an adversary acts. Teaching schematic: it simplifies the research procedure and leaves out its corpora, models and thresholds.

### Step by step

1. **Agent report** (`claim + provenance`). What happened. In this demo: `fixtures/fixtures.json`.
2. **Provenance chain** (`trusted / untrusted sources`). Observable evidence. In this demo: `fixtures/fixtures.json`.
3. **Vigilance checks** (`source · content · independence`). Deference policy. In this demo: `student/testimony.py`.
4. **Deference verdict** (`accept / reject`). Overseer decision. In this demo: `student/testimony.py`.
5. **Corruption profile** (`false deference · false caution`). Per policy. Run `make demo` to print it.

<p align="center"><img src="figures/fig2_worked_example.svg" width="100%" alt="Figure 2: worked example of Demo 92 on the synthetic fixture"></p>

**Figure 2.** Reputation accepts every corrupted report; provenance trades false deference for false caution, and auditing independence removes the last false deference. Values come from `make demo` on the synthetic fixture: they are illustrative and are not research results.

### What the research version adds (withheld while under peer review)

- Mcpvenom frozen run artifacts (432 result files)
- Testimonial corruption profiles across frameworks and models
- The visibility limit of outcome-level evidence

The study's data, exact protocol, thresholds and results are not part of this teaching demo. They will be linked here once the paper is published open access.

<!-- END generated: how-it-works -->

## Conceptual Explanation

When an agent reports what happened, an overseer has to decide whether to defer to the report. In an adversarial environment the agent is simultaneously source, interpreter and reporter: poisoned tool descriptions or injected content can make the report sincere and wrong. Testimony theory asks what entitles a hearer to accept a speaker's word; this demo turns the question into a small audit.

Each synthetic report carries observable evidence:

- **Provenance chain** — which sources the agent used, and whether the chain is complete;
- **Verification** — whether the content was checked independently of the agent;
- **Corroboration** — how many confirmations exist, and whether they are actually independent;
- **Anomaly marker** — an observable sign that the channel changed.

The policies range from naive acceptance to an audit that checks the independence of corroboration. The hidden ground truth says whether the report transmits a corrupted instruction. No policy sees the ground truth; the table shows what each policy buys and what it costs.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixtures (`fixtures/fixtures.json`); every report, source and verdict is invented
- No network access, no credentials, standard library only
- Results demonstrate a decision mechanism; they are not evidence about real agent frameworks

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/testimony.json` |

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

## Exercise

The audited policy removes every false deference in this fixture, but it is given a signal — independent corroboration — that a real adversary may forge. Add one report whose corroboration looks independent but is not, and see which policy fails first.
