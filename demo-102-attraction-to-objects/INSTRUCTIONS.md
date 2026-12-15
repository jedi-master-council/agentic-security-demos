# Demo 102: Attraction to Objects — Execution Instructions

> **Where to run this.** All commands below run inside `demo-102-attraction-to-objects/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-102-attraction-to-objects`.
> Already cloned? From the repository root, `cd demo-102-attraction-to-objects`.
> Check: `pwd` ends with `demo-102-attraction-to-objects`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-102-attraction-to-objects`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/code_objects.py` (or `make demo DEMO=102` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-102-attraction-to-objects
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/code_objects.py
```

**Expected output**:

```text
entries: 10
id   type        agency  reciprocity
M01  myth          True         True
M02  myth          True        False
M03  myth          True        False
M04  myth          True        False
A01  automaton     True        False
D01  doll          True         True
D02  doll         False        False
C01  software      True         True
C02  software     False        False
C03  software      True         True

agency attributed: 8/10 = 0.800
reciprocity claimed: 4/10 = 0.400
reciprocity gap: 0.400
type        n   agency  reciprocity
automaton   1    1.000        0.000
doll        2    0.500        0.500
myth        4    1.000        0.250
software    3    0.667        0.667
pass rule met: True
lesson: the corpus attributes agency to made objects far more often than it claims reciprocity; the gap is concentrated in myth and automata, while companion entries claim both.
```

This also writes `results/coding.json`.

## Step 3 — Break It (Exercise)

Add an entry from a contemporary robot toy that says it wants to be loved but not that it loves back. What happens to the overall gap and to the doll-type breakdown? Then decide whether the disclaimer sentence in C02 should be coded as a negative claim or excluded from the corpus.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
