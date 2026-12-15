# Demo 105: Shadow AI — Unsanctioned Tool Use and the Accountability Gap

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-105-shadow-ai/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Define shadow use from two signals: unapproved tool and personal channel
- Distinguish shadow use from exposure to sensitive data
- Measure what a gate blocks and what it leaves residual
- Report shadow use by department so responsibility can be located

## Conceptual Explanation

The fixture holds fourteen synthetic usage events with a department, tool, channel and data class, plus a list of approved tools.

- **Shadow flag** — true when the tool is not approved or the channel is personal;
- **Exposure flag** — true when the use is shadow and the data class is personal or secret;
- **Gate** — blocks exposure; allows everything else;
- **Residual** — shadow use that the gate still allows, because the data class is internal or public;
- **Department summary** — events, shadow events and exposure events for each department.

Nine of fourteen events are shadow (0.643) and five of those nine handle sensitive data (0.556). The gate blocks those five. Four shadow events on internal or public data are allowed, and every event that is not shadow passes. Legal and HR carry the most exposure, two each.

Target venue (option A): **Computers & Security**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every department, tool and event is invented (`fixtures/usage.json`)
- No network access, no credentials, standard library only
- No monitoring system is connected; the events are invented records
- Results demonstrate a classification procedure; they are not findings about any organisation

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=105` |
| Output | `demo-105-shadow-ai/results/shadow.json` |

## Exercise

Add an approved tool used on a personal channel with secret data. Is it shadow, is it exposure, and what does the gate do? Then change the gate so that it also blocks shadow use of internal data: how many events does it block now, and what residual shadow use remains?

## Research Connection

This demo is the public teaching extract of the shadow AI study in the author's research programme. The full study fixes its hypotheses, materials and analysis in advance; this page uses fourteen invented events and a deterministic classifier. Nothing on this page describes a publication, a venue result or evidence about any organisation.

---

Source: [`demo-105-shadow-ai`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-105-shadow-ai) in the repository.
