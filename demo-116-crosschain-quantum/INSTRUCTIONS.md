# Demo 116: Cross-Chain Quantum — Execution Instructions

> **Where to run this.** All commands below run inside `demo-116-crosschain-quantum/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-116-crosschain-quantum`.
> Already cloned? From the repository root, `cd demo-116-crosschain-quantum`.
> Check: `pwd` ends with `demo-116-crosschain-quantum`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-116-crosschain-quantum`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/propagate.py` (or `make demo DEMO=116` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-116-crosschain-quantum
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/propagate.py
```

**Expected output**:

```text
chains: 6  bridges: 7  decay: 0.5  total value: 3100.0  threshold: 1550.0
id  name               value     reach   share  systemic
C1  Core L1           1000.0   1887.50  0.6089  True
C2  Execution hub      800.0   1781.25  0.5746  True
C3  Rollup A           400.0   1350.00  0.4355  False
C4  Rollup B           350.0   1456.25  0.4698  False
C5  Side chain         300.0   1412.50  0.4556  False
C6  Custody chain      250.0    893.75  0.2883  False

systemic chains (reach > half total): C1, C2
single-point bridge edges: C5-C6
articulation chains: C5
shared exposure (2-edge-connected core): 2850.0/3100.0 = 0.9194
single-homed chains: C6
pass rule met: True
lesson: exposure decays with bridge distance, but a short path can still put more than half the total value at risk. One bridge edge (C5-C6) and one chain (C5) are single points of failure, and the 2-edge-connected core carries most of the value as shared exposure.
```

This also writes `results/propagation.json`.

## Step 3 — Break It (Exercise)

Remove the C1-C4 bridge and rerun. Which edges become cut edges, does C1 or C2 remain systemic, and what happens to the shared exposure share? Then lower decay from 0.5 to 0.3 and explain why the threshold is crossed or not.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
