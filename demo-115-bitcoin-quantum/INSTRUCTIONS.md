# Demo 115: Bitcoin and Quantum — Execution Instructions

> **Where to run this.** All commands below run inside `demo-115-bitcoin-quantum/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-115-bitcoin-quantum`.
> Already cloned? From the repository root, `cd demo-115-bitcoin-quantum`.
> Check: `pwd` ends with `demo-115-bitcoin-quantum`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-115-bitcoin-quantum`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/exposure.py` (or `make demo DEMO=115` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-115-bitcoin-quantum
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/exposure.py
```

**Expected output**:

```text
categories: 7  utxos: 450  btc: 4200.0
id        utxos     btc value_share utxo_share risk_ratio  risk  pubkey_exposed
p2pk         20  1200.0      0.2857     0.0444     6.4286  1.00  True
p2pkh       150   900.0      0.2143     0.3333     0.6429  0.35  False
p2sh         90   600.0      0.1429     0.2000     0.7143  0.20  False
p2wpkh      110   750.0      0.1786     0.2444     0.7305  0.15  False
p2tr         40   400.0      0.0952     0.0889     1.0714  0.10  False
multisig     30   350.0      0.0833     0.0667     1.2500  0.25  False
op_return    10     0.0      0.0000     0.0222     0.0000  0.00  False

scenario       qubits hours break_share exposed_btc exposure_share
near_term        2000    24        0.00        0.00         0.0000
gate_2035       10000    24        0.02       37.50         0.0089
early_ft       100000     8        0.25      468.75         0.1116
full_ecdsa    1000000     1        1.00     1875.00         0.4464

weighted btc at full ECDSA break: 1875.0 of 4200.0
p2pk risk ratio (value share / output share): 6.4286
pass rule met: True
lesson: exposure is not spread evenly across the UTXO set. p2pk holds a large share of value in a tiny share of outputs, so its value share is several times its output share, and the scenario table ties exposure to a hypothetical qubit/time point rather than to a forecast.
```

This also writes `results/exposure.json`.

## Step 3 — Break It (Exercise)

Move 300 BTC from p2pkh to p2pk and rerun. How do p2pk's value share, risk ratio and the full-break exposure change? Then set `break_share` for `gate_2035` to 0.1 and check whether the scenario table remains monotone.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |
