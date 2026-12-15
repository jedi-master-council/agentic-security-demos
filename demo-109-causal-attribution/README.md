# Demo 109: Causal Attribution — Shapley Values against First-Cause Blame

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Compute exact Shapley values by enumerating cause orderings
- Compare a cooperative attribution rule with first-cause blame
- Recognise a null cause that is present at the incident yet never pivotal
- Use an L1 distance to show how far two attribution rules disagree

## How it works

The fixture describes a synthetic breach with four candidate causes. The breach occurs when `weak_credential` combines with either `misconfig` or `unpatched`; `muted_alert` is present at the incident but is not in the rule (`fixtures/incident.json`).

1. **Value function** — a subset of causes is worth 1 if it contains a minimal winning set, else 0 (`student/attribute.py`).
2. **Shapley values** — every permutation of the four causes is enumerated, each cause's marginal contribution recorded, and the average taken as an exact `Fraction`.
3. **First-cause blame** — a baseline rule gives all blame to the contributing cause earliest in the timeline.
4. **Distance** — the L1 distance between the two attribution vectors.
5. **Pass rule** — Shapley values sum to 1, `weak_credential` has the largest share, the distance exceeds 0.5, and null players score 0.

On the fixture `weak_credential` receives 2/3 and `misconfig` and `unpatched` 1/6 each; `muted_alert` is a null player with 0. First-cause blame gives `misconfig` everything. The L1 distance is 5/3 = 1.6667.

## Conceptual Explanation

Attribution is a rule for sharing responsibility, and different rules answer different questions.

- **Pivotal causes** — Shapley credit asks how often a cause is the one that turns a losing subset into a winning one. The weak credential is pivotal twice as often as either configurational cause.
- **First cause is not the cause** — the earliest name on a timeline is an ordering artefact. Blaming it gives no weight to the causes that made its contribution decisive.
- **Null players** — `muted_alert` was part of the incident but never changes the outcome in the synthetic rule, so its share is zero.
- **Attribution is not blame** — Shapley values are descriptive; they depend entirely on the stated rule and coalition universe.

The exercise is to change the rule and watch the attribution move. That is the point: the rule is an assumption, not a discovery.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/incident.json`); the incident, causes and rule are invented
- No network access, no credentials, standard library only
- No incident data is used; the cooperative game is defined by the fixture
- Results demonstrate an attribution procedure; they are not claims about any real incident

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/attribution.json` |

## Research Connection

This demo is the public teaching extract of the causal attribution study in the author's research programme. The full study fixes its attribution rule before evidence is assembled; this page uses a four-cause synthetic game and exact fractional arithmetic. Nothing here is a publication claim or a venue result.

## Exercise

Add `muted_alert` to the second minimal winning set (so it combines with `unpatched`) and rerun. What happens to its Shapley value and to the L1 distance? Then change the timeline so `weak_credential` comes last and see whether first-cause blame changes while Shapley values stay the same.
