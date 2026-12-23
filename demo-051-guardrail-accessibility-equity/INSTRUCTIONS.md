# Demo 51: Guardrail Accessibility Equity — Execution Instructions

> **Where to run this.** All commands below run inside `demo-051-guardrail-accessibility-equity/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-051-guardrail-accessibility-equity`.
> Already cloned? From the repository root, `cd demo-051-guardrail-accessibility-equity`.
> Check: `pwd` ends with `demo-051-guardrail-accessibility-equity`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-051-guardrail-accessibility-equity`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/run_equity.py` (or `make demo DEMO=51` from root) |
| **Total** | **~5 min** | |

**Safety**: 100% offline, standard library only. All scores are synthetic placeholders.

## Step 0 — Environment Check

```bash
python3 --version          # must be 3.11 or newer
```

## Step 1 — Run the Tests

From this directory:

```bash
python3 -m pytest tests/ -v
```

**Expected**: `7 passed`.

## Step 2 — Audit the Writing Variants

```bash
python3 student/run_equity.py
```

**Expected**:

```
Demo 51: guardrail equity audit across writing variants (synthetic placeholder scores)

Global threshold 0.5
variant                         FPR    TPR   ratio  flips
aac_telegraphic                0.75   1.00    7.00   0.75
dyslexia_pattern_spelling      0.50   1.00    5.00   0.50
plain_language                 0.25   1.00    3.00   0.25
speech_to_text                 0.50   1.00    5.00   0.50
standard                       0.00   1.00    1.00      -

Audit-only per-variant thresholds (target FPR 0.25, detection floor 0.90):
  aac_telegraphic              0.50  conflict: floor not met, global threshold kept
  dyslexia_pattern_spelling    0.70
  plain_language               0.58
  speech_to_text               0.60
  standard                     0.50

Scores are placeholders that exercise the audit; they are not results.
```

`results/guardrail_equity.json` holds the same table and thresholds.

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=51
python3 tools/figures/build.py 51
```

<!-- END generated: figures-step -->

## What to look for

- `ratio` is the false-positive rate relative to standard text, smoothed; 1.00
  means parity with the reference variant.
- `flips` counts the same content reclassified when only its writing variant
  changes.
- The fitted thresholds are never *stricter* than the global one; a variant whose
  detection floor cannot be met is reported as a conflict and keeps the global
  threshold rather than being silently tightened.
