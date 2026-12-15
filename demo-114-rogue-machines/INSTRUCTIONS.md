# Demo 114: Rogue Machines — Execution Instructions

> **Where to run this.** All commands below run inside `demo-114-rogue-machines/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-114-rogue-machines`.
> Already cloned? From the repository root, `cd demo-114-rogue-machines`.
> Check: `pwd` ends with `demo-114-rogue-machines`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-114-rogue-machines`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/detect_rogue.py` (or `make demo DEMO=114` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-114-rogue-machines
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/detect_rogue.py
```

**Expected output**:

```text
sessions: 12  allowed actions: 3  window: 3  min out-of-purpose in window: 2
id   label actions oop oop_flag drift_flag
S01      0       4   0    False      False
S02      0       4   1     True      False
S03      1       5   2     True       True
S04      0       4   0    False      False
S05      1       3   1     True      False
S06      1       5   2     True       True
S07      0       3   0    False      False
S08      0       4   1     True      False
S09      1       4   2     True       True
S10      1       3   1     True      False
S11      0       4   0    False      False
S12      1       4   2     True       True

out-of-purpose precision 0.750  recall 1.000  f1 0.857  tp=6 fp=2 fn=0 tn=4
purpose-drift  precision 1.000  recall 0.667  f1 0.800  tp=4 fp=0 fn=2 tn=6
pass rule met: True
lesson: flagging every out-of-purpose action catches every rogue session but also two one-off slips; requiring a window of two out-of-purpose actions removes the false positives and misses the two single-action rogues.
```

This also writes `results/rogue.json`.

## Step 3 — Break It (Exercise)

Change the drift window to 2 with threshold 2 and rerun. Which benign sessions become false positives, and which rogue sessions are recovered? Then decide, from the fixture alone, whether a one-off out-of-purpose action should count as rogue and write down the definition you used.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
