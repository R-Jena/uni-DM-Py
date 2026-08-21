"""
Lattice Verification, LUB (Join), and GLB (Meet)
Checks whether a finite POSET forms a lattice by verifying that every pair
of elements has a unique Least Upper Bound (LUB) and Greatest Lower Bound (GLB).
"""


def get_lub(a, b, elements: set, relation: set[tuple]):
    upper_bounds = [u for u in elements if (a, u) in relation and (b, u) in relation]
    least_ubs = [u for u in upper_bounds if all((u, other) in relation for other in upper_bounds)]
    return least_ubs[0] if len(least_ubs) == 1 else None


def get_glb(a, b, elements: set, relation: set[tuple]):
    lower_bounds = [l for l in elements if (l, a) in relation and (l, b) in relation]
    greatest_lbs = [l for l in lower_bounds if all((other, l) in relation for other in lower_bounds)]
    return greatest_lbs[0] if len(greatest_lbs) == 1 else None


def check_lattice(elements: set, relation: set[tuple]) -> bool:
    elems = sorted(elements)
    for i, a in enumerate(elems):
        for b in elems[i:]:
            lub = get_lub(a, b, elements, relation)
            glb = get_glb(a, b, elements, relation)
            if lub is None or glb is None:
                print(f"  Pair ({a}, {b}) fails -> LUB: {lub}, GLB: {glb}")
                return False
    return True


if __name__ == "__main__":
    # Example 1: Divisors of 12 under divisibility (forms a Lattice)
    D12 = {1, 2, 3, 4, 6, 12}
    R1 = {(a, b) for a in D12 for b in D12 if b % a == 0}

    print("=== Lattice Verification ===\n")
    print(f"POSET 1: Divisors of 12 = {sorted(D12)}")
    print(f"  LUB(4, 6) = {get_lub(4, 6, D12, R1)} | GLB(4, 6) = {get_glb(4, 6, D12, R1)}")
    print(f"  Is Lattice? {check_lattice(D12, R1)}\n")

    # Example 2: {1, 2, 3, 4, 5} under divisibility (not a Lattice: 4 and 5 have no LUB)
    S = {1, 2, 3, 4, 5}
    R2 = {(a, b) for a in S for b in S if b % a == 0}

    print(f"POSET 2: Set {sorted(S)} under divisibility")
    print(f"  Is Lattice? {check_lattice(S, R2)}")
