"""
Principal Disjunctive Normal Form (PDNF) and Conjunctive Normal Form (PCNF)
Constructs PDNF (sum of minterms) and PCNF (product of maxterms) for a
3-variable Boolean expression.
"""

from itertools import product


def evaluate_expression(p: bool, q: bool, r: bool) -> bool:
    # Example expression: (P -> Q) ^ R
    return ((not p) or q) and r


def build_normal_forms(variables: tuple[str, ...]) -> tuple[str, str]:
    minterms = []
    maxterms = []

    print(f"{'P':<4} {'Q':<4} {'R':<4} {'F(P,Q,R)'}")
    print("-" * 22)

    for values in product([False, True], repeat=len(variables)):
        result = evaluate_expression(*values)
        print(f"{int(values[0]):<4} {int(values[1]):<4} {int(values[2]):<4} {int(result)}")

        if result:
            term = " ^ ".join(var if val else f"~{var}" for var, val in zip(variables, values))
            minterms.append(f"({term})")
        else:
            term = " v ".join(f"~{var}" if val else var for var, val in zip(variables, values))
            maxterms.append(f"({term})")

    pdnf = " v ".join(minterms) if minterms else "False"
    pcnf = " ^ ".join(maxterms) if maxterms else "True"
    return pdnf, pcnf


if __name__ == "__main__":
    print("=== PDNF & PCNF Generator for F(P, Q, R) = (P -> Q) ^ R ===\n")
    pdnf, pcnf = build_normal_forms(("P", "Q", "R"))
    print(f"\nPDNF (Minterms):\n  {pdnf}")
    print(f"\nPCNF (Maxterms):\n  {pcnf}")
