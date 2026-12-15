# Demo 104: Agency Is the Threat — Execution Instructions

> **Where to run this.** All commands below run inside `demo-104-agency-is-the-threat/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-104-agency-is-the-threat`.
> Already cloned? From the repository root, `cd demo-104-agency-is-the-threat`.
> Check: `pwd` ends with `demo-104-agency-is-the-threat`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-104-agency-is-the-threat`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/classify_threat.py` (or `make demo DEMO=104` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-104-agency-is-the-threat
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/classify_threat.py
```

**Expected output**:

```text
systems: 12
id   scale   goal actions label agency  scale_rule
S01  large  False       0 low   low     high
S02  small   True       2 high  high    low
S03  large   True       2 high  high    high
S04  small  False       0 low   low     low
S05  large  False       0 low   low     high
S06  large   True       2 high  high    high
S07  small   True       1 high  high    low
S08  small  False       0 low   low     low
S09  large   True       2 high  high    high
S10  large  False       0 low   low     high
S11  small   True       2 high  high    low
S12  small   True       0 high  low     low

agency classifier accuracy: 11/12 = 0.917
scale classifier accuracy: 5/12 = 0.417
confusion (agency): tp=6 fp=0 fn=1 tn=5
confusion (scale): tp=3 fp=3 fn=4 tn=2
pass rule met: True
lesson: threat attribution in this fixture tracks goal-directed action, not model scale; a large passive model is labelled low, and a small planner without actuators is the one case the action rule misses.
```

This also writes `results/threats.json`.

## Step 3 — Break It (Exercise)

Change S12's label to low and rerun. What happens to the agency rule's accuracy and its false-positive count? Then add a system that is large, goal-directed and has actions but is labelled low; decide whether the label or the rule should change and write down the evidence you would need.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
