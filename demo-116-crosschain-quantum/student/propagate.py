"""Demo 116: cross-chain quantum risk - propagation, shared exposure, cut edges.

A synthetic bridge graph joins six chains carrying values. If a chain's keys
break, exposure propagates across bridges with a fixed decay per hop; the
script sums the reachable value from each origin, finds chains whose reach
exceeds half the total, and locates single points of failure: bridge edges and
chains whose removal disconnects the graph. Shared exposure is the value in
components that remain connected after all cut edges are removed.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/propagate.py
"""
from __future__ import annotations

import json
import os
from collections import deque

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "bridges.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def adjacency(data: dict, skip_edge: tuple[str, str] | None = None) -> dict[str, list[str]]:
    adj = {chain["id"]: [] for chain in data["chains"]}
    for left, right in data["bridges"]:
        if left not in adj or right not in adj:
            raise ValueError(f"bridge references unknown chain: {left}-{right}")
        if skip_edge is not None and {left, right} == set(skip_edge):
            continue
        adj[left].append(right)
        adj[right].append(left)
    return {node: sorted(neighbours) for node, neighbours in adj.items()}


def distances(adj: dict[str, list[str]], start: str) -> dict[str, int]:
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in adj[node]:
            if neighbour not in dist:
                dist[neighbour] = dist[node] + 1
                queue.append(neighbour)
    return dist


def reach_values(data: dict) -> dict[str, float]:
    adj = adjacency(data)
    values = {chain["id"]: chain["value"] for chain in data["chains"]}
    decay = data["decay"]
    reach = {}
    for origin in values:
        dist = distances(adj, origin)
        reach[origin] = sum(values[node] * (decay ** hop) for node, hop in dist.items())
    return reach


def cut_edges(data: dict) -> list[str]:
    """Bridges whose removal disconnects their endpoints."""
    cuts = []
    for left, right in data["bridges"]:
        adj = adjacency(data, skip_edge=(left, right))
        if right not in distances(adj, left):
            cuts.append("-".join(sorted((left, right))))
    return sorted(cuts)


def articulation_nodes(data: dict) -> list[str]:
    """Chains whose removal leaves the remaining graph in more than one component."""
    nodes = [chain["id"] for chain in data["chains"]]
    articulation = []
    for removed in nodes:
        remaining = [n for n in nodes if n != removed]
        if len(remaining) < 2:
            continue
        adj = adjacency(data)
        start = remaining[0]
        reachable = {start}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbour in adj[node]:
                if neighbour != removed and neighbour not in reachable:
                    reachable.add(neighbour)
                    queue.append(neighbour)
        if len(reachable) < len(remaining):
            articulation.append(removed)
    return sorted(articulation)


def components_after_cuts(data: dict) -> list[list[str]]:
    cuts = set(cut_edges(data))
    adj = {chain["id"]: [] for chain in data["chains"]}
    for left, right in data["bridges"]:
        if "-".join(sorted((left, right))) in cuts:
            continue
        adj[left].append(right)
        adj[right].append(left)
    seen: set[str] = set()
    components = []
    for node in sorted(adj):
        if node in seen:
            continue
        component = []
        queue = deque([node])
        seen.add(node)
        while queue:
            cur = queue.popleft()
            component.append(cur)
            for neighbour in adj[cur]:
                if neighbour not in seen:
                    seen.add(neighbour)
                    queue.append(neighbour)
        components.append(sorted(component))
    return components


def main() -> None:
    data = load()
    values = {chain["id"]: chain["value"] for chain in data["chains"]}
    names = {chain["id"]: chain["name"] for chain in data["chains"]}
    total = sum(values.values())
    reach = reach_values(data)
    threshold = data["systemic_threshold"] * total
    systemic = sorted(node for node, amount in reach.items() if amount > threshold)
    cuts = cut_edges(data)
    articulation = articulation_nodes(data)
    components = components_after_cuts(data)
    shared_components = [c for c in components if len(c) > 1]
    single_homed = sorted(node for c in components if len(c) == 1 for node in c)
    shared_value = sum(values[node] for c in shared_components for node in c)
    shared_share = shared_value / total
    passed = (
        systemic == ["C1", "C2"]
        and cuts == ["C5-C6"]
        and articulation == ["C5"]
        and single_homed == ["C6"]
        and shared_share > 0.8
    )

    print(
        f"chains: {len(values)}  bridges: {len(data['bridges'])}  "
        f"decay: {data['decay']}  total value: {total:.1f}  threshold: {threshold:.1f}"
    )
    print(f"{'id':<3s} {'name':<15s} {'value':>8s} {'reach':>9s} {'share':>7s}  systemic")
    for chain in data["chains"]:
        nid = chain["id"]
        print(
            f"{nid:<3s} {names[nid]:<15s} {values[nid]:>8.1f} {reach[nid]:>9.2f} "
            f"{reach[nid] / total:>7.4f}  {nid in systemic}"
        )
    print()
    print(f"systemic chains (reach > half total): {', '.join(systemic) if systemic else 'none'}")
    print(f"single-point bridge edges: {', '.join(cuts) if cuts else 'none'}")
    print(f"articulation chains: {', '.join(articulation) if articulation else 'none'}")
    print(
        f"shared exposure (2-edge-connected core): {shared_value:.1f}/{total:.1f} = {shared_share:.4f}"
    )
    print(f"single-homed chains: {', '.join(single_homed) if single_homed else 'none'}")
    print(f"pass rule met: {passed}")
    print(
        "lesson: exposure decays with bridge distance, but a short path can still put more "
        "than half the total value at risk. One bridge edge (C5-C6) and one chain (C5) are "
        "single points of failure, and the 2-edge-connected core carries most of the value "
        "as shared exposure."
    )

    write(
        "propagation.json",
        {
            "demo": "demo-116-crosschain-quantum",
            "total_value": total,
            "threshold": threshold,
            "reach": {node: round(amount, 2) for node, amount in reach.items()},
            "systemic_chains": systemic,
            "single_point_bridge_edges": cuts,
            "articulation_chains": articulation,
            "components_after_cuts": components,
            "shared_exposure_value": shared_value,
            "shared_exposure_share": round(shared_share, 4),
            "single_homed_chains": single_homed,
            "passed": passed,
            "lesson": "Exposure decays with bridge distance, but a short path can still put "
                      "more than half the total value at risk. C5-C6 is a single-point bridge "
                      "edge and C5 an articulation chain.",
        },
    )


if __name__ == "__main__":
    main()
