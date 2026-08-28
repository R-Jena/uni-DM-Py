"""
Group Axioms Verification and Subgroup Finder
Checks Closure, Associativity, Identity, Inverse, and Commutativity for a
finite algebraic structure (G, *), and lists all valid subgroups of G.
"""

from itertools import combinations


def check_group_axioms(elements: list, op) -> dict:
    elem_set = set(elements)

    # 1. Closure
    closed = all(op(a, b) in elem_set for a in elements for b in elements)

    # 2. Associativity
    associative = all(
        op(op(a, b), c) == op(a, op(b, c))
        for a in elements
        for b in elements
        for c in elements
    )

    # 3. Identity
    identity = None
    for e in elements:
        if all(op(a, e) == a and op(e, a) == a for a in elements):
            identity = e
            break

    # 4. Inverses
    has_inverses = False
    if identity is not None:
        has_inverses = all(
            any(op(a, b) == identity and op(b, a) == identity for b in elements)
            for a in elements
        )

    # 5. Commutativity (Abelian check)
    commutative = all(op(a, b) == op(b, a) for a in elements for b in elements)

    is_group = closed and associative and (identity is not None) and has_inverses
    return {
        "Closed": closed,
        "Associative": associative,
        "Identity": identity,
        "Inverses": has_inverses,
        "Commutative": commutative,
        "Is_Group": is_group,
        "Is_Abelian": is_group and commutative,
    }


def find_subgroups(elements: list, op) -> list[list]:
    subgroups = []
    n = len(elements)
    for r in range(1, n + 1):
        # By Lagrange's Theorem, subgroup order must divide |G|
        if n % r != 0:
            continue
        for subset in combinations(elements, r):
            sub_list = list(subset)
            if check_group_axioms(sub_list, op)["Is_Group"]:
                subgroups.append(sub_list)
    return subgroups


if __name__ == "__main__":
    # Example: (Z_6, +_6)
    G = [0, 1, 2, 3, 4, 5]
    op = lambda a, b: (a + b) % 6

    print("=== Group Axioms & Subgroups for (Z_6, +_6) ===\n")
    result = check_group_axioms(G, op)
    for key, val in result.items():
        print(f"  {key:<12}: {val}")

    if result["Is_Group"]:
        print("\nAll Subgroups (Lagrange's Theorem verified):")
        for sg in find_subgroups(G, op):
            print(f"  Order {len(sg)}: {sg}")
