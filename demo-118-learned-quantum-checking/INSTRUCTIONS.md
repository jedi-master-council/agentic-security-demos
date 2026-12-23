# Demo 118: Learned Quantum Checking — Execution Instructions

> **Where to run this.** All commands below run inside `demo-118-learned-quantum-checking/`.
> From the repository root, `cd demo-118-learned-quantum-checking`.
> Check: `pwd` ends with `demo-118-learned-quantum-checking`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-118-learned-quantum-checking`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/check.py` (or `make demo DEMO=118` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-118-learned-quantum-checking
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/check.py
```

**Expected output**:

```text
models: 3  observables: 8  epsilon: 0.05  delta: 0.05  dimension: 64  structured parameters: 64
id          name              max dev mean abs    rms  verdict
honest      Honest model       0.0300   0.0175 0.0200  accept
borderline  Borderline model   0.0500   0.0225 0.0274  accept
degraded    Degraded model     0.1500   0.0950 0.1006  reject

spot-check copies per observable (Hoeffding, delta=0.05): 1154
spot-check copies total (8 observables): 9232
assumption-free certifying cost (D^2/epsilon^2): 1638400
structured relearning cost (s/epsilon^2): 25600
certifying / relearning ratio: 64.0

epsilon  certifying  relearning  ratio
 0.1000      409600        6400   64.0
 0.0500     1638400       25600   64.0
 0.0250     6553600      102400   64.0
pass rule met: True
lesson: a claim can pass on the observables checked yet remain uncertified in general, and assumption-free certifying can cost far more than relearning under the structure the learner exploited (here 64x). Checking is not automatically cheaper than redoing.
```

This also writes `results/checking.json`.

## Step 3 — Break It (Exercise)

Raise epsilon from 0.05 to 0.16 and rerun: which verdicts change, and what happens to each cost? Then set the dimension `D` to 8, keeping `s = 64`, and explain why certifying is now cheaper than relearning — and which assumption you had to give up to get there.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
