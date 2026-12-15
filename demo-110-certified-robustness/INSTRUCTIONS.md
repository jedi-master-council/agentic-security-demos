# Demo 110: Certified Robustness — Execution Instructions

> **Where to run this.** All commands below run inside `demo-110-certified-robustness/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-110-certified-robustness`.
> Already cloned? From the repository root, `cd demo-110-certified-robustness`.
> Check: `pwd` ends with `demo-110-certified-robustness`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-110-certified-robustness`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/certify.py` (or `make demo DEMO=110` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-110-certified-robustness
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/certify.py
```

**Expected output**:

```text
examples: 4  sigma: 0.5  alpha: 0.05
id      n    k   p_hat  cp_lower   normal certified  radius
E01   200  184  0.9200    0.8810   0.8884      True  0.5901
E02   100   78  0.7800    0.7010   0.7119      True  0.2636
E03    50   28  0.5600    0.4343   0.4445     False  -
E04   200  126  0.6300    0.5702   0.5738      True  0.0884

certified: 3/4  abstained: E03
mean lower-bound gap (CP minus normal): -0.0080
pass rule met: True
lesson: a certified radius comes from a one-sided lower bound on the smoothed agreement probability; when the bound falls to one half or below, the honest output is an abstention.
```

This also writes `results/certification.json`.

## Step 3 — Break It (Exercise)

Change E03 from 28 correct out of 50 to 30 correct out of 50. Does it certify, and what radius does it earn? Then lower alpha from 0.05 to 0.01 and check whether E04 still certifies; explain why the exact bound reacts to alpha the way it does.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
