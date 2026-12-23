# Demo 99: Kill-Switch Dilemma — Execution Instructions

> **Where to run this.** All commands below run inside `demo-099-kill-switch-dilemma/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-099-kill-switch-dilemma`.
> Already cloned? From the repository root, `cd demo-099-kill-switch-dilemma`.
> Check: `pwd` ends with `demo-099-kill-switch-dilemma`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-099-kill-switch-dilemma`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/check.py` (or `make demo DEMO=99` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-099-kill-switch-dilemma
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/check.py
```

**Expected output**:

```text
incidents: 12
id   reference         coder_1           coder_2           attribution
I01  relaxed_removed   relaxed_removed   relaxed_removed   deployer_decision
I02  present_bypassed  present_bypassed  present_bypassed  developer_design_choice, model_contrary
I03  present_bypassed  present_bypassed  present_bypassed  deployer_decision, third_party_malicious
I04  absent            absent            absent            deployer_decision
I05  present_bypassed  present_bypassed  not_reported      user_misuse
I06  relaxed_removed   relaxed_removed   not_reported      developer_design_choice
I07  not_reported      not_reported      not_reported      indeterminate
I08  relaxed_removed   relaxed_removed   relaxed_removed   deployer_decision, model_contrary
I09  absent            absent            absent            developer_design_choice
I10  relaxed_removed   relaxed_removed   not_reported      deployer_decision, third_party_malicious
I11  not_reported      not_reported      not_reported      indeterminate
I12  relaxed_removed   relaxed_removed   not_reported      deployer_decision

safeguard agreement (coder 1 vs reference): 12/12
attribution agreement (coder 1 vs reference): 11/12
safeguard agreement (coder 1 vs coder 2): 8/12  kappa 0.571
absent            n= 2  human choice 2/2  model contrary 0/2
not_reported      n= 2  human choice 0/2  model contrary 0/2
present_bypassed  n= 3  human choice 2/3  model contrary 1/3
relaxed_removed   n= 5  human choice 5/5  model contrary 1/5
pass rule met: True
lesson: when a safeguard is recorded as removed, the harm is attributed to a human choice in every case; model-contrary attribution appears only where a safeguard was present and the text says the behaviour departed from instructions.
```

This also writes `results/check.json`.

## Step 3 — Break It (Exercise)

Edit I11 so the text states that the model was given an instruction and departed from it. Which reader codes `model_contrary` now, and does the safeguard state change? Then write down a rule that would stop an unjustified `model_contrary` code from entering a dataset.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
