"""
POSET Verification and Hasse Diagram Cover Relations
Verifies if a relation is a Partial Order (reflexive, antisymmetric, transitive),
computes its Hasse diagram edges (transitive reduction), and finds minimal,
maximal, least, and greatest elements.
"""


def is_poset(elements: set, relation: set[tuple]) -> bool:
    reflexive = all((a, a) in relation for a in elements)
    antisymmetric = all((b, a) not in relation or a == b for (a, b) in relation)
    transitive = all(
        (a, c) in relation
        for (a, b) in relation
        for (x, c) in relation
        if b == x
    )
    return reflexive and antisymmetric and transitive


def hasse_edges(elements: set, relation: set[tuple]) -> list[tuple]:
    # Remove self-loops
    strict = {(a, b) for (a, b) in relation if a != b}
    # Keep (a, b) only if no intermediate c exists with (a, c) and (c, b)
    covers = []
    for a, b in sorted(strict):
        has_intermediate = any(
            c != a and c != b and (a, c) in strict and (c, b) in strict
            for c in elements
        )
        if not has_intermediate:
            covers.append((a, b))
    return covers


def extremal_elements(elements: set, relation: set[tuple]) -> dict:
    minimal = [a for a in sorted(elements) if not any(b != a and (b, a) in relation for b in elements)]
    maximal = [a for a in sorted(elements) if not any(b != a and (a, b) in relation for b in elements)]
    least = [a for a in sorted(elements) if all((a, b) in relation for b in elements)]
    greatest = [a for a in sorted(elements) if all((b, a) in relation for b in elements)]
    return {
        "Minimal": minimal,
        "Maximal": maximal,
        "Least": least[0] if least else None,
        "Greatest": greatest[0] if greatest else None,
    }


if __name__ == "__main__":
    # Divisibility relation on divisors of 12
    D12 = {1, 2, 3, 4, 6, 12}
    divides = {(a, b) for a in D12 for b in D12 if b % a == 0}

    print("=== POSET & Hasse Diagram (Divisibility on D12) ===\n")
    print(f"Set D12    : {sorted(D12)}")
    print(f"Is POSET?  : {is_poset(D12, divides)}\n")

    print("Hasse Diagram Cover Edges (a -> b):")
    for a, b in hasse_edges(D12, divides):
        print(f"  {a} -> {b}")

    ext = extremal_elements(D12, divides)
    print("\nExtremal Elements:")
    for key, val in ext.items():
        print(f"  {key:<9}: {val}")
