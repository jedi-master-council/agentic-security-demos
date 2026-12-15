# Demo 116: Cross-Chain Quantum — Propagation, Shared Exposure and Single Points of Failure

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-116-crosschain-quantum/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Model cross-chain exposure as a decaying propagation over a bridge graph
- Identify chains whose reach exceeds a systemic threshold
- Find single-point bridge edges and articulation chains
- Separate shared exposure in a 2-edge-connected core from single-homed value

## Conceptual Explanation

The fixture defines six synthetic chains with values, seven bridges, a 0.5 per-hop decay and a systemic threshold of half the total value.

- **Distances** — breadth-first search gives shortest bridge distance from each origin;
- **Reach value** — for each chain, sum `value_j * decay**distance(i, j)` over reachable chains; this is the value put at risk if chain i breaks;
- **Systemic chains** — any chain whose reach exceeds half of total value;
- **Single points of failure** — a bridge is a cut edge if removing it disconnects its endpoints; a chain is an articulation node if removing it disconnects the remaining graph;
- **Shared exposure** — remove all cut edges; multi-node components are the shared core, singleton components are single-homed.

C1 reaches 1887.50 (0.6089) and C2 reaches 1781.25 (0.5746); all other chains stay below the 1550.0 threshold. The only cut edge is C5-C6 and the only articulation chain is C5. After removing C5-C6, the core {C1, C2, C3, C4, C5} holds 2850.0 of 3100.0 (0.9194) as shared exposure, leaving C6 as the single-homed chain.

Target venue (option A): **Journal of Information Security and Applications**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every chain, bridge and value is invented (`fixtures/bridges.json`)
- No network access, no credentials, standard library only
- No blockchain or bridge is queried; nothing here is financial advice
- Results demonstrate a graph procedure; they are not claims about any real bridge network

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=116` |
| Output | `demo-116-crosschain-quantum/results/propagation.json` |

## Exercise

Remove the C1-C4 bridge and rerun. Which edges become cut edges, does C1 or C2 remain systemic, and what happens to the shared exposure share? Then lower decay from 0.5 to 0.3 and explain why the threshold is crossed or not.

## Research Connection

This demo is the public teaching extract of the cross-chain quantum study in the author's research programme. The full study fixes its graph construction and exposure model before analysis; this page uses six invented chains and a fixed decay parameter. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-116-crosschain-quantum`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-116-crosschain-quantum) in the repository.
