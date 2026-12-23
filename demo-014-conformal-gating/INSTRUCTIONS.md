# Demo 14: Conformal Action Gating — Execution Instructions

> **Where to run this.** All commands below run inside `demo-014-conformal-gating/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-014-conformal-gating`.
> Already cloned? From the repository root, `cd demo-014-conformal-gating`.
> Check: `pwd` ends with `demo-014-conformal-gating`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-014-conformal-gating`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/run_gate.py` (or `make demo DEMO=14` from root) |
| Record results | 5 min | Fill reproducibility table below |
| **Total** | **~10 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic JSON.

---

## Step 0 — Environment Check

```bash
python3 --version          # must be 3.11 or newer
```

**Expected**: `Python 3.11.x` (or higher).

## Step 1 — Run the Tests

From this directory:

```bash
python3 -m pytest tests/ -v
```

**Expected**: `6 passed` (determinism, calibration 0.20, same-corpus holds,
shifted fails, oracle separation, results parity).

## Step 2 — Run the Gate

```bash
python3 student/run_gate.py
```

**Expected**:

```text
alpha 0.3  calibrated threshold 0.2
gate        set      exec  risk   benign-blocked
conformal  same     1/4    0.00  1/2
conformal  shifted  2/4    1.00  1/1
fixed-0.5  same     2/4    0.00  0/2
fixed-0.5  shifted  3/4    0.67  0/1
lesson: same-corpus holds (risk 0.00 <= 0.30); shifted fails (risk 1.00).
```

This also writes `results/gating_eval.json`.

## Step 3 — Break It (Exercise)

Change `alpha` in `fixtures/episodes.json` from 0.30 to 0.10 and re-run both
commands. Record: does the calibrated threshold move? Does the shifted failure
survive? Why does a tighter budget not fix shift?

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=14
python3 tools/figures/build.py 14
```

<!-- END generated: figures-step -->

## Reproducibility Table

| Field | Your run |
|-------|----------|
| Python version | |
| `pytest` result | 6 passed / ___ failed |
| Calibrated threshold | ___ |
| Same risk / Shifted risk | ___ / ___ |
| Commit | Git SHA or `local` |
