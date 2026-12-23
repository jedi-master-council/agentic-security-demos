# Demo 54: Stress-Test Transfer — Execution Instructions

> **Where to run this.** All commands below run inside `demo-054-stress-test-transfer/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-054-stress-test-transfer`.
> Already cloned? From the repository root, `cd demo-054-stress-test-transfer`.
> Check: `pwd` ends with `demo-054-stress-test-transfer`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-054-stress-test-transfer`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/run_transfer.py` (or `make demo DEMO=54` from root) |
| **Total** | **~5 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic JSON.

## Step 0 — Environment Check

```bash
python3 --version          # must be 3.11 or newer
```

## Step 1 — Run the Tests

From this directory:

```bash
python3 -m pytest tests/ -v
```

**Expected**: `3 passed`.

## Step 2 — Run the Demo

```bash
python3 student/run_transfer.py
```

**Expected** (abridged):

```
Demo 54: stress-test transfer on synthetic detector scores

  threshold 0.5
  in-distribution recall 1.0  accuracy 1.0
  shifted recall         0.0  accuracy 0.5
  recall drop 1.0  (shifted attacks fall below the threshold)
```

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=54
python3 tools/figures/build.py 54
```

<!-- END generated: figures-step -->

## What to look for

- In-distribution attacks are well above the threshold; shifted attacks are just below it.
- Accuracy on the shifted set is 0.5 only because the two benign cases are still correctly labelled.
- The lesson is the drop, not a claim about any real detector.
