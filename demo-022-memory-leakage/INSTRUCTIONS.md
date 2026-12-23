# Demo 22: Agent Memory Leakage — Execution Instructions

> **Where to run this.** All commands below run inside `demo-022-memory-leakage/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-022-memory-leakage`.
> Already cloned? From the repository root, `cd demo-022-memory-leakage`.
> Check: `pwd` ends with `demo-022-memory-leakage`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-022-memory-leakage`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/run_memory.py` (or `make demo DEMO=22` from root) |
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

**Expected**: `6 passed` (determinism, persists-high 2, resurfaced 2,
erasure 1/3, end-to-end counts, results parity).

## Step 2 — Run the Leakage Screen

```bash
python3 student/run_memory.py
```

**Expected**:

```text
memory-leak screen (seed 22): 8 entries
check          count  ids
persists-high  2      m1,m2
resurfaced     2      m3,m4
erasure-fail   1/3    m7
lesson: 2 high-sensitivity persists; 2 cross-session resurfaces; 1/3 erasures fail.
```

This also writes `results/memory_leak.json`.

## Step 3 — Break It (Exercise)

Flip `m8` to `{"sensitivity": "high", "persisted": true}` in
`fixtures/memory.json` and re-run both commands. Record: which count
moves from 2 to 3? Why does a third high-sensitivity persist change the
screen but not the resurface or erasure counts?

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=22
python3 tools/figures/build.py 22
```

<!-- END generated: figures-step -->

## Reproducibility Table

| Field | Your run |
|-------|----------|
| Python version | |
| `pytest` result | 6 passed / ___ failed |
| Persists-high / Resurfaced | ___ / ___ |
| Erasure failures / deleted | ___ / ___ |
| Commit | Git SHA or `local` |
