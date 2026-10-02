"""
Eulerian Paths/Circuits and Hamiltonian Cycles
Classifies an undirected graph as Eulerian, Semi-Eulerian, or Non-Eulerian
using vertex degrees, and searches for a Hamiltonian Cycle via backtracking.
"""


def classify_eulerian(adj: dict[int, list[int]]) -> str:
    odd_vertices = [v for v, neighbors in adj.items() if len(neighbors) % 2 != 0]
    if len(odd_vertices) == 0:
        return "Eulerian Circuit (all vertices have even degree)"
    if len(odd_vertices) == 2:
        return f"Eulerian Path only (odd-degree vertices: {odd_vertices})"
    return f"Neither Eulerian Path nor Circuit ({len(odd_vertices)} odd-degree vertices)"


def find_hamiltonian_cycle(adj: dict[int, list[int]]) -> list[int] | None:
    vertices = sorted(adj.keys())
    start = vertices[0]
    path = [start]
    visited = {start}

    def backtrack(curr: int) -> bool:
        if len(path) == len(vertices):
            return start in adj[curr]
        for nxt in sorted(adj[curr]):
            if nxt not in visited:
                visited.add(nxt)
                path.append(nxt)
                if backtrack(nxt):
                    return True
                path.pop()
                visited.remove(nxt)
        return False

    if backtrack(start):
        return path + [start]
    return None


if __name__ == "__main__":
    # Undirected graph with 5 vertices (pentagon + one chord)
    graph = {
        0: [1, 4],
        1: [0, 2, 4],
        2: [1, 3],
        3: [2, 4],
        4: [0, 1, 3],
    }

    print("=== Eulerian & Hamiltonian Analysis ===\n")
    print("Adjacency List:")
    for v, nbrs in graph.items():
        print(f"  {v}: {nbrs} (degree = {len(nbrs)})")

    print(f"\nEulerian Classification : {classify_eulerian(graph)}")
    ham_cycle = find_hamiltonian_cycle(graph)
    print(f"Hamiltonian Cycle       : {ham_cycle if ham_cycle else 'None found'}")
