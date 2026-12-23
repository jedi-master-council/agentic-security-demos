# Demo 58: Education Work AI Exposure — Execution Instructions

> **Where to run this.** All commands below run inside `demo-058-work-ai-exposure/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-058-work-ai-exposure`.
> Already cloned? From the repository root, `cd demo-058-work-ai-exposure`.
> Check: `pwd` ends with `demo-058-work-ai-exposure`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-058-work-ai-exposure`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/run_exposure.py` (or `make demo DEMO=58` from root) |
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
python3 student/run_exposure.py
```

**Expected** (abridged):

```
Demo 58: task exposure on synthetic higher-education roles

  tutor mean exposure 0.5
  family means {...}
  share of tasks marked agentic 0.5
```

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=58
python3 tools/figures/build.py 58
```

<!-- END generated: figures-step -->

## What to look for

- The tutor averages 0.8 and 0.2, so 0.5.
- Half of the six tasks are tagged agentic.
- Nothing here is an estimate for the UK workforce.
