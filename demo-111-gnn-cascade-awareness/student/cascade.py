"""Demo 111: GNN cascade awareness - fixed-weight message passing versus degree.

A small synthetic grid has node stress, age and a cascade-failure label. The
script runs a deterministic two-layer message-passing network with fixed
weights: each layer mixes a node's own value with the mean of its neighbours'
values, then applies a nonlinearity. Scores are compared with a degree
baseline by ROC AUC.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/cascade.py
"""
from __future__ import annotations

import json
import math
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "grid.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def adjacency(data: dict) -> dict[str, list[str]]:
    adj = {node["id"]: [] for node in data["nodes"]}
    for left, right in data["edges"]:
        if left not in adj or right not in adj:
            raise ValueError(f"edge references unknown node: {left}-{right}")
        adj[left].append(right)
        adj[right].append(left)
    return {node: sorted(neighbours) for node, neighbours in adj.items()}


def mean_neighbour(values: dict[str, float], adj: dict[str, list[str]], node: str) -> float:
    neighbours = adj[node]
    return sum(values[n] for n in neighbours) / len(neighbours) if neighbours else 0.0


def relu(x: float) -> float:
    return max(0.0, x)


def sigmoid(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))


def pass_messages(data: dict) -> tuple[dict[str, float], dict[str, float]]:
    """Two fixed-weight message-passing layers over the stress feature."""
    adj = adjacency(data)
    w1 = data["weights"]["layer1"]
    w2 = data["weights"]["layer2"]
    own = {node["id"]: node["stress"] for node in data["nodes"]}
    h1 = {}
    for node in own:
        mixed = w1["self"] * own[node] + w1["neighbor"] * mean_neighbour(own, adj, node) + w1["bias"]
        h1[node] = relu(mixed)
    scores = {}
    for node in own:
        mixed = w2["self"] * h1[node] + w2["neighbor"] * mean_neighbour(h1, adj, node) + w2["bias"]
        scores[node] = sigmoid(mixed)
    return h1, scores


def auc(scores: dict[str, float], labels: dict[str, int]) -> float:
    """Rank-sum ROC AUC with average ranks for ties."""
    positives = [node for node, label in labels.items() if label == 1]
    negatives = [node for node, label in labels.items() if label == 0]
    if not positives or not negatives:
        raise ValueError("AUC needs both positive and negative labels")
    wins = 0.0
    for pos in positives:
        for neg in negatives:
            if scores[pos] > scores[neg]:
                wins += 1.0
            elif scores[pos] == scores[neg]:
                wins += 0.5
    return wins / (len(positives) * len(negatives))


def main() -> None:
    data = load()
    adj = adjacency(data)
    labels = {node["id"]: node["label"] for node in data["nodes"]}
    h1, scores = pass_messages(data)
    degrees = {node: len(neighbours) for node, neighbours in adj.items()}
    degree_scores = {node: float(degree) for node, degree in degrees.items()}
    gnn_auc = auc(scores, labels)
    degree_auc = auc(degree_scores, labels)
    passed = gnn_auc >= 0.95 and gnn_auc > degree_auc

    print(f"nodes: {len(data['nodes'])}  edges: {len(data['edges'])}  layers: 2")
    print(f"{'id':<4s} {'deg':>3s} {'stress':>7s} {'h1':>7s} {'score':>7s} {'label':>5s}")
    for node in data["nodes"]:
        nid = node["id"]
        print(
            f"{nid:<4s} {degrees[nid]:>3d} {node['stress']:>7.2f} {h1[nid]:>7.4f} "
            f"{scores[nid]:>7.4f} {labels[nid]:>5d}"
        )
    print()
    print(f"GNN AUC: {gnn_auc:.4f}")
    print(f"degree baseline AUC: {degree_auc:.4f}")
    print(f"pass rule met: {passed}")
    print(
        "lesson: two rounds of neighbourhood averaging raise AUC over a degree baseline "
        "because the label depends on a neighbour's stress; degree counts edges without "
        "reading what flows along them."
    )

    write(
        "cascade.json",
        {
            "demo": "demo-111-gnn-cascade-awareness",
            "h1": {n: round(v, 4) for n, v in h1.items()},
            "scores": {n: round(v, 4) for n, v in scores.items()},
            "degrees": degrees,
            "labels": labels,
            "gnn_auc": round(gnn_auc, 4),
            "degree_auc": round(degree_auc, 4),
            "passed": passed,
            "lesson": "Neighbourhood averaging beats a degree baseline when the label depends "
                      "on what flows along edges, not on how many edges a node has.",
        },
    )


if __name__ == "__main__":
    main()
