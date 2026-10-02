"""
Adjacency Matrix of a Bipartite Graph
Constructs the adjacency matrix of an undirected graph and verifies
bipartiteness using BFS 2-coloring.
"""

from collections import deque


def build_undirected_matrix(vertices: list[str], edges: list[tuple[str, str]]) -> list[list[int]]:
    n = len(vertices)
    index = {v: i for i, v in enumerate(vertices)}
    matrix = [[0] * n for _ in range(n)]

    for u, v in edges:
        matrix[index[u]][index[v]] = 1
        matrix[index[v]][index[u]] = 1
    return matrix


def check_bipartite(matrix: list[list[int]]) -> tuple[bool, list[int]]:
    n = len(matrix)
    color = [-1] * n

    for start in range(n):
        if color[start] != -1:
            continue
        color[start] = 0
        queue = deque([start])

        while queue:
            u = queue.popleft()
            for v in range(n):
                if matrix[u][v] == 1:
                    if color[v] == -1:
                        color[v] = 1 - color[u]
                        queue.append(v)
                    elif color[v] == color[u]:
                        return False, color
    return True, color


if __name__ == "__main__":
    # Complete bipartite graph K_{2,3}
    V = ["U1", "U2", "V1", "V2", "V3"]
    E = [("U1", "V1"), ("U1", "V2"), ("U1", "V3"), ("U2", "V1"), ("U2", "V2"), ("U2", "V3")]

    print("=== Bipartite Graph Adjacency Matrix (K_2,3) ===\n")
    adj = build_undirected_matrix(V, E)

    print("     " + " ".join(f"{v:<3}" for v in V))
    for v, row in zip(V, adj):
        print(f"{v:<3}| " + " ".join(f"{val:<3}" for val in row))

    is_bip, colors = check_bipartite(adj)
    print(f"\nIs Bipartite? {is_bip}")
    if is_bip:
        part_a = [V[i] for i, c in enumerate(colors) if c == 0]
        part_b = [V[i] for i, c in enumerate(colors) if c == 1]
        print(f"  Partition 1: {part_a}")
        print(f"  Partition 2: {part_b}")
