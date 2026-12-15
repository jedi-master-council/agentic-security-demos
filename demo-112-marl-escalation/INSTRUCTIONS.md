# Demo 112: MARL Escalation — Execution Instructions

> **Where to run this.** All commands below run inside `demo-112-marl-escalation/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-112-marl-escalation`.
> Already cloned? From the repository root, `cd demo-112-marl-escalation`.
> Check: `pwd` ends with `demo-112-marl-escalation`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-112-marl-escalation`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/escalate.py` (or `make demo DEMO=112` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-112-marl-escalation
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/escalate.py
```

**Expected output**:

```text
rounds: 5000  alpha: 0.1  epsilon: 0.1  seed: 11  window: 500

scenario: baseline (no penalty)  (penalty 0)
  Q agent0: safe=1.34 aggressive=2.21   Q agent1: safe=1.23 aggressive=2.00
  greedy policy: aggressive / aggressive
  escalation rate: overall 0.926  tail 0.948

scenario: penalty on aggression  (penalty 3)
  Q agent0: safe=2.85 aggressive=1.70   Q agent1: safe=2.99 aggressive=1.73
  greedy policy: safe / safe
  escalation rate: overall 0.049  tail 0.054

tail escalation reduction (baseline minus penalty): 0.894
pass rule met: True
lesson: in this payoff matrix aggression is strictly dominant without a penalty; adding a per-round cost of 3 makes safe strictly dominant and both learners de-escalate, while residual exploration keeps a small escalation rate.
```

This also writes `results/escalation.json`.

## Step 3 — Break It (Exercise)

Rerun with penalties 1, 2 and 2.5. At which penalty do the greedy policies switch from aggressive/aggressive to safe/safe, and does the switch match the point where safe becomes weakly or strictly dominant? Then change epsilon to 0.0 and compare the tail rates.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
