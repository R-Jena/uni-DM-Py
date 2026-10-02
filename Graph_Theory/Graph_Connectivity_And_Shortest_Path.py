"""
Graph Connectivity (BFS/DFS) and Shortest Path (Dijkstra's Algorithm)
Finds connected components of an undirected graph and computes shortest paths
from a source vertex in a weighted graph using Dijkstra's algorithm.
"""

import heapq
from collections import deque


def connected_components(adj: dict[str, list[str]]) -> list[list[str]]:
    visited = set()
    components = []

    for node in sorted(adj.keys()):
        if node in visited:
            continue
        comp = []
        queue = deque([node])
        visited.add(node)
        while queue:
            u = queue.popleft()
            comp.append(u)
            for v in adj[u]:
                if v not in visited:
                    visited.add(v)
                    queue.append(v)
        components.append(sorted(comp))
    return components


def dijkstra(weighted_adj: dict[str, list[tuple[str, int]]], source: str) -> dict[str, int]:
    dist = {node: float("inf") for node in weighted_adj}
    dist[source] = 0
    pq = [(0, source)]

    while pq:
        curr_d, u = heapq.heappop(pq)
        if curr_d > dist[u]:
            continue
        for v, weight in weighted_adj[u]:
            if curr_d + weight < dist[v]:
                dist[v] = curr_d + weight
                heapq.heappush(pq, (dist[v], v))
    return dist


if __name__ == "__main__":
    print("=== Graph Connectivity & Shortest Path ===\n")

    unweighted = {
        "A": ["B", "C"],
        "B": ["A", "C"],
        "C": ["A", "B"],
        "D": ["E"],
        "E": ["D"],
    }
    comps = connected_components(unweighted)
    print(f"Connected Components ({len(comps)}): {comps}")
    print(f"Is Graph Connected? {len(comps) == 1}\n")

    weighted = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 1), ("D", 5)],
        "C": [("B", 1), ("D", 8), ("E", 10)],
        "D": [("E", 2)],
        "E": [],
    }
    distances = dijkstra(weighted, "A")
    print("Dijkstra Shortest Distances from 'A':")
    for node, d in sorted(distances.items()):
        print(f"  A -> {node} : {d}")
