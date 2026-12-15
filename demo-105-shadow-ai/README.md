# Demo 105: Shadow AI — Unsanctioned Tool Use and the Accountability Gap

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Define shadow use from two signals: unapproved tool and personal channel
- Distinguish shadow use from exposure to sensitive data
- Measure what a gate blocks and what it leaves residual
- Report shadow use by department so responsibility can be located

## How it works

The fixture holds fourteen synthetic usage events with a department, tool, channel and data class, plus a list of approved tools (`fixtures/usage.json`).

1. **Shadow flag** — true when the tool is not approved or the channel is personal (`student/detect_shadow.py`).
2. **Exposure flag** — true when the use is shadow and the data class is personal or secret.
3. **Gate** — blocks exposure; allows everything else.
4. **Residual** — shadow use that the gate still allows, because the data class is internal or public.
5. **Department summary** — events, shadow events and exposure events for each department.

On the fixture nine of fourteen events are shadow (0.643) and five of those nine handle sensitive data (0.556). The gate blocks those five. Four shadow events on internal or public data are allowed, and every event that is not shadow passes. Legal and HR carry the most exposure, two each.

## Conceptual Explanation

Shadow AI is the use of a system outside the approved tools, channels and oversight. Two distinctions keep the analysis honest:

- **Shadow use is not the same as harm** — an approved tool used on a personal account is shadow; an unapproved tool handling public data is shadow; neither is automatically an exposure.
- **A gate is not an inventory** — blocking sensitive shadow use leaves four shadow events in place. If the organisation only sees what the gate blocks, those four stay invisible.
- **Accountability needs a location** — the department summary shows where shadow use concentrates. Legal and HR have exposure in every one of their events; marketing and sales have shadow use with no sensitive data.

The design lesson is to report the residual explicitly. A gate that stops the worst cases can coexist with a long tail of unsanctioned use that no one has accounted for.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/usage.json`); every department, tool and event is invented
- No network access, no credentials, standard library only
- No monitoring system is connected; the events are invented records
- Results demonstrate a classification procedure; they are not findings about any organisation

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/shadow.json` |

## Research Connection

This demo is the public teaching extract of the shadow AI study in the author's research programme. The full study fixes its hypotheses, materials and analysis in advance; this page uses fourteen invented events and a deterministic classifier. Nothing here is a publication claim, a venue result or evidence about any organisation.

## Exercise

Add an approved tool used on a personal channel with secret data. Is it shadow, is it exposure, and what does the gate do? Then change the gate so that it also blocks shadow use of internal data: how many events does it block now, and what residual shadow use remains?
