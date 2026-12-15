# Demo 109: Causal Attribution — Shapley Values against First-Cause Blame

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-109-causal-attribution/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Compute exact Shapley values by enumerating cause orderings
- Compare a cooperative attribution rule with first-cause blame
- Recognise a null cause that is present at the incident yet never pivotal
- Use an L1 distance to show how far two attribution rules disagree

## Conceptual Explanation

The fixture describes a synthetic breach with four candidate causes. The breach occurs when `weak_credential` combines with either `misconfig` or `unpatched`; `muted_alert` is present at the incident but is not in the rule.

- **Value function** — a subset of causes is worth 1 if it contains a minimal winning set, else 0;
- **Shapley values** — every permutation of the four causes is enumerated, each cause's marginal contribution recorded, and the average taken as an exact `Fraction`;
- **First-cause blame** — a baseline rule gives all blame to the contributing cause earliest in the timeline;
- **Distance** — the L1 distance between the two attribution vectors;
- **Pass rule** — Shapley values sum to 1, `weak_credential` has the largest share, the distance exceeds 0.5, and null players score 0.

`weak_credential` receives 2/3 and `misconfig` and `unpatched` 1/6 each; `muted_alert` is a null player with 0. First-cause blame gives `misconfig` everything. The L1 distance is 5/3 = 1.6667.

Target venue (option A): **Journal of Cybersecurity**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- The incident, causes and rule are invented (`fixtures/incident.json`)
- No network access, no credentials, standard library only
- No incident data is used; the cooperative game is defined by the fixture
- Results demonstrate an attribution procedure; they are not claims about any real incident

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=109` |
| Output | `demo-109-causal-attribution/results/attribution.json` |

## Exercise

Add `muted_alert` to the second minimal winning set (so it combines with `unpatched`) and rerun. What happens to its Shapley value and to the L1 distance? Then change the timeline so `weak_credential` comes last and see whether first-cause blame changes while Shapley values stay the same.

## Research Connection

This demo is the public teaching extract of the causal attribution study in the author's research programme. The full study fixes its attribution rule before evidence is assembled; this page uses a four-cause synthetic game and exact fractional arithmetic. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-109-causal-attribution`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-109-causal-attribution) in the repository.
