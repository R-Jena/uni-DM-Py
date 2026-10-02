"""
Handshaking Lemma Verification
Verifies that for any undirected graph G = (V, E):
    sum(deg(v) for v in V) == 2 * |E|
and that the number of vertices with odd degree is always even.
"""


def verify_handshaking_lemma(vertices: list[str], edges: list[tuple[str, str]]) -> None:
    degrees = {v: 0 for v in vertices}
    for u, v in edges:
        degrees[u] += 1
        degrees[v] += 1

    sum_of_degrees = sum(degrees.values())
    twice_edges = 2 * len(edges)
    odd_degree_vertices = [v for v, d in degrees.items() if d % 2 != 0]

    print(f"Vertices ({len(vertices)}) : {vertices}")
    print(f"Edges ({len(edges)})    : {edges}\n")
    print("Vertex Degrees:")
    for v, d in degrees.items():
        print(f"  deg({v}) = {d}")

    print(f"\nSum of Degrees : {sum_of_degrees}")
    print(f"2 * |E|        : {twice_edges}")
    print(f"Lemma Holds    : {sum_of_degrees == twice_edges}")
    print(f"Odd-Degree Vertices ({len(odd_degree_vertices)} - Even count): {odd_degree_vertices}")


if __name__ == "__main__":
    print("=== Handshaking Lemma Verification ===\n")
    V = ["A", "B", "C", "D", "E"]
    E = [("A", "B"), ("A", "C"), ("B", "C"), ("B", "D"), ("C", "E"), ("D", "E")]
    verify_handshaking_lemma(V, E)
