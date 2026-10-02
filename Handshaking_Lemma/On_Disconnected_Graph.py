"""
Handshaking Lemma on a Disconnected Graph
Demonstrates that the Handshaking Lemma holds globally across a disconnected
graph as well as individually within each connected component.
"""


def analyze_component(name: str, vertices: list[str], edges: list[tuple[str, str]]) -> tuple[int, int]:
    degrees = {v: 0 for v in vertices}
    for u, v in edges:
        degrees[u] += 1
        degrees[v] += 1

    sum_deg = sum(degrees.values())
    print(f"--- {name} ---")
    print(f"  Vertices : {vertices}")
    print(f"  Edges    : {edges}")
    print(f"  Degrees  : {degrees}")
    print(f"  Sum(deg) = {sum_deg} | 2 * |E| = {2 * len(edges)} | Holds: {sum_deg == 2 * len(edges)}\n")
    return sum_deg, len(edges)


if __name__ == "__main__":
    print("=== Handshaking Lemma on a Disconnected Graph ===\n")

    # Component 1: Triangle (C3)
    c1_deg, c1_edges = analyze_component("Component 1", ["A", "B", "C"], [("A", "B"), ("B", "C"), ("C", "A")])

    # Component 2: Single Edge (K2)
    c2_deg, c2_edges = analyze_component("Component 2", ["D", "E"], [("D", "E")])

    # Component 3: Isolated Vertex (K1)
    c3_deg, c3_edges = analyze_component("Component 3 (Isolated)", ["F"], [])

    total_deg = c1_deg + c2_deg + c3_deg
    total_edges = c1_edges + c2_edges + c3_edges

    print("=== Global Disconnected Graph Summary ===")
    print(f"Total Sum of Degrees : {total_deg}")
    print(f"2 * Total |E|        : {2 * total_edges}")
    print(f"Global Lemma Holds   : {total_deg == 2 * total_edges}")
