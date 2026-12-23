# Demo 93: Pipeline Reliability — Execution Instructions

> **Where to run this.** All commands below run inside `demo-093-pipeline-reliability/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-093-pipeline-reliability`.
> Already cloned? From the repository root, `cd demo-093-pipeline-reliability`.
> Check: `pwd` ends with `demo-093-pipeline-reliability`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-093-pipeline-reliability`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/reliability.py` (or `make demo DEMO=93` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-093-pipeline-reliability
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/reliability.py
```

**Expected output**:

```text
stage      reached failed  hazard survival
plan            30      2   0.067    0.933
retrieve        28      3   0.107    0.833
act             25      4   0.160    0.700
verify          21      2   0.095    0.633
submit          19      1   0.053    0.600

task success: 18/30 = 0.600
failure modes: planning 2, environment_fault 4, tool_misuse 3, verification_gap 2, budget_exhaustion 1

scenario               success   delta
baseline                 0.600       -
retries                  0.643  +0.043
verifier gate            0.638  +0.038
redundancy (adjusted)    0.614  +0.014
redundancy (naive)       0.629  +0.029
all levers               0.700  +0.100

single-lever ranking: retries (+0.043) > verifier gate (+0.038) > redundancy (adjusted) (+0.014)
lesson: small per-stage hazards compound; retries and verifier gates buy more than redundancy once a shared environment fault is counted.
```

This also writes `results/reliability.json`.

## Step 3 — Break It (Exercise)

Change one trace so that a task fails at `retrieve` and another fails at `act` for the same environment reason. How much does the naive redundancy gain move, and why?

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=93
python3 tools/figures/build.py 93
```

<!-- END generated: figures-step -->

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
