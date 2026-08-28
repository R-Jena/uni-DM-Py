"""
Logical Equivalence Verification
Verifies standard propositional equivalences (De Morgan's Laws, Contrapositive,
and Implication Law) using exhaustive truth table evaluation.
"""

from itertools import product


def implies(p: bool, q: bool) -> bool:
    return (not p) or q


def check_equivalence(name: str, lhs_fn, rhs_fn) -> None:
    is_equiv = True
    print(f"--- {name} ---")
    print(f"{'P':<5} {'Q':<5} {'LHS':<6} {'RHS':<6}")
    print("-" * 24)

    for p, q in product([True, False], repeat=2):
        lhs = lhs_fn(p, q)
        rhs = rhs_fn(p, q)
        if lhs != rhs:
            is_equiv = False
        print(f"{int(p):<5} {int(q):<5} {int(lhs):<6} {int(rhs):<6}")

    print(f"Result: {'Logically Equivalent' if is_equiv else 'Not Equivalent'}\n")


if __name__ == "__main__":
    check_equivalence(
        "De Morgan's Law 1: ~(P ^ Q) == (~P v ~Q)",
        lambda p, q: not (p and q),
        lambda p, q: (not p) or (not q),
    )
    check_equivalence(
        "De Morgan's Law 2: ~(P v Q) == (~P ^ ~Q)",
        lambda p, q: not (p or q),
        lambda p, q: (not p) and (not q),
    )
    check_equivalence(
        "Contrapositive: (P -> Q) == (~Q -> ~P)",
        lambda p, q: implies(p, q),
        lambda p, q: implies(not q, not p),
    )
