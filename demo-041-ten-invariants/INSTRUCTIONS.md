# Demo 41: Ten Invariants — Execution Instructions

> **Where to run this.** All commands below run inside `demo-041-ten-invariants/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-041-ten-invariants`.
> Already cloned? From the repository root, `cd demo-041-ten-invariants`.
> Check: `pwd` ends with `demo-041-ten-invariants`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-041-ten-invariants`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/run_inv.py` (or `make demo DEMO=41` from root) |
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

**Expected**: `5 passed` (determinism, 7 hold / 3 violated, violated names
pinned, results parity, stdlib-only).

## Step 2 — Run the Checklist

```bash
python3 student/run_inv.py
```

**Expected**:

```text
invariants 10  holding 7  violated 3
verdict      name
hold         action-gated
hold         artifact-bom
hold         authority-bound
hold         eval-pinned
hold         human-approval
hold         scan-bound
hold         typed-commitments
VIOLATED     memory-gated
VIOLATED     provenance-travels
VIOLATED     reconstructable
```

This also writes `results/invariants.json`.

## Step 3 — Break It (Exercise)

Flip `inv06` (memory-gated) `holds` to `true` in `fixtures/checks.json` and
re-run both commands. Record: which tests fail, and why? What would count as
accepted evidence for reinstating that invariant under the synthesis rule?

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=41
python3 tools/figures/build.py 41
```

<!-- END generated: figures-step -->

## Reproducibility Table

| Field | Your run |
|-------|----------|
| Python version | |
| `pytest` result | 5 passed / ___ failed |
| Holding / Violated | ___ / ___ |
| Violated names | ___ |
| Commit | Git SHA or `local` |
