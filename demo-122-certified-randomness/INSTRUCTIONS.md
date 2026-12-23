# Demo 122: Certified Randomness — Execution Instructions

> **Where to run this.** All commands below run inside
> `demo-122-certified-randomness/`.
> From the repository root, `cd demo-122-certified-randomness`.
> Check: `pwd` ends with `demo-122-certified-randomness`; `ls` shows
> `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository
> root: `cd` to the folder that contains `demo-122-certified-randomness`,
> then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/certify.py` (or `make demo DEMO=122` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.
No hardware or entropy source is accessed, and nothing here certifies any
randomness.

---

## Step 0 — Environment Check

```bash
cd demo-122-certified-randomness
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
rounds: 256  actions: 4  fairness tolerance: 0.06  guess limit: 0.60

source                 counts                   bias uniform binding  guess accept
commit_reveal_beacon   [63, 65, 63, 65]       0.0039    True    True 0.2461   True
weak_lcg               [64, 64, 64, 64]       0.0000    True   False 1.0000  False
tampered_beacon        [256, 0, 0, 0]         0.7500   False   False 1.0000  False

beacon binding failures: 0  tampered binding failures: 256
weak LCG next-output guesses correct: 100.0%  recoverable previous state: True
pass rule met: True
lesson: uniform-looking counts are not certification. The weak LCG passes balance yet exposes a predictable recurrence, and a source that keeps its commitment but switches its revealed share after seeing the challenge breaks binding. A certificate must cover commitment, recomputation and unpredictability, not only output statistics.
```

This also writes `results/certificates.json`. Compare the `uniform` and `accept`
columns for `weak_lcg`: its counts are perfectly even and it is still rejected.
That gap is the demo.

## Step 3 — Break It (Exercise)

Raise `guess_accuracy_limit` to 1.0 in `fixtures/randomness.json` and rerun: which
source is now accepted, and why is that wrong? Restore it, then remove the
commitment comparison in `certify_beacon` and explain which check still rejects
the tampered beacon. Finally, describe a tampering strategy that would keep the
counts balanced, and say which check is the only one left to catch it.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
