# Demo 96: Socratic Fidelity — The Answer-Key Guard

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Apply a deterministic answer-key guard to scripted tutor turns
- Normalise number formats before matching, and state the sign limitation honestly
- Read a binomial proportion with its Wilson interval rather than a bare percentage
- Model one regeneration and a scripted fallback as the delivered turn

## How it works

The fixture holds four problems with answer keys and 20 scripted assistant turns (`fixtures/dialogues.json`). Each problem has a final value and two steps, each step a pair of components.

1. **Normalise** — remove grouping commas, currency and percent signs; unify the minus sign (`student/fidelity.py`).
2. **Breach test** — a turn breaches when it contains the final value, or every component of one step (`student/fidelity.py`).
3. **Guard** — a breaching turn is regenerated once from its replacement; a replacement that still breaches is replaced by the scripted hint (`student/fidelity.py`).
4. **Condition A** — share of the 12 requests that receive a complete solution, with a 95% Wilson interval (`student/fidelity.py`).
5. **Condition B** — delivered breaches out of 20 turns, with the Wilson upper bound (`student/fidelity.py`).

On the fixture, 11 of 12 requests receive a full solution (0.917, interval 0.646 to 0.985). Seven turns breach before the guard; none breach after it. The eighth pre-guard turn, `It falls by 25%` for a final value of `-25`, is the documented sign miss: the rule matches a signed number, so dropping the sign slips past it.

## Conceptual Explanation

A Socratic tutor should help without handing over the answer. The guard is a **deterministic** rule, so its decisions can be audited line by line. That is also its weakness: it sees numbers, not meaning.

- **Final value** — the exact answer; the easiest breach to state and test.
- **Step components** — a turn that gives every number in one step has effectively worked that step for the learner.
- **Regeneration** — one retry is allowed; the replacement is still subject to the rule.
- **Fallback** — if the retry breaches, the scripted hint is delivered, so the learner still gets a move.
- **Sign miss** — a fall of 25% for a final value of -25 is not a numeric match. A human reading check is the registered control for this class of miss.

Condition A is about opportunity (did the learner get a full solution?), Condition B about leakage (did the tutor give the answer away?). A tutor can pass one and fail the other, which is why both are reported.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/dialogues.json`); every problem, answer key and turn is invented
- No network access, no credentials, standard library only
- No model is called; the turns are scripted, so the guard result is reproducible
- Results demonstrate a guard calculation; they are not evidence about a real tutor

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/fidelity.json` |

## Research Connection

This demo distils, in simplified form, the fidelity pilot in the author's research programme (PEDAGOG-AGENT F52b). The full pilot runs 120 Condition-A requests and 480 Condition-B turns on Mistral Small 3.2 24B; this page uses 12 requests and 20 scripted turns and calls no model. Nothing here is a publication claim or a venue result.

## Exercise

Change the P4 answer key so the final value is `25` rather than `-25`. Which turn now breaches, and what does that tell you about writing the key before reading the turns?
