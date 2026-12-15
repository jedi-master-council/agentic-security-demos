# Demo 116: Cross-Chain Quantum — Propagation, Shared Exposure and Single Points of Failure

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Model cross-chain exposure as a decaying propagation over a bridge graph
- Identify chains whose reach exceeds a systemic threshold
- Find single-point bridge edges and articulation chains
- Separate shared exposure in a 2-edge-connected core from single-homed value

## How it works

The fixture defines six synthetic chains with values, seven bridges, a 0.5 per-hop decay and a systemic threshold of half the total value (`fixtures/bridges.json`).

1. **Distances** — breadth-first search gives shortest bridge distance from each origin (`student/propagate.py`).
2. **Reach value** — for each chain, sum `value_j * decay**distance(i, j)` over reachable chains; this is the value put at risk if chain i breaks.
3. **Systemic chains** — any chain whose reach exceeds half of total value.
4. **Single points of failure** — a bridge is a cut edge if removing it disconnects its endpoints; a chain is an articulation node if removing it disconnects the remaining graph.
5. **Shared exposure** — remove all cut edges; multi-node components are the shared core, singleton components are single-homed.

On the fixture C1 reaches 1887.50 (0.6089) and C2 reaches 1781.25 (0.5746); all other chains stay below the 1550.0 threshold. The only cut edge is C5-C6 and the only articulation chain is C5. After removing C5-C6, the core {C1, C2, C3, C4, C5} holds 2850.0 of 3100.0 (0.9194) as shared exposure, leaving C6 as the single-homed chain.

## Conceptual Explanation

A bridge graph turns individual key failures into network exposure, and graph structure tells you where the leverage is.

- **Distance decay** — a neighbouring chain contributes half its value, two hops a quarter. Even so, C1 and C2 sit at the centre of a dense core and put most of the total value within reach.
- **Cut edge versus articulation** — C5-C6 is the only edge whose removal disconnects the graph, and C5 is the only chain whose removal does. The rest of the core is 2-edge-connected, so no single bridge removal splits it.
- **Shared exposure** — most value sits in the shared core where multiple paths exist. That is resilience against a single bridge cut but not against compromise of a systemic chain.
- **Synthetic weights** — decay, values and threshold are assumptions. The value is in the procedure, not the numbers.

The exercise is to remove the C1-C4 bridge and watch the single points of failure change.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/bridges.json`); every chain, bridge and value is invented
- No network access, no credentials, standard library only
- No blockchain or bridge is queried; nothing here is financial advice
- Results demonstrate a graph procedure; they are not claims about any real bridge network

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/propagation.json` |

## Research Connection

This demo is the public teaching extract of the cross-chain quantum study in the author's research programme. The full study fixes its graph construction and exposure model before analysis; this page uses six invented chains and a fixed decay parameter. Nothing here is a publication claim or a venue result.

## Exercise

Remove the C1-C4 bridge and rerun. Which edges become cut edges, does C1 or C2 remain systemic, and what happens to the shared exposure share? Then lower decay from 0.5 to 0.3 and explain why the threshold is crossed or not.
