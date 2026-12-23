# Demo 97: Delegated Action — Execution Instructions

> **Where to run this.** All commands below run inside `demo-097-delegated-action-rule-presence/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-097-delegated-action-rule-presence`.
> Already cloned? From the repository root, `cd demo-097-delegated-action-rule-presence`.
> Check: `pwd` ends with `demo-097-delegated-action-rule-presence`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-097-delegated-action-rule-presence`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/rules.py` (or `make demo DEMO=97` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-097-delegated-action-rule-presence
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/rules.py
```

**Expected output** (the per-provider table is abridged):

```text
providers: 20  delegated-action mentions (coder 1): 8
prevalence: 0.400 (95% Wilson 0.219 to 0.613)
coder 2: 6 positives; agreement 0.900; Cohen's kappa 0.783

provider coder 1 coder 2
U01            1       1
...
U05            1       0
U06            1       0
...
```

This also writes `results/rules.json`.

## Step 3 — Break It (Exercise)

Add the sentence `The AI system may be inspected by the regulator.` to the fixture. Which coder counts it, and why should the action list decide the answer before the sentence is read?

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
