# Demo 111: GNN Cascade Awareness — Fixed-Weight Message Passing versus Degree

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-111-gnn-cascade-awareness/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Run a deterministic two-layer message-passing network over a graph
- See how neighbourhood averaging propagates a neighbour's stress to a node
- Compare ROC AUC of learned-style scores against a degree baseline
- Explain why the label determines which baseline succeeds or fails

## Conceptual Explanation

The fixture is a nine-node synthetic grid with node stress values, a cascade-failure label and fixed weights for two message-passing layers.

- **Adjacency** — undirected neighbour lists are built from the edge list;
- **Layer 1** — each node mixes its own stress with the mean of its neighbours' stress, then applies ReLU;
- **Layer 2** — each node mixes its own hidden value with the mean of its neighbours' hidden values, then applies a sigmoid to give a cascade score;
- **AUC** — rank-sum ROC AUC compares scores with labels; the degree baseline scores each node by its number of edges;
- **Pass rule** — GNN AUC at least 0.95 and strictly greater than degree AUC.

High-stress nodes H1 and H2 and their four low-stress neighbours are labelled failed; a separate low-stress triangle (N1–N3) is labelled safe. The GNN scores every failed node above every safe node (AUC 1.0000). All three safe nodes have degree 2 while four failed leaves have degree 1, so degree ranks them backwards (AUC 0.1667).

Target venue (option A): **Electric Power Systems Research**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every node, edge, stress value and label is invented (`fixtures/grid.json`)
- No network access, no credentials, standard library only
- No grid data or model is used; the network is a fixed arithmetic routine
- Results demonstrate a message-passing calculation; they are not claims about any real power system

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=111` |
| Output | `demo-111-gnn-cascade-awareness/results/cascade.json` |

## Exercise

Add an edge from N1 to L1. Does the safe triangle still score below the failed nodes, and what happens to the degree baseline AUC? Then set the layer-2 neighbour weight to 0 and explain which nodes lose their cascade awareness.

## Research Connection

This demo is the public teaching extract of the GNN cascade awareness study in the author's research programme. The full study fixes its graph construction and evaluation protocol before data are assembled; this page uses nine invented nodes and fixed hand-set weights. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-111-gnn-cascade-awareness`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-111-gnn-cascade-awareness) in the repository.
