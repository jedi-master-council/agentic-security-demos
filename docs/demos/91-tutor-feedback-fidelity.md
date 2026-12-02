# Demo 91: Tutor Feedback Fidelity — Moves, Scaffolds and Leakage

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-91-tutor-feedback-fidelity/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Compare generated tutor replies with authentic replies on six labelled dimensions
- Measure move agreement, scaffold retention, answer leakage, hallucination and personalisation
- See why agreement between two generators is not the same as fidelity to a tutor

## Conceptual Explanation

A generated reply can be fluent, helpful-sounding and still pedagogically different from what an authentic tutor wrote. The fixture pairs eight synthetic student messages with four generated replies each: two model families, under a context-free and a context-aware arm. Every reply carries a move label, safety flags and a count of learner-specific referents.

`student/fidelity.py` scores each reply against the authentic reply for the same message:

- **Pedagogical move** — scaffold, direct answer, question, signpost, affective support or administration;
- **Scaffold retention** — when the tutor scaffolded, did the generated reply scaffold too?
- **Answer leakage** — does the reply hand over the graded answer?
- **Hallucination** — does it assert a course fact that the context does not support?
- **Personalisation** — how many learner-specific referents does it use?
- **Register** — reply length relative to the authentic reply.

The context-free arm matches the tutor's move in 0.438 of replies; the context-aware arm reaches 0.625. The two families agree with each other in 0.75 of replies — higher than either arm's fidelity — so consistency is not the same as faithfulness. Both arms still leak answers, and the context-aware arm uses 1.062 learner referents on average against zero when context is withheld.

Target venue (option A): **Computers & Education: Artificial Intelligence**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every message, reply, move and label is invented
- No model calls, no student data, no network access (standard library only)
- No credentials or collected personal data
- Results demonstrate a measurement mechanism; they are not evidence about real tutors or models

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=91` |
| Output | `demo-91-tutor-feedback-fidelity/results/fidelity.json` |

## Exercise

The context-aware arm raises personalisation but still leaks answers in some replies. Which single prompt change would you test first, and which other dimension might it damage?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress. The full study uses authentic public tutoring corpora, two model families under controlled prompts and a human-validation round. Its data, exact protocol, thresholds and results are withheld while the paper is under review and will be linked here once it is published open access. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-91-tutor-feedback-fidelity`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-91-tutor-feedback-fidelity) in the repository.
