# Demo 111: GNN Cascade Awareness — Execution Instructions

> **Where to run this.** All commands below run inside `demo-111-gnn-cascade-awareness/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-111-gnn-cascade-awareness`.
> Already cloned? From the repository root, `cd demo-111-gnn-cascade-awareness`.
> Check: `pwd` ends with `demo-111-gnn-cascade-awareness`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-111-gnn-cascade-awareness`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/cascade.py` (or `make demo DEMO=111` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-111-gnn-cascade-awareness
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/cascade.py
```

**Expected output**:

```text
nodes: 9  edges: 7  layers: 2
id   deg  stress      h1   score label
H1     2    0.90  0.5100  0.5050     1
L1     1    0.10  0.5000  0.5025     1
L2     1    0.12  0.5200  0.5075     1
H2     2    0.85  0.4650  0.4825     1
L3     1    0.08  0.4300  0.4738     1
L4     1    0.15  0.5000  0.4913     1
N1     2    0.10  0.0000  0.2689     0
N2     2    0.08  0.0000  0.2689     0
N3     2    0.12  0.0000  0.2689     0

GNN AUC: 1.0000
degree baseline AUC: 0.1667
pass rule met: True
lesson: two rounds of neighbourhood averaging raise AUC over a degree baseline because the label depends on a neighbour's stress; degree counts edges without reading what flows along them.
```

This also writes `results/cascade.json`.

## Step 3 — Break It (Exercise)

Add an edge from N1 to L1. Does the safe triangle still score below the failed nodes, and what happens to the degree baseline AUC? Then set the layer-2 neighbour weight to 0 and explain which nodes lose their cascade awareness.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
