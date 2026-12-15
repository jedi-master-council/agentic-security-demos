# Demo 103: Stored Programmes — Execution Instructions

> **Where to run this.** All commands below run inside `demo-103-islamic-mechanical-devices/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-103-islamic-mechanical-devices`.
> Already cloned? From the repository root, `cd demo-103-islamic-mechanical-devices`.
> Check: `pwd` ends with `demo-103-islamic-mechanical-devices`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-103-islamic-mechanical-devices`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/gear_train.py` (or `make demo DEMO=103` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-103-islamic-mechanical-devices
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/gear_train.py
```

**Expected output**:

```text
devices: 4
id   device               stages    ratio period described  match
D01  Banu Musa lamp            2      1/6      6         6  True
D02  al-Jazari pitcher         3     1/12     12        12  True
D03  Water clock               3     1/24     24        12  False
D04  Flute automaton           1      1/3      3         3  True

period match: 3/4
transcription error detected: D03 (computed 24, described 12)
pass rule met: True
lesson: a gear chain stores a sequence in its ratios; one copied tooth count changes the period, so the mechanism is evidence against the transcription.
```

This also writes `results/gear_train.json`.

## Step 3 — Break It (Exercise)

Change D03's last stage from `[15, 40]` to `[15, 20]`. What period does the mechanism now have, and does it match the text? Then change one tooth count in D01 until its period matches a described period of 12, and explain why more than one count can produce the same period.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
