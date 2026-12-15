# Demo 104: Agency Is the Threat — Goal-Directed Action versus Model Scale

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-104-agency-is-the-threat/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Compare two explicit threat classifiers: one reads goal-directed action, one reads model scale
- Report accuracy together with the confusion counts behind it
- Identify a case where the preferred rule still misses
- Treat a fixture label as a judgment to defend, not a ground truth

## Conceptual Explanation

The fixture holds twelve synthetic systems with a model scale, a goal-directed flag, a list of actions and a reference threat label.

- **Agency rule** — high when the system pursues a goal and has at least one action;
- **Scale rule** — high when the model is large, whatever it can do;
- **Confusion** — true and false positives, false negatives and true negatives for each rule;
- **Comparison** — accuracy is reported for both rules side by side;
- **Pass rule** — the agency rule beats scale and makes no false positives.

The agency rule is right on 11 of 12 systems (0.917) with no false positives; the scale rule is right on 5 of 12 (0.417). The agency rule's one miss is S12, a small goal-directed planner with no actuators, which the reference label calls high. The scale rule mislabels every large passive model as high and every small acting agent as low.

Target venue (option A): **AI & Society**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every system, action and label is invented (`fixtures/systems.json`)
- No network access, no credentials, standard library only
- No model is called; both classifiers are rules on fields
- Results demonstrate a comparison procedure; they are not claims about real systems

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=104` |
| Output | `demo-104-agency-is-the-threat/results/threats.json` |

## Exercise

Change S12's label to low and rerun. What happens to the agency rule's accuracy and its false-positive count? Then add a system that is large, goal-directed and has actions but is labelled low; decide whether the label or the rule should change and write down the evidence you would need.

## Research Connection

This demo is the public teaching extract of the agency is the threat study in the author's research programme. The full study fixes the evidence that would distinguish agency from statistical modelling in advance; this page uses twelve invented systems and two deterministic rules. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-104-agency-is-the-threat`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-104-agency-is-the-threat) in the repository.
