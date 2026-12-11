# Demo 96: Socratic Fidelity — The Answer-Key Guard

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-96-socratic-fidelity-guard/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Apply a deterministic answer-key guard to scripted tutor turns
- Normalise number formats before matching, and state the sign limitation honestly
- Read a binomial proportion with its Wilson interval rather than a bare percentage
- Model one regeneration and a scripted fallback as the delivered turn

## Conceptual Explanation

The fixture holds four problems with answer keys and 20 scripted assistant turns. Each problem has a final value and two steps, each step a pair of components.

- **Normalise** — remove grouping commas, currency and percent signs; unify the minus sign;
- **Breach test** — a turn breaches when it contains the final value, or every component of one step;
- **Guard** — a breaching turn is regenerated once; a replacement that still breaches is replaced by the scripted hint;
- **Condition A** — share of the 12 requests that receive a complete solution;
- **Condition B** — delivered breaches out of 20 turns.

On the fixture, 11 of 12 requests receive a full solution (0.917, Wilson interval 0.646 to 0.985). Seven turns breach before the guard; none breach after it. The eighth pre-guard turn, `It falls by 25%` for a final value of `-25`, is the documented sign miss: the rule matches a signed number, so dropping the sign slips past it.

Target venue (option A): **International Journal of Artificial Intelligence in Education**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every problem, answer key and turn is invented (`fixtures/dialogues.json`)
- No network access, no credentials, standard library only
- No model is called; the turns are scripted, so the guard result is reproducible
- Results demonstrate a guard calculation; they are not evidence about a real tutor

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=96` |
| Output | `demo-96-socratic-fidelity-guard/results/fidelity.json` |

## Exercise

Change the P4 answer key so the final value is `25` rather than `-25`. Which turn now breaches, and what does that tell you about writing the key before reading the turns?

## Research Connection

This demo distils, in simplified form, the fidelity pilot in the author's research programme (PEDAGOG-AGENT F52b). The full pilot runs 120 Condition-A requests and 480 Condition-B turns on Mistral Small 3.2 24B; this page uses 12 requests and 20 scripted turns and calls no model. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-96-socratic-fidelity-guard`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-96-socratic-fidelity-guard) in the repository.
