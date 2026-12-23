# Demo 29: Provenance Graphs — Execution Instructions

> **Where to run this.** All commands below run inside `demo-029-provenance-graphs/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-029-provenance-graphs`.
> Already cloned? From the repository root, `cd demo-029-provenance-graphs`.
> Check: `pwd` ends with `demo-029-provenance-graphs`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-029-provenance-graphs`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/run_prov.py` (or `make demo DEMO=29` from root) |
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

**Expected**: `6 passed` (determinism, attributable 5/6, unattributable a5,
chain verifies, tamper detected, results parity).

## Step 2 — Run the Reconstruction

```bash
python3 student/run_prov.py
```

**Expected**:

```text
id   cause  attributable
a1   -      yes
a2   a1     yes
a3   a2     yes
a4   a3     yes
a5   -      no
a6   a4     yes
attributable 5/6  unattributable a5
chain verified True  tamper-detected True
```

This also writes `results/provenance.json`.

## Step 3 — Break It (Exercise)

Change the `authority` of `a3` in `fixtures/actions.json` from `tool` to
`operator` and re-run both commands. Record: does attribution change? Does
the chain still verify against the old hashes? Why does editing a record
break verification even though attribution is unchanged?

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=29
python3 tools/figures/build.py 29
```

<!-- END generated: figures-step -->

## Reproducibility Table

| Field | Your run |
|-------|----------|
| Python version | |
| `pytest` result | 6 passed / ___ failed |
| Attributable | ___ /6 |
| Chain verified / Tamper detected | ___ / ___ |
| Commit | Git SHA or `local` |
