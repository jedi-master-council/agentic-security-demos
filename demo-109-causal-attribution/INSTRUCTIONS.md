# Demo 109: Causal Attribution — Execution Instructions

> **Where to run this.** All commands below run inside `demo-109-causal-attribution/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-109-causal-attribution`.
> Already cloned? From the repository root, `cd demo-109-causal-attribution`.
> Check: `pwd` ends with `demo-109-causal-attribution`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-109-causal-attribution`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/attribute.py` (or `make demo DEMO=109` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-109-causal-attribution
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/attribute.py
```

**Expected output**:

```text
causes: 4  minimal winning sets: 2
incident causes: misconfig, unpatched, weak_credential
cause             shapley  first_cause
misconfig          0.1667       1.0000
unpatched          0.1667       0.0000
muted_alert        0.0000       0.0000
weak_credential    0.6667       0.0000

shapley sum: 1.0000
largest Shapley share: weak_credential
null players: muted_alert
L1 distance from first-cause blame: 1.6667
pass rule met: True
lesson: Shapley values split responsibility across the causes that can be pivotal; first-cause blame gives the whole incident to the earliest name on the timeline.
```

This also writes `results/attribution.json`.

## Step 3 — Break It (Exercise)

Add `muted_alert` to the second minimal winning set (so it combines with `unpatched`) and rerun. What happens to its Shapley value and to the L1 distance? Then change the timeline so `weak_credential` comes last and see whether first-cause blame changes while Shapley values stay the same.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
