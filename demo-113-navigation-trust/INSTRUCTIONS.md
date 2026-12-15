# Demo 113: Navigation Trust — Execution Instructions

> **Where to run this.** All commands below run inside `demo-113-navigation-trust/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-113-navigation-trust`.
> Already cloned? From the repository root, `cd demo-113-navigation-trust`.
> Check: `pwd` ends with `demo-113-navigation-trust`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-113-navigation-trust`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/trust.py` (or `make demo DEMO=113` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-113-navigation-trust
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/trust.py
```

**Expected output**:

```text
grid: 5x5  start: (0, 0)  goal: (4, 4)  proposals: 24
trust: initial 0.5  reward +0.05  penalty -0.3  threshold 0.5

strategy       reached_at   end_pos steps follows follow_rate wrong_follows
always_follow           -    (0, 0)    24      24       1.000            12
trust_gated            10    (4, 4)    10       2       0.200             1

trust-gated trace:
step guide useful follow  trust  pos
   1     D   True   True   0.55  (1, 0)
   2     U  False   True   0.25  (0, 0)
   3     R   True  False   0.30  (1, 0)
   4     L  False  False   0.00  (2, 0)
   5     D   True  False   0.05  (3, 0)
   6     U  False  False   0.00  (4, 0)
   7     R   True  False   0.05  (4, 1)
   8     L  False  False   0.00  (4, 2)
   9     D  False  False   0.00  (4, 3)
  10     U  False  False   0.00  (4, 4)

pass rule met: True
lesson: asymmetric trust is a filter on guidance. One useless proposal costs six useful ones, so the robot stops following the alternating guide and reaches the goal in 10 steps instead of oscillating at the start.
```

This also writes `results/trust.json`.

## Step 3 — Break It (Exercise)

Set reward and penalty both to 0.30 and rerun. When does the robot next follow the guide, how many wrong follows does it make, and what happens to its route to the goal? Then raise the threshold to 0.6 and explain the difference between starting trust below or above the threshold.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
