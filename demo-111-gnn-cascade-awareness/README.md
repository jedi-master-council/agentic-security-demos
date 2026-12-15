# Demo 111: GNN Cascade Awareness — Fixed-Weight Message Passing versus Degree

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Run a deterministic two-layer message-passing network over a graph
- See how neighbourhood averaging propagates a neighbour's stress to a node
- Compare ROC AUC of learned-style scores against a degree baseline
- Explain why the label determines which baseline succeeds or fails

## How it works

The fixture is a nine-node synthetic grid with node stress values, a cascade-failure label and fixed weights for two message-passing layers (`fixtures/grid.json`).

1. **Adjacency** — undirected neighbour lists are built from the edge list (`student/cascade.py`).
2. **Layer 1** — each node mixes its own stress with the mean of its neighbours' stress, then applies ReLU.
3. **Layer 2** — each node mixes its own hidden value with the mean of its neighbours' hidden values, then applies a sigmoid to give a cascade score.
4. **AUC** — rank-sum ROC AUC compares scores with labels; the degree baseline scores each node by its number of edges.
5. **Pass rule** — GNN AUC at least 0.95 and strictly greater than degree AUC.

On the fixture high-stress nodes H1 and H2 and their four low-stress neighbours are labelled failed; a separate low-stress triangle (N1–N3) is labelled safe. The GNN propagates stress to the leaves and scores every failed node above every safe node, giving AUC 1.0000. All three safe nodes have degree 2, while four failed leaves have degree 1, so degree alone ranks them backwards and gives AUC 0.1667.

## Conceptual Explanation

A graph neural network earns its keep when the label depends on relations rather than node attributes alone.

- **Message passing is neighbourhood averaging** — after one round a leaf sees its neighbour's stress; after two rounds it sees things two hops away.
- **Degree is not information flow** — the safe nodes have more edges than most failed leaves, so a degree baseline ranks them as higher risk.
- **Fixed weights make it auditable** — no training is involved, so every score can be recomputed by hand from the weights and edges.
- **The fixture is the argument** — the label is defined by local stress propagation, which is exactly what the architecture encodes. A different label would favour a different baseline.

The exercise is to change the graph or weights and see when the AUC advantage disappears.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/grid.json`); every node, edge, stress value and label is invented
- No network access, no credentials, standard library only
- No grid data or model is used; the network is a fixed arithmetic routine
- Results demonstrate a message-passing calculation; they are not claims about any real power system

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/cascade.json` |

## Research Connection

This demo is the public teaching extract of the GNN cascade awareness study in the author's research programme. The full study fixes its graph construction and evaluation protocol before data are assembled; this page uses nine invented nodes and fixed hand-set weights. Nothing here is a publication claim or a venue result.

## Exercise

Add an edge from N1 to L1. Does the safe triangle still score below the failed nodes, and what happens to the degree baseline AUC? Then set the layer-2 neighbour weight to 0 and explain which nodes lose their cascade awareness.
