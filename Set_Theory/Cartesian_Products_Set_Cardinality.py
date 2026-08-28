"""
Cartesian Products and Set Cardinality
Computes A x B and B x A and verifies |A x B| = |A| * |B|.
"""

from itertools import product


def cartesian_product(a: set, b: set) -> list[tuple]:
    return list(product(sorted(a), sorted(b)))


if __name__ == "__main__":
    A = {1, 2, 3}
    B = {"a", "b"}

    axb = cartesian_product(A, B)
    bxa = cartesian_product(B, A)

    print("=== Cartesian Product & Cardinality ===\n")
    print(f"Set A = {sorted(A)}, |A| = {len(A)}")
    print(f"Set B = {sorted(B)}, |B| = {len(B)}\n")

    print(f"A x B = {axb}")
    print(f"B x A = {bxa}\n")

    print(f"|A x B| = {len(axb)} | Expected (|A| * |B|) = {len(A) * len(B)}")
    print(f"Cardinality identity holds: {len(axb) == len(A) * len(B)}")
    print(f"Is A x B == B x A?        : {set(axb) == set(bxa)}")
