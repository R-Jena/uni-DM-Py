"""
Graph Isomorphism Check and Greedy Graph Coloring
Checks isomorphism between two small undirected graphs by searching for an
adjacency-preserving bijection, and computes a valid greedy vertex coloring.
"""

from itertools import permutations


def are_isomorphic(adj1: list[list[int]], adj2: list[list[int]]) -> tuple[bool, tuple[int, ...] | None]:
    n = len(adj1)
    if n != len(adj2):
        return False, None

    deg1 = sorted(sum(row) for row in adj1)
    deg2 = sorted(sum(row) for row in adj2)
    if deg1 != deg2:
        return False, None

    for perm in permutations(range(n)):
        matches = True
        for i in range(n):
            for j in range(n):
                if adj1[i][j] != adj2[perm[i]][perm[j]]:
                    matches = False
                    break
            if not matches:
                break
        if matches:
            return True, perm
    return False, None


def greedy_coloring(adj: list[list[int]]) -> list[int]:
    n = len(adj)
    colors = [-1] * n
    for u in range(n):
        used = {colors[v] for v in range(n) if adj[u][v] == 1 and colors[v] != -1}
        color = 0
        while color in used:
            color += 1
        colors[u] = color
    return colors


if __name__ == "__main__":
    # Two isomorphic 4-cycles (C4) with different vertex orderings
    G1 = [
        [0, 1, 0, 1],
        [1, 0, 1, 0],
        [0, 1, 0, 1],
        [1, 0, 1, 0],
    ]
    G2 = [
        [0, 0, 1, 1],
        [0, 0, 1, 1],
        [1, 1, 0, 0],
        [1, 1, 0, 0],
    ]

    print("=== Graph Isomorphism & Vertex Coloring ===\n")
    iso, mapping = are_isomorphic(G1, G2)
    print(f"Are G1 and G2 isomorphic? {iso}")
    if iso and mapping is not None:
        print(f"  Vertex Bijection (G1 -> G2): { {i: mapping[i] for i in range(len(G1))} }\n")

    colors = greedy_coloring(G1)
    print("Greedy Coloring of G1:")
    for v, c in enumerate(colors):
        print(f"  Vertex {v} -> Color {c}")
    print(f"Chromatic Upper Bound Used: {max(colors) + 1} colors")
