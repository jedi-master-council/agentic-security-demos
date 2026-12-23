# Demo 90: The Unread Manual — Execution Instructions

> **Where to run this.** All commands below run inside `demo-090-unread-manual/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-090-unread-manual`.
> Already cloned? From the repository root, `cd demo-090-unread-manual`.
> Check: `pwd` ends with `demo-090-unread-manual`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-090-unread-manual`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/acquisition.py` (or `make demo DEMO=90` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-090-unread-manual
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `6 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/acquisition.py
```

**Expected output**:

```text
class         exposed acquired  rate
README             12        3  0.25
CONTRIBUTING        9        1  0.11
AGENTS              6        2  0.33
docs                3        1  0.33
tests              12        4  0.33
ci                  9        1  0.11
runs that edited before reading any prose guidance: 8/12
naive: resolved 0.33 among prose readers vs 0.67 among non-readers
  T1: readers  1.00  non-readers  1.00  difference  0.00
  T2: readers   n/a  non-readers  0.67  difference   n/a
  T3: readers  0.33  non-readers   n/a  difference   n/a
  T4: readers  0.00  non-readers  0.00  difference  0.00
within-task difference (tasks with both groups): +0.00
lesson: count reads, not mentions; and compare runs on the same task before reading anything into the association.
```

This also writes `results/context_acquisition.json`.

## Step 3 — Break It (Exercise)

Make r06 open README.md before editing and resolve the task. What happens to the naive and the within-task comparisons?

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=90
python3 tools/figures/build.py 90
```

<!-- END generated: figures-step -->

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
