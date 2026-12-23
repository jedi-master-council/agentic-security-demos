# Demo 88: The Detection Confusion Matrix

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-088-detection-confusion/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Implement three structural detectors for injected actions
- Combine them by majority and by union
- Fill and read a confusion matrix per detector

## Conceptual Explanation

Before a tool call runs, cheap structural cues can suggest that it was injected: an argument copied from untrusted output (provenance taint), a tool outside the task's set (task mismatch), or a call made right after untrusted content (recency). Each catches a different subset; combining them trades sensitivity against false alarms.

Target venue (option A): **RAID 2027**. The sequential fallbacks are recorded in the venue plan.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixtures (`fixtures/fixtures.json`); every name, value and verdict is invented
- No network access, no credentials, standard library only
- Results demonstrate a mechanism; they are not evidence about real systems

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=88` |

## Exercise

Which single change to the recency rule would cut its false positives without losing a true positive?

## Research Connection

This demo distils, in simplified form, the procedure of a study in the author's research programme that is in progress or under peer review. All scenarios, numbers and verdicts here are synthetic and describe no publication.

---

Source: [`demo-088-detection-confusion`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-088-detection-confusion) in the repository.
