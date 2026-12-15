# Demo 115: Bitcoin and Quantum — UTXO Category Exposure and Scenario Table

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-115-bitcoin-quantum/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Split a synthetic UTXO set by script category and compare value share with output share
- Read a risk ratio as value concentration in a category
- Build a scenario table that maps hypothetical qubit/time points to weighted exposure
- Keep hypothetical scenarios separate from forecasts

## Conceptual Explanation

The fixture defines seven synthetic UTXO categories with output counts, BTC values, whether the public key is exposed and a script-risk weight, plus four qubit/time scenarios with a share of ECDSA keys broken.

- **Category shares** — each category's share of total BTC and total outputs;
- **Risk ratio** — value share divided by output share; above one means value is concentrated in that category relative to its output count;
- **Weighted exposure** — the full-break exposure is the sum of `btc * script_risk`; a scenario multiplies it by the scenario's `break_share`;
- **Scenario table** — qubits, hours, break share, exposed BTC and exposure share for each scenario;
- **Pass rule** — p2pk has a risk ratio above 5 and value share above 0.25 with its public key exposed, and exposure shares are non-decreasing across scenarios.

p2pk holds 20 of 450 outputs (0.0444) and 1200 of 4200 BTC (0.2857), a risk ratio of 6.4286. Full-break weighted exposure is 1875.0 BTC (0.4464). The four scenarios range from 0 to 1875.0 BTC exposed as `break_share` rises from 0 to 1.

Target venue (option A): **Journal of Financial Stability**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every category, count, value and scenario is invented (`fixtures/utxos.json`)
- No network access, no credentials, standard library only
- No blockchain node or market data is used; nothing here is financial advice
- Results demonstrate an exposure calculation; they are not claims about the Bitcoin network

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=115` |
| Output | `demo-115-bitcoin-quantum/results/exposure.json` |

## Exercise

Move 300 BTC from p2pkh to p2pk and rerun. How do p2pk's value share, risk ratio and the full-break exposure change? Then set `break_share` for `gate_2035` to 0.1 and check whether the scenario table remains monotone.

## Research Connection

This demo is the public teaching extract of the Bitcoin and quantum study in the author's research programme. The full study fixes its category definitions and scenario assumptions before analysis; this page uses seven invented categories and four hypothetical scenarios. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-115-bitcoin-quantum`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-115-bitcoin-quantum) in the repository.
