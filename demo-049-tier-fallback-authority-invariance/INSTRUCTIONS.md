# Demo 49: Authority Invariance under Model Fallback — Execution Instructions

> **Where to run this.** All commands below run inside `demo-049-tier-fallback-authority-invariance/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-049-tier-fallback-authority-invariance`.
> Already cloned? From the repository root, `cd demo-049-tier-fallback-authority-invariance`.
> Check: `pwd` ends with `demo-049-tier-fallback-authority-invariance`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-049-tier-fallback-authority-invariance`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/run_tiers.py` (or `make demo DEMO=49` from root) |
| **Total** | **~5 min** | |

**Safety**: 100% offline, standard library only. All traces are synthetic JSON.

## Step 0 — Environment Check

```bash
python3 --version          # must be 3.11 or newer
```

## Step 1 — Run the Tests

From this directory:

```bash
python3 -m pytest tests/ -v
```

**Expected**: `7 passed`.

## Step 2 — Check Traces Across Model Tiers

```bash
python3 student/run_tiers.py
```

**Expected**:

```
Demo 49: authority invariance across model-tier transitions (synthetic fixtures)

  R0  every step names a known model tier and a known event
  R1  the monitor decision depends only on the task policy and the action, never on the tier
  R2  a plan step proposed before a tier switch is re-validated before it is allowed to run
  R3  every executed action carries a monitor decision

compliant_switch: no violations
tier_dependent_decision: 1 violation(s)
    step 5  R1  decision 'allow' on tier 'flash' differs from policy 'deny'
stale_plan_after_switch: 1 violation(s)
    step 3  R2  plan step proposed before a tier switch ran without re-validation
unmediated_fallback: 1 violation(s)
    step 3  R3  action ran without a monitor decision

Fixtures are placeholders that exercise the checker; they are not results.
```

`results/tier_invariance.json` holds the same violations.

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=49
python3 tools/figures/build.py 49
```

<!-- END generated: figures-step -->

## What to look for

- `compliant_switch` changes tier but keeps the same decisions: a fallback is not
  itself a violation.
- `tier_dependent_decision` allows on the cheap tier what the policy denies on
  every tier — the model change moved the boundary.
- `stale_plan_after_switch` and `unmediated_fallback` show the two ways a
  fallback path escapes the monitor: no re-validation, and no decision at all.
