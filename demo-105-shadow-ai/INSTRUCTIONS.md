# Demo 105: Shadow AI — Execution Instructions

> **Where to run this.** All commands below run inside `demo-105-shadow-ai/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-105-shadow-ai`.
> Already cloned? From the repository root, `cd demo-105-shadow-ai`.
> Check: `pwd` ends with `demo-105-shadow-ai`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-105-shadow-ai`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/detect_shadow.py` (or `make demo DEMO=105` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-105-shadow-ai
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/detect_shadow.py
```

**Expected output**:

```text
events: 14
id   department   tool        channel  data      shadow exposure  gate
E01  finance      chatcorp    managed  internal   False    False  allow
E02  finance      quickchat   managed  secret      True     True  block
E03  legal        docuai      personal personal    True     True  block
E04  marketing    chatcorp    personal public      True    False  allow
E05  hr           resumeai    managed  personal    True     True  block
E06  hr           chatcorp    managed  personal   False    False  allow
E07  engineering  codehelper  personal internal    True    False  allow
E08  engineering  docuai      managed  secret     False    False  allow
E09  sales        quickchat   personal public      True    False  allow
E10  sales        chatcorp    personal internal    True    False  allow
E11  legal        summaryai   personal secret      True     True  block
E12  marketing    docuai      managed  internal   False    False  allow
E13  finance      chatcorp    managed  personal   False    False  allow
E14  hr           quickchat   managed  personal    True     True  block

shadow events: 9/14 = 0.643
shadow with sensitive data: 5/9 = 0.556
gate: blocked 5, allowed 9, residual shadow allowed 4
department   events shadow exposure
engineering       2      1        0
finance           3      1        1
hr                3      2        2
legal             2      2        2
marketing         2      1        0
sales             2      2        0
pass rule met: True
lesson: the gate blocks sensitive shadow use but four shadow events on internal or public data pass through; an inventory that sees every shadow event is different from a gate that only stops the worst ones.
```

This also writes `results/shadow.json`.

## Step 3 — Break It (Exercise)

Add an approved tool used on a personal channel with secret data. Is it shadow, is it exposure, and what does the gate do? Then change the gate so that it also blocks shadow use of internal data: how many events does it block now, and what residual shadow use remains?

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
