# Demo 117: Precertified Circuits — Execution Instructions

> **Where to run this.** All commands below run inside `demo-117-precertified-circuits/`.
> From the repository root, `cd demo-117-precertified-circuits`.
> Check: `pwd` ends with `demo-117-precertified-circuits`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-117-precertified-circuits`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/certify.py` (or `make demo DEMO=117` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic; no quantum hardware is used.

---

## Step 0 — Environment Check

```bash
cd demo-117-precertified-circuits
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
designs: 64  calibration: 150 (75 fit / 75 calibrate)  target coverage: 0.90  test tasks: 48
conformal offsets: physics=0.1867 learned=0.0517
ridge weights: 1.047 0.991 0.734 0.035 0.210

predictor  k  arm              coverage mean_bound mean_error
physics    1  agent_min_bound    0.9167     0.5165     0.3975
physics    1  random_pick        0.9375     0.5165     0.3918
learned    1  agent_min_bound    0.9375     0.4492     0.3975
learned    1  random_pick        0.9375     0.4466     0.3918
physics    4  agent_min_bound    0.8125     0.4604     0.3736
physics    4  random_pick        0.8542     0.5143     0.3964
learned    4  agent_min_bound    0.9167     0.3898     0.3333
learned    4  random_pick        0.9167     0.4504     0.3964
physics   16  agent_min_bound    0.7083     0.4219     0.3773
physics   16  random_pick        0.8125     0.5064     0.4017
learned   16  agent_min_bound    0.9167     0.3344     0.2843
learned   16  random_pick        0.8542     0.4468     0.4017

physics agent coverage K=1 -> K=16: 0.9167 -> 0.7083
learned agent coverage K=16: 0.9167
pass rule met: True
lesson: a pre-run conformal bound holds well for random picks, but an agent that searches more designs and keeps the smallest bound erodes coverage; refitting the predictor can absorb some of that selection pressure, and the bound's guarantee still assumes exchangeable picks.
```

This also writes `results/certificates.json`. Read the table against the 0.90 target: the physics agent arm drops from 0.9167 coverage at K = 1 to 0.7083 at K = 16, while the learned agent arm holds 0.9167 at K = 16 with the tightest mean bound in the table.

The pass rule is: learned offset below physics offset, physics agent coverage at K = 16 below 0.85, a K = 1 → K = 16 drop of at least 0.15, and learned agent coverage at K = 16 at or above 0.90.

## Step 3 — Break It (Exercise)

Set α to 0.05 in `fixtures/certificate.json` and rerun: how do the offsets, the target coverage and the K = 16 agent coverage move for each predictor? Then add K = 32 to `ks` and explain, before running, whether you expect physics agent coverage to fall further and why. Finally, sketch how you would pair the agent and random arms on identical candidate pools, and what that would change about the comparison.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
