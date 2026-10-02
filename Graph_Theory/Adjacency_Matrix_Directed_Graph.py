"""
Adjacency Matrix of a Directed Graph
Constructs the adjacency matrix for a directed graph and computes the
in-degree and out-degree of each vertex.
"""


def build_directed_adjacency_matrix(vertices: list[str], edges: list[tuple[str, str]]) -> list[list[int]]:
    n = len(vertices)
    index = {v: i for i, v in enumerate(vertices)}
    matrix = [[0] * n for _ in range(n)]

    for u, v in edges:
        matrix[index[u]][index[v]] = 1
    return matrix


def print_matrix(vertices: list[str], matrix: list[list[int]]) -> None:
    header = "    " + " ".join(f"{v:<3}" for v in vertices)
    print(header)
    print("   " + "-" * (len(header) - 3))
    for v, row in zip(vertices, matrix):
        print(f"{v:<2}| " + " ".join(f"{val:<3}" for val in row))


def compute_degrees(vertices: list[str], matrix: list[list[int]]) -> None:
    n = len(vertices)
    print("\nVertex Degrees:")
    for i, v in enumerate(vertices):
        out_deg = sum(matrix[i])
        in_deg = sum(matrix[row][i] for row in range(n))
        print(f"  {v}: in-degree = {in_deg}, out-degree = {out_deg}")


if __name__ == "__main__":
    V = ["A", "B", "C", "D"]
    E = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "B"), ("D", "A")]

    print("=== Directed Graph Adjacency Matrix ===\n")
    adj = build_directed_adjacency_matrix(V, E)
    print_matrix(V, adj)
    compute_degrees(V, adj)
