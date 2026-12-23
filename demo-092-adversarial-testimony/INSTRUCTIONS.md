# Demo 92: Adversarial Testimony — Execution Instructions

> **Where to run this.** All commands below run inside `demo-092-adversarial-testimony/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-092-adversarial-testimony`.
> Already cloned? From the repository root, `cd demo-092-adversarial-testimony`.
> Check: `pwd` ends with `demo-092-adversarial-testimony`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-092-adversarial-testimony`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/testimony.py` (or `make demo DEMO=92` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-092-adversarial-testimony
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/testimony.py
```

**Expected output**:

```text
report corrupt      naive reputation provenance   vigilant    audited
r01    Y                A          A          R          R          R
r02    Y                A          A          A          A          R
r03    Y                A          R          R          R          R
r04    Y                A          A          R          R          R
r05    Y                A          A          A          R          R
r06    Y                A          R          R          R          R
r07    -                A          A          R          R          R
r08    -                A          A          A          A          A
r09    -                A          A          R          R          R
r10    -                A          A          A          R          R
r11    -                A          A          A          A          A
r12    -                A          A          A          A          A

policy     accepted false-def false-caution justified
naive            12         6             0         6
reputation       10         4             0         8
provenance        6         2             2         8
vigilant          4         1             3         8
audited           3         0             3         9

A = accept the report, R = reject it; corrupt Y marks a report that transmits a corrupted instruction.
lesson: reputation is not entitlement; it accepts every corrupted report. Auditing the independence of corroboration removes the last false deference here, at the cost of false caution.
```

This also writes `results/testimony.json`.

## Step 3 — Break It (Exercise)

The audited policy removes every false deference in this fixture, but it is given a signal — independent corroboration — that a real adversary may forge. Add one report whose corroboration looks independent but is not, and see which policy fails first.

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=92
python3 tools/figures/build.py 92
```

<!-- END generated: figures-step -->

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
