"""
Incidence Matrix of an Undirected Graph
Constructs the |V| x |E| incidence matrix where entry (v, e) is 1 if
vertex v is incident to edge e (or 2 for a self-loop), and 0 otherwise.
"""


def build_incidence_matrix(vertices: list[str], edges: list[tuple[str, str]]) -> list[list[int]]:
    index = {v: i for i, v in enumerate(vertices)}
    matrix = [[0] * len(edges) for _ in range(len(vertices))]

    for edge_idx, (u, v) in enumerate(edges):
        if u == v:
            matrix[index[u]][edge_idx] = 2
        else:
            matrix[index[u]][edge_idx] = 1
            matrix[index[v]][edge_idx] = 1
    return matrix


def print_incidence_matrix(vertices: list[str], edges: list[tuple[str, str]], matrix: list[list[int]]) -> None:
    edge_labels = [f"e{i + 1}" for i in range(len(edges))]
    header = "    " + " ".join(f"{lbl:<3}" for lbl in edge_labels)
    print(header)
    print("   " + "-" * (len(header) - 3))
    for v, row in zip(vertices, matrix):
        print(f"{v:<2}| " + " ".join(f"{val:<3}" for val in row))


if __name__ == "__main__":
    V = ["A", "B", "C", "D"]
    E = [("A", "B"), ("A", "C"), ("B", "C"), ("B", "D"), ("C", "D")]

    print("=== Undirected Graph Incidence Matrix ===\n")
    print("Edges:", ", ".join(f"e{i+1}={e}" for i, e in enumerate(E)), "\n")

    inc = build_incidence_matrix(V, E)
    print_incidence_matrix(V, E, inc)

    print("\nColumn Sums (each must be 2):", [sum(inc[r][c] for r in range(len(V))) for c in range(len(E))])
    print("Row Sums (vertex degrees)    :", {v: sum(row) for v, row in zip(V, inc)})
