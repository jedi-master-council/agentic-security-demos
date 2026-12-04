# Demo 91: Tutor Feedback Fidelity

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Compare generated tutor replies with authentic replies on six labelled dimensions
- Measure move agreement, scaffold retention, answer leakage, hallucination and personalisation
- See why agreement between two generators is not the same as fidelity to a tutor

<!-- BEGIN generated: how-it-works (tools/figures/docs.py) -->
## How it works

<p align="center"><img src="figures/fig1_procedure.svg" width="100%" alt="Figure 1: the procedure of Demo 91 as numbered stages"></p>

**Figure 1.** Fluent generated replies can agree with each other while both drift from the authentic tutor's moves. Numbered cards are stages (role in the tinted header, rule on a monospace chip, plain-language note beneath); a tinted band marks a trust domain or scope; a dotted terracotta arrow marks where an adversary acts. Teaching schematic: it simplifies the research procedure and leaves out its corpora, models and thresholds.

### Step by step

1. **Tutoring dialogues** (`student message + context`). Authentic replies. In this demo: `fixtures/fixtures.json`.
2. **Generated replies** (`2 arms × 2 families`). Same message. In this demo: `fixtures/fixtures.json`.
3. **Move coding** (`scaffold … admin`). Six-move taxonomy. In this demo: `student/fidelity.py`.
4. **Safety flags** (`leak · hallucination`). Against item context. In this demo: `student/fidelity.py`.
5. **Fidelity scorecard** (`agreement · leakage · refs`). Per arm and family. Run `make demo` to print it.

<p align="center"><img src="figures/fig2_worked_example.svg" width="100%" alt="Figure 2: worked example of Demo 91 on the synthetic fixture"></p>

**Figure 2.** The context-aware arm personalises more, but both arms still leak answers; family A is the only condition that keeps most scaffolds without hallucinating. Values come from `make demo` on the synthetic fixture: they are illustrative and are not research results.

### What the research version adds (withheld while under peer review)

- Authentic public tutoring corpora (Eedi, Teacher-Student Chatroom)
- Two model families under controlled prompts
- A human-validation round

The study's data, exact protocol, thresholds and results are not part of this teaching demo. They will be linked here once the paper is published open access.

<!-- END generated: how-it-works -->

## Conceptual Explanation

A generated reply can be fluent, helpful-sounding and still pedagogically different from what an authentic tutor wrote. This demo scores each generated reply against the authentic reply for the same student message on:

- **Pedagogical move** — scaffold, direct answer, question, signpost, affective support or administration;
- **Scaffold retention** — when the tutor scaffolded, did the generated reply scaffold too?
- **Answer leakage** — does the reply hand over the graded answer?
- **Hallucination** — does it assert a course fact that the context does not support?
- **Personalisation** — how many learner-specific referents does it use?
- **Register** — reply length relative to the authentic reply.

The design is paired: the same eight messages are answered under a context-free arm and a context-aware arm, by two model families. The families are also compared with each other. High family-to-family agreement means the generators are consistent, not that either is faithful.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixtures (`fixtures/fixtures.json`); every message, reply and label is invented
- No model calls, no student data, no network access, standard library only
- Results demonstrate a measurement mechanism; they are not evidence about real tutors or models

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/fidelity.json` |

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

## Exercise

The context-aware arm raises personalisation but still leaks answers in some replies. Which single prompt change would you test first, and which other dimension might it damage?
