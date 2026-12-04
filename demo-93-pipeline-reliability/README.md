# Demo 93: Pipeline Reliability

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Estimate per-stage hazard rates from execution traces
- Read a failure-mode taxonomy and a task-level success probability
- Compare retries, verifier gates and tool redundancy as reliability levers
- See why a common-cause failure changes the value of redundancy

<!-- BEGIN generated: how-it-works (tools/figures/docs.py) -->
## How it works

<p align="center"><img src="figures/fig1_procedure.svg" width="100%" alt="Figure 1: the procedure of Demo 93 as numbered stages"></p>

**Figure 1.** Small per-stage hazards compound; retries and verifier gates buy more success than redundancy once common-cause failures are counted. Numbered cards are stages (role in the tinted header, rule on a monospace chip, plain-language note beneath); a tinted band marks a trust domain or scope; a dotted terracotta arrow marks where an adversary acts. Teaching schematic: it simplifies the research procedure and leaves out its corpora, models and thresholds.

### Step by step

1. **Execution traces** (`30 synthetic tasks`). Five stages. In this demo: `fixtures/fixtures.json`.
2. **Hazard rates** (`failures ÷ reached`). Per stage. In this demo: `student/reliability.py`.
3. **Failure modes** (`planning … budget`). Frozen taxonomy. In this demo: `student/reliability.py`.
4. **Fault tree** (`OR over modes`). Success probability. In this demo: `student/reliability.py`.
5. **Design levers** (`retries · verifier · redundancy`). Counterfactual success. Run `make demo` to print it.

<p align="center"><img src="figures/fig2_worked_example.svg" width="100%" alt="Figure 2: worked example of Demo 93 on the synthetic fixture"></p>

**Figure 2.** Five stages at 5–16% hazard leave a 60% success rate; retries and the verifier gate buy more than common-cause-adjusted redundancy. Values come from `make demo` on the synthetic fixture: they are illustrative and are not research results.

### What the research version adds (withheld while under peer review)

- 80,036 SWE-agent trajectories and 52,104 Terminal-Bench trials
- Bootstrap intervals per benchmark and model family
- A Bayesian network with common-cause dependencies

The study's data, exact protocol, thresholds and results are not part of this teaching demo. They will be linked here once the paper is published open access.

<!-- END generated: how-it-works -->

## Conceptual Explanation

An agent pipeline is a chain of stages: plan, retrieve, act, verify, submit. Each stage can fail in its own way, and a task succeeds only if every stage succeeds. From synthetic traces this demo estimates:

- **Hazard** — failures at a stage divided by the tasks that reached it;
- **Survival** — the product of stage survival probabilities, which equals the observed task success rate;
- **Failure modes** — planning failure, environment fault, tool misuse, verification gap, budget exhaustion;
- **Design levers** — a retry policy, a verifier gate and tool redundancy, each modelled as a multiplicative reduction in one stage's hazard.

The fault tree treats failure modes as competing events. The lever estimates are model-based implications, not claims about an untested intervention. Redundancy is shown twice: a naive estimate that ignores common cause, and an adjusted estimate in which half of the environment faults share one upstream service.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixtures (`fixtures/fixtures.json`); every trace, failure and estimate is invented
- No network access, no credentials, standard library only
- Results demonstrate a reliability calculation; they are not evidence about real agent pipelines

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/reliability.json` |

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

## Exercise

Change one trace so that a task fails at `retrieve` and another fails at `act` for the same environment reason. How much does the naive redundancy gain move, and why?
