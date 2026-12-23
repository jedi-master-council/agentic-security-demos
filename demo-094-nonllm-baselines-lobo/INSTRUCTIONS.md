# Demo 94: Non-LLM Baselines — Execution Instructions

> **Where to run this.** All commands below run inside `demo-094-nonllm-baselines-lobo/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-094-nonllm-baselines-lobo`.
> Already cloned? From the repository root, `cd demo-094-nonllm-baselines-lobo`.
> Check: `pwd` ends with `demo-094-nonllm-baselines-lobo`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-094-nonllm-baselines-lobo`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/baselines.py` (or `make demo DEMO=94` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-094-nonllm-baselines-lobo
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/baselines.py
```

**Expected output**:

```text
learners: 36  presentations: 3
baseline        mean TVD
persistence        0.389
majority           0.278
global             0.444
sampling floor     0.164

best baseline: majority (0.278)
lesson: pooling every presentation hides cell composition; a cell-level majority beats copying a donor and beats one global answer.
```

This also writes `results/baselines.json`.

## Step 3 — Break It (Exercise)

Add a fourth cell with one learner. How does the sampling floor move, and why does a single-learner cell make the comparison unstable?

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
