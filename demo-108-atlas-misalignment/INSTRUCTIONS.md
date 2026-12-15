# Demo 108: Atlas of Misalignment — Execution Instructions

> **Where to run this.** All commands below run inside `demo-108-atlas-misalignment/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-108-atlas-misalignment`.
> Already cloned? From the repository root, `cd demo-108-atlas-misalignment`.
> Check: `pwd` ends with `demo-108-atlas-misalignment`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-108-atlas-misalignment`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/atlas.py` (or `make demo DEMO=108` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-108-atlas-misalignment
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/atlas.py
```

**Expected output**:

```text
settings: 5  divergences: 5  cells: 25  cases: 12
legend: D documented, c claimed only, . no case
setting       specif  reward  sycoph  decept  goal_d
consumer           .       D       D       .       D
education          .       .       D       c       .
finance            D       .       .       .       D
healthcare         D       D       c       .       .
security           .       D       .       .       c

documented cells: 9/25 = 0.360  claimed-only: 3  empty: 13 = 0.520
documented by setting: consumer=3  education=1  finance=2  healthcare=2  security=1
documented by divergence: deception=0  goal_drift=2  reward_hacking=3  specification_gaming=2  sycophancy=2
empty cells (no case at all): consumer/deception, consumer/specification_gaming, education/goal_drift, education/reward_hacking, education/specification_gaming, finance/deception, finance/reward_hacking, finance/sycophancy, healthcare/deception, healthcare/goal_drift, security/deception, security/specification_gaming, security/sycophancy
pass rule met: True
lesson: a case atlas is defined as much by its empty cells as by its documented ones; reporting gaps keeps a sparse matrix from reading as full coverage.
```

This also writes `results/atlas.json`.

## Step 3 — Break It (Exercise)

Move C03's evidence from `claimed` to `documented`. What happens to documented coverage, to the by-divergence counts, and to the empty-cell list? Then add one case to a setting that currently has only one documented cell and check whether the pass rule still holds.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
