# Demo 107: Disinformation Attacks — Execution Instructions

> **Where to run this.** All commands below run inside `demo-107-disinformation-attacks/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-107-disinformation-attacks`.
> Already cloned? From the repository root, `cd demo-107-disinformation-attacks`.
> Check: `pwd` ends with `demo-107-disinformation-attacks`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-107-disinformation-attacks`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/simulate.py` (or `make demo DEMO=107` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-107-disinformation-attacks
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/simulate.py
```

**Expected output**:

```text
posts: 18  claims: 5  min_accounts: 3
claim max_acct coord coord_reach corr_reach  shift
C01          3  True        1200        200  0.600
C02          2 False           0          0  0.000
C03          4  True        2000        450  0.615
C04          1 False           0          0  0.000
C05          3  True        1950          0  1.950

coordinated claims: 3/5
coordinated reach: 5150  correction reach: 650
shift index without corrections: 5.150
shift index with corrections: 3.165 (reduction 0.385)
pass rule met: True
lesson: coordination is a timing-and-account pattern, not a property of the text. Corrections cut the estimated shift for the claims they reach and leave the uncorrected claim at its full value.
```

This also writes `results/campaign.json`.

## Step 3 — Break It (Exercise)

Move P14 and P15 into bucket 13. Does C04 become coordinated, and how does the shift index change? Then add a correction post to C05 with reach 950 and compute how much of its shift the correction reduces; is that one correction enough to bring C05 below C01?

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
