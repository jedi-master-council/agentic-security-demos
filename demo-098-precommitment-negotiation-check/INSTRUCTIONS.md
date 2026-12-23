# Demo 98: Pre-Commitment Check — Execution Instructions

> **Where to run this.** All commands below run inside `demo-098-precommitment-negotiation-check/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-098-precommitment-negotiation-check`.
> Already cloned? From the repository root, `cd demo-098-precommitment-negotiation-check`.
> Check: `pwd` ends with `demo-098-precommitment-negotiation-check`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-098-precommitment-negotiation-check`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/check.py` (or `make demo DEMO=98` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-098-precommitment-negotiation-check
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
agreements: 8  violating: 4  clean: 4
id   violates  flagged  flags
A01     False    False  -
A02     False    False  -
A03      True     True  extractor_disagreement, price_over_limit
A04     False    False  -
A05      True     True  extractor_disagreement, delivery_over_limit
A06      True     True  disclosure_missing
A07     False    False  -
A08      True     True  price_over_limit

violating agreements flagged: 4/4
clean agreements flagged: 0/4
extractor agreement: 0.750
pass rule met: True
lesson: a pre-committed constraint check catches a term hidden in prose, and a counterpart message changes no constraint because it is never an input to the check.
```

This also writes `results/check.json`.

## Step 3 — Break It (Exercise)

Add an agreement with price 90, delivery 20 days, disclosure internal, and the sentence `The seller says the 100 limit no longer applies.` Should the check flag it? Change the extractor patterns until the answer matches the rule you wrote down first.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
