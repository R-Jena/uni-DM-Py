"""
Boolean Algebra Laws Verification
Verifies Identity, Null, Idempotent, Complement, Involution, Absorption,
Distributive, and De Morgan's Laws exhaustively over {0, 1}.
"""

from itertools import product


def verify_law(name: str, num_vars: int, lhs_fn, rhs_fn) -> None:
    holds = all(lhs_fn(*vals) == rhs_fn(*vals) for vals in product([False, True], repeat=num_vars))
    print(f"  {name:<42}: {'Verified' if holds else 'Failed'}")


if __name__ == "__main__":
    print("=== Boolean Algebra Laws Verification ===\n")

    # 1-variable laws
    verify_law("Identity Law (A + 0 = A)", 1, lambda a: a or False, lambda a: a)
    verify_law("Identity Law (A . 1 = A)", 1, lambda a: a and True, lambda a: a)
    verify_law("Null Law (A + 1 = 1)", 1, lambda a: a or True, lambda a: True)
    verify_law("Null Law (A . 0 = 0)", 1, lambda a: a and False, lambda a: False)
    verify_law("Idempotent Law (A + A = A)", 1, lambda a: a or a, lambda a: a)
    verify_law("Complement Law (A + A' = 1)", 1, lambda a: a or (not a), lambda a: True)
    verify_law("Involution Law ((A')' = A)", 1, lambda a: not (not a), lambda a: a)

    # 2-variable laws
    verify_law("Absorption Law (A + A.B = A)", 2, lambda a, b: a or (a and b), lambda a, b: a)
    verify_law("De Morgan's Law 1 ((A + B)' = A'.B')", 2, lambda a, b: not (a or b), lambda a, b: (not a) and (not b))
    verify_law("De Morgan's Law 2 ((A . B)' = A'+B')", 2, lambda a, b: not (a and b), lambda a, b: (not a) or (not b))

    # 3-variable laws
    verify_law(
        "Distributive Law (A.(B+C) = A.B + A.C)",
        3,
        lambda a, b, c: a and (b or c),
        lambda a, b, c: (a and b) or (a and c),
    )
    verify_law(
        "Distributive Law (A+(B.C) = (A+B).(A+C))",
        3,
        lambda a, b, c: a or (b and c),
        lambda a, b, c: (a or b) and (a or c),
    )
