# Demo 115: Bitcoin and Quantum — UTXO Category Exposure and Scenario Table

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Split a synthetic UTXO set by script category and compare value share with output share
- Read a risk ratio as value concentration in a category
- Build a scenario table that maps hypothetical qubit/time points to weighted exposure
- Keep hypothetical scenarios separate from forecasts

## How it works

The fixture defines seven synthetic UTXO categories with output counts, BTC values, whether the public key is exposed and a script-risk weight, plus four qubit/time scenarios with a share of ECDSA keys broken (`fixtures/utxos.json`).

1. **Category shares** — each category's share of total BTC and total outputs (`student/exposure.py`).
2. **Risk ratio** — value share divided by output share; above one means value is concentrated in that category relative to its output count.
3. **Weighted exposure** — the full-break exposure is the sum of `btc * script_risk`; a scenario multiplies it by the scenario's `break_share`.
4. **Scenario table** — qubits, hours, break share, exposed BTC and exposure share for each scenario.
5. **Pass rule** — p2pk has a risk ratio above 5 and value share above 0.25 with its public key exposed, and exposure shares are non-decreasing across scenarios.

On the fixture p2pk holds 20 of 450 outputs (0.0444) and 1200 of 4200 BTC (0.2857), a risk ratio of 6.4286. Full-break weighted exposure is 1875.0 BTC (0.4464). The four scenarios range from 0 to 1875.0 BTC exposed as `break_share` rises from 0 to 1.

## Conceptual Explanation

Quantum risk to a blockchain is not a single number; it depends on which outputs are vulnerable and at what hypothetical capability.

- **Concentration** — p2pk's value share is more than six times its output share. A category with few outputs can still hold a large fraction of value.
- **Script risk** — the script-risk weight is a synthetic stand-in for how much of a category's value becomes spendable if ECDSA breaks; it is an assumption fixed in the fixture, not a measurement.
- **Scenarios, not forecasts** — qubit counts and hours are hypothetical points. The table shows what follows from each `break_share`, not when or whether it will occur.
- **Exposure share is bounded** — even at `break_share = 1`, exposure share is 0.4464 because some value sits in scripts weighted lower or holding no value.

The exercise is to change the p2pk value and see the concentration ratio and full-break exposure move.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/utxos.json`); every category, count, value and scenario is invented
- No network access, no credentials, standard library only
- No blockchain node or market data is used; nothing here is financial advice
- Results demonstrate an exposure calculation; they are not claims about the Bitcoin network

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/exposure.json` |

## Research Connection

This demo is the public teaching extract of the Bitcoin and quantum study in the author's research programme. The full study fixes its category definitions and scenario assumptions before analysis; this page uses seven invented categories and four hypothetical scenarios. Nothing here is a publication claim or a venue result.

## Exercise

Move 300 BTC from p2pkh to p2pk and rerun. How do p2pk's value share, risk ratio and the full-break exposure change? Then set `break_share` for `gate_2035` to 0.1 and check whether the scenario table remains monotone.
