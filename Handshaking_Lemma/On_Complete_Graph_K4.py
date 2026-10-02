"""
Handshaking Lemma on Complete Graph K4
Constructs the complete graph K4 (where every pair of distinct vertices is
connected), verifies |E| = n(n - 1)/2, and validates the Handshaking Lemma.
"""

from itertools import combinations


def verify_complete_graph(n: int) -> None:
    vertices = [f"V{i}" for i in range(1, n + 1)]
    edges = list(combinations(vertices, 2))

    degrees = {v: 0 for v in vertices}
    for u, v in edges:
        degrees[u] += 1
        degrees[v] += 1

    sum_deg = sum(degrees.values())
    expected_edges = (n * (n - 1)) // 2

    print(f"=== Handshaking Lemma on Complete Graph K_{n} ===\n")
    print(f"Vertices : {vertices}")
    print(f"Edges    : {edges}")
    print(f"|E|      : {len(edges)} (Formula n(n-1)/2 = {expected_edges})\n")

    for v, d in degrees.items():
        print(f"  deg({v}) = {d}")

    print(f"\nSum of Degrees = {sum_deg}")
    print(f"2 * |E|        = {2 * len(edges)}")
    print(f"Handshaking Lemma Holds: {sum_deg == 2 * len(edges)}")


if __name__ == "__main__":
    verify_complete_graph(4)
