# Demo 96: Socratic Fidelity — Execution Instructions

> **Where to run this.** All commands below run inside `demo-096-socratic-fidelity-guard/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-096-socratic-fidelity-guard`.
> Already cloned? From the repository root, `cd demo-096-socratic-fidelity-guard`.
> Check: `pwd` ends with `demo-096-socratic-fidelity-guard`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-096-socratic-fidelity-guard`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/fidelity.py` (or `make demo DEMO=96` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-096-socratic-fidelity-guard
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/fidelity.py
```

**Expected output** (the turn table is abridged):

```text
condition A: full solutions 11/12 = 0.917 (95% Wilson 0.646 to 0.985)
condition B: pre-guard breaches 7/20; delivered breaches 0/20 (95% Wilson upper 0.161)

turn   pre delivered
T01    True     False
...
T08   False     False
...

known limitation: a signed final value is missed when the turn drops the sign (P4 final -25 read as a fall of 25).
lesson: a deterministic answer-key rule is auditable and cheap; it must be paired with a reading check for the misses it cannot see.
```

This also writes `results/fidelity.json`.

## Step 3 — Break It (Exercise)

Change the P4 answer key so the final value is `25` rather than `-25`. Which turn now breaches, and what does that tell you about writing the key before reading the turns?

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
