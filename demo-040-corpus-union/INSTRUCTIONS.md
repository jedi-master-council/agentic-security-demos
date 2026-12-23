# Demo 40: Corpus Union — Execution Instructions

> **Where to run this.** All commands below run inside `demo-040-corpus-union/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-040-corpus-union`.
> Already cloned? From the repository root, `cd demo-040-corpus-union`.
> Check: `pwd` ends with `demo-040-corpus-union`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-040-corpus-union`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/run_corpus.py` (or `make demo DEMO=40` from root) |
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

**Expected**: `6 passed` (determinism, 9 unique after dedupe, normalisation
folding, 7/9 releasable with r07+r08 blocked, results parity, stdlib-only).

## Step 2 — Run the Union

```bash
python3 student/run_corpus.py
```

**Expected**:

```text
records 12  unique 9
duplicates removed 3
releasable 7/9
blocked: r07, r08.
```

This also writes `results/corpus.json`.

## Step 3 — Break It (Exercise)

Change `r07`'s licence to `permissive` in `fixtures/records.json` and re-run
both commands. Record: does the releasable count move to 8/9? Why does the
licence gate — not the dedupe — own that change?

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=40
python3 tools/figures/build.py 40
```

<!-- END generated: figures-step -->

## Reproducibility Table

| Field | Your run |
|-------|----------|
| Python version | |
| `pytest` result | 6 passed / ___ failed |
| Unique / Releasable | ___ / ___ |
| Blocked ids | ___ |
| Commit | Git SHA or `local` |
