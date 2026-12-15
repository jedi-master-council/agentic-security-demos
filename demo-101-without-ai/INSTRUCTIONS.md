# Demo 101: Without AI — Execution Instructions

> **Where to run this.** All commands below run inside `demo-101-without-ai/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-101-without-ai`.
> Already cloned? From the repository root, `cd demo-101-without-ai`.
> Check: `pwd` ends with `demo-101-without-ai`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-101-without-ai`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/change_points.py` (or `make demo DEMO=101` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-101-without-ai
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/change_points.py
```

**Expected output**:

```text
episodes: 12
year  technology organisation lethality
1914  railway    state        12
1918  radio      state        15
1939  railway    state        18
1945  nuclear    state        45
1955  nuclear    state        42
1970  radio      network      30
1985  cyber      network      28
1995  cyber      network      32
2005  cyber      network      29
2015  cyber      individual   35
2022  ai         network      33
2024  ai         individual   38

cut   pre_n post_n pre_mean post_mean    diff       p  significant
1945      3      9    15.00     34.67   19.67  0.0045  True
1991      7      5    27.14     33.40    6.26  0.3245  False
2012      9      3    27.89     35.33    7.44  0.3000  False
2022     10      2    28.60     35.50    6.90  0.5000  False

organised share (state or network): 10/12 = 0.833
pre-1945: 3/3 = 1.000   post-1945: 7/9 = 0.778
significant change points: [1945]
pass rule met: True
lesson: a change point in the scale of harm is not by itself a change in the human capacity that organises it; report the scale series and the organising form together.
```

This also writes `results/change_points.json`.

## Step 3 — Break It (Exercise)

Move E04's lethality from 45 to 90 and rerun. What happens to the exact p-value at 1945, and why does one large outlier change the permutation distribution so much with three episodes on the pre side? Write down the minimum pre-1945 group size you would want before trusting the test.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
