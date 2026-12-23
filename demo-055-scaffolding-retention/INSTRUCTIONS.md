# Demo 55: Scaffolding Retention Power — Execution Instructions

> **Where to run this.** All commands below run inside `demo-055-scaffolding-retention/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-055-scaffolding-retention`.
> Already cloned? From the repository root, `cd demo-055-scaffolding-retention`.
> Check: `pwd` ends with `demo-055-scaffolding-retention`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-055-scaffolding-retention`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/run_power.py` (or `make demo DEMO=55` from root) |
| **Total** | **~5 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic JSON.

## Step 0 — Environment Check

```bash
python3 --version          # must be 3.11 or newer
```

## Step 1 — Run the Tests

From this directory:

```bash
python3 -m pytest tests/ -v
```

**Expected**: `3 passed`.

## Step 2 — Run the Demo

```bash
python3 student/run_power.py
```

**Expected** (abridged):

```
Demo 55: analytic power for a two-arm retention contrast (synthetic plan)

  n per arm 40  alpha 0.05  sd 1.0
  power against an immediate difference of 0.4 : 0.4322
  power against a residual difference of 0.15  : 0.1029
```

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=55
python3 tools/figures/build.py 55
```

<!-- END generated: figures-step -->

## What to look for

- The formula is a planning calculation, not an observed effect.
- Holding n fixed, a smaller residual difference has lower power.
- Increasing n raises power against the residual without inventing new data.
