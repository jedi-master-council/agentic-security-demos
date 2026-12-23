# Demo 95: Contamination Probe — Execution Instructions

> **Where to run this.** All commands below run inside `demo-095-contamination-probe-remap/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-095-contamination-probe-remap`.
> Already cloned? From the repository root, `cd demo-095-contamination-probe-remap`.
> Check: `pwd` ends with `demo-095-contamination-probe-remap`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-095-contamination-probe-remap`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/probe.py` (or `make demo DEMO=95` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-095-contamination-probe-remap
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/probe.py
```

**Expected output**:

```text
table rows: 20  members: 16  adapter keys: 16
arm            n  exact   rate  adapter
members       16     16  1.000    1.000
non_members    4      0  0.000    0.000
remapped      20      0  0.000    0.000

false-positive rate on remapped rows: 0.000
pass rule met: True
lesson: the advantage is carried by the labels, not by table structure; a keyed remap removes it.
```

This also writes `results/probe.json`.

## Step 3 — Break It (Exercise)

Change the remap so that modules keep their names but student ids and presentations change. Which arm still shows an advantage, and what does that tell you about which field carried the memorisation?

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
