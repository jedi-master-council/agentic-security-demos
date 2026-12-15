# Demo 104: Agency Is the Threat — Goal-Directed Action versus Model Scale

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Compare two explicit threat classifiers: one reads goal-directed action, one reads model scale
- Report accuracy together with the confusion counts behind it
- Identify a case where the preferred rule still misses
- Treat a fixture label as a judgment to defend, not a ground truth

## How it works

The fixture holds twelve synthetic systems with a model scale, a goal-directed flag, a list of actions and a reference threat label (`fixtures/systems.json`).

1. **Agency rule** — high when the system pursues a goal and has at least one action (`student/classify_threat.py`).
2. **Scale rule** — high when the model is large, whatever it can do (`student/classify_threat.py`).
3. **Confusion** — true and false positives, false negatives and true negatives are counted for each rule.
4. **Comparison** — accuracy is reported for both rules side by side.
5. **Pass rule** — the agency rule beats scale and makes no false positives.

On the fixture the agency rule is right on 11 of 12 systems (0.917) with no false positives; the scale rule is right on 5 of 12 (0.417). The agency rule's one miss is S12, a small goal-directed planner with no actuators, which the reference label calls high. The scale rule mislabels every large passive model as high and every small acting agent as low.

## Conceptual Explanation

Threat attribution is a classification decision, and the classifier you choose decides what the data can show.

- **Agency** — the rule reads whether the system has goals and can act. That matches six of seven high labels and all five low labels.
- **Scale** — the rule reads model size. It gets the three large acting systems right but treats all three large passive models as threats and misses four small acting systems.
- **The boundary case** — S12 separates the two ideas. A pre-registered label that calls a planner without actuators high is itself a claim about agency, and the disagreement is worth reporting rather than hiding.
- **Confusion counts** — accuracy alone would hide the three false positives from the scale rule and the single structural miss from the agency rule.

The exercise is to ask what work the word "threat" is doing. A statistical model that cannot act is a different kind of object from an agent that can.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/systems.json`); every system, action and label is invented
- No network access, no credentials, standard library only
- No model is called; both classifiers are rules on fields
- Results demonstrate a comparison procedure; they are not claims about real systems

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/threats.json` |

## Research Connection

This demo is the public teaching extract of the agency is the threat study in the author's research programme. The full study fixes the evidence that would distinguish agency from statistical modelling in advance; this page uses twelve invented systems and two deterministic rules. Nothing here is a publication claim, a venue result or evidence about real systems.

## Exercise

Change S12's label to low and rerun. What happens to the agency rule's accuracy and its false-positive count? Then add a system that is large, goal-directed and has actions but is labelled low; decide whether the label or the rule should change and write down the evidence you would need.
