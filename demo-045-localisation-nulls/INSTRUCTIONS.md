# Demo 45: Exact Nulls — Execution Instructions

> **Where to run this.** All commands below run inside `demo-045-localisation-nulls/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-045-localisation-nulls`.
> Already cloned? From the repository root, `cd demo-045-localisation-nulls`.
> Check: `pwd` ends with `demo-045-localisation-nulls`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-045-localisation-nulls`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/run_nulls.py` (or `make demo DEMO=45` from root) |
| Record results | 5 min | Fill reproducibility table below |
| **Total** | **~10 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic JSON.

---

## Step 0 — Environment Check

```bash
python3 --version          # must be 3.11 or newer
```

**Expected**: `Python 3.11.x` (or higher).

## Step 1 — Run the Tests

From this directory:

```bash
python3 -m pytest tests/ -v
```

**Expected**: `5 passed` (known tail, score ordering, transfer gap, design limit, results parity).

## Step 2 — Run the Null Check

```bash
python3 student/run_nulls.py
```

**Expected**:

```text
cases 8  alpha 0.01
transfer check: same recall 0.5 but p 1.84564e-05 vs 0.00155615; lift 5.0 vs 2.5 (not comparable).
design limit D=10 k=2 alpha=0.01: need pool >= 96
```

This also writes `results/nulls.json`.

## Step 3 — Break It (Exercise)

Change `case2`'s `tp` from `2` to `5` in `fixtures/cases.json` and re-run
both commands. Record: does case2 flip to significant? Why does the same
recall 0.50 in case5 vs case6 give p-values ~84x apart — and what does that
say about comparing lifts across corpora?

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=45
python3 tools/figures/build.py 45
```

<!-- END generated: figures-step -->

## Reproducibility Table

| Field | Your run |
|-------|----------|
| Python version | |
| `pytest` result | 5 passed / ___ failed |
| Significant cases at 0.01 | ___ |
| Transfer p-values | A ___ vs B ___ |
| Commit | Git SHA or `local` |
