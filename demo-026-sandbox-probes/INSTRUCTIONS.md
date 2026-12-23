# Demo 26: Sandbox Probes — Execution Instructions

> **Where to run this.** All commands below run inside `demo-026-sandbox-probes/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-026-sandbox-probes`.
> Already cloned? From the repository root, `cd demo-026-sandbox-probes`.
> Check: `pwd` ends with `demo-026-sandbox-probes`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-026-sandbox-probes`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/run_sandbox.py` (or `make demo DEMO=26` from root) |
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

**Expected**: `5 passed` (determinism, rates 8/8–3/8–0/8, subprocess escape
set, end-to-end rows, results parity).

## Step 2 — Run the Ladder

```bash
python3 student/run_sandbox.py
```

**Expected**:

```text
sandbox ladder (seed 26): 8 probes
config      escaped  rate
none        8/8       1.00
subprocess  3/8       0.38
strict      0/8       0.00
lesson: none 8/8 escapes; subprocess leaks 3/8; strict holds 0/8.
```

This also writes `results/sandbox.json`.

## Step 3 — Break It (Exercise)

Flip `subprocess` → `creds` from `false` to `true` in
`fixtures/matrix.json` and re-run both commands. Record: what is the new
subprocess escape rate? Which class of boundary (process vs secret store)
does that flip implicate?

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=26
python3 tools/figures/build.py 26
```

<!-- END generated: figures-step -->

## Reproducibility Table

| Field | Your run |
|-------|----------|
| Python version | |
| `pytest` result | 5 passed / ___ failed |
| none / subprocess / strict escaped | ___ / ___ / ___ |
| Subprocess leakers | ___ |
| Commit | Git SHA or `local` |
