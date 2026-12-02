# Demo 93: Pipeline Reliability — Hazards, Fault Trees and Levers

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-93-pipeline-reliability/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Estimate per-stage hazard rates from synthetic execution traces
- Read a failure-mode taxonomy and a task-level success probability
- Compare retries, verifier gates and tool redundancy as reliability levers
- See why a common-cause failure changes the value of redundancy

## Conceptual Explanation

An agent pipeline is a chain of stages: plan, retrieve, act, verify, submit. Each stage can fail in its own way, and a task succeeds only if every stage succeeds. From 30 synthetic traces this demo estimates:

- **Hazard** — failures at a stage divided by the tasks that reached it;
- **Survival** — the product of stage survival probabilities, which equals the observed task success rate;
- **Failure modes** — planning failure, environment fault, tool misuse, verification gap, budget exhaustion;
- **Design levers** — a retry policy, a verifier gate and tool redundancy, each modelled as a multiplicative reduction in one stage's hazard.

The five stage hazards are 0.067, 0.107, 0.160, 0.095 and 0.053. Their product leaves 18 of 30 tasks successful (0.600), which is also the observed rate. Retries add 0.043 to success and the verifier gate adds 0.038; all levers together reach 0.700. Redundancy looks better naively (+0.029) than after adjustment for a shared upstream service (+0.014). The lever estimates are model-based implications, not claims about an untested intervention.

Target venue (option A): **Reliability Engineering & System Safety**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every trace, failure, stage and estimate is invented
- No network access, no credentials (standard library only)
- No real agent pipelines or benchmark data
- Results demonstrate a reliability calculation; they are not evidence about real systems

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=93` |
| Output | `demo-93-pipeline-reliability/results/reliability.json` |

## Exercise

Change one trace so that a task fails at `retrieve` and another fails at `act` for the same environment reason. How much does the naive redundancy gain move, and why?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress. The full study uses public execution traces, bootstrap intervals per benchmark and model family, and a Bayesian network with common-cause dependencies. Its data, exact protocol, thresholds and results are withheld while the paper is under review and will be linked here once it is published open access. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-93-pipeline-reliability`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-93-pipeline-reliability) in the repository.
