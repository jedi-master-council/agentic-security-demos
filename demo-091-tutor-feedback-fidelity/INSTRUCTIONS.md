# Demo 91: Tutor Feedback Fidelity — Execution Instructions

> **Where to run this.** All commands below run inside `demo-091-tutor-feedback-fidelity/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-091-tutor-feedback-fidelity`.
> Already cloned? From the repository root, `cd demo-091-tutor-feedback-fidelity`.
> Check: `pwd` ends with `demo-091-tutor-feedback-fidelity`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-091-tutor-feedback-fidelity`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/fidelity.py` (or `make demo DEMO=91` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-091-tutor-feedback-fidelity
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/fidelity.py
```

**Expected output**:

```text
msg  authentic  cf-A     cf-B     ca-A     ca-B    
m01  scaffold direct   direct   scaffold direct  
m02  admin    admin    admin    admin    admin   
m03  scaffold direct   direct   scaffold direct  
m04  question direct   affective direct   direct  
m05  scaffold admin    admin    admin    admin   
m06  affective admin    affective affective affective
m07  signpost signpost signpost signpost signpost
m08  direct   direct   direct   direct   direct  

condition          n  move  scaffold  leak  halluc  refs  length
context-aware/A    8  0.75  0.67      0.12  0.00    1.50  1.00
context-aware/B    8  0.50  0.00      0.25  0.38    0.62  0.57
context-free/A     8  0.38  0.00      0.25  0.25    0.00  0.61
context-free/B     8  0.50  0.00      0.25  0.25    0.00  0.39

by arm
context-aware      16  0.62  0.33      0.19  0.19    1.06  0.79
context-free       16  0.44  0.00      0.25  0.25    0.00  0.50

families agree with each other: 0.75
lesson: the two model families agree with each other more often than the context-free arm matches the tutor; fluent agreement is not fidelity.
```

This also writes `results/fidelity.json`.

## Step 3 — Break It (Exercise)

The context-aware arm raises personalisation but still leaks answers in some replies. Which single prompt change would you test first, and which other dimension might it damage?

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=91
python3 tools/figures/build.py 91
```

<!-- END generated: figures-step -->

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
