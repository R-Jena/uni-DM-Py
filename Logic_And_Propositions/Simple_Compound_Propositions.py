"""
Simple and Compound Propositions
Evaluates negation, conjunction, disjunction, implication, and biconditional
for all truth value combinations of two propositions P and Q.
"""

from itertools import product


def implies(p: bool, q: bool) -> bool:
    return (not p) or q


def biconditional(p: bool, q: bool) -> bool:
    return p == q


def print_truth_table() -> None:
    header = f"{'P':<6} {'Q':<6} {'~P':<6} {'P^Q':<6} {'PvQ':<6} {'P->Q':<6} {'P<->Q':<6}"
    print(header)
    print("-" * len(header))

    for p, q in product([True, False], repeat=2):
        row = [p, q, not p, p and q, p or q, implies(p, q), biconditional(p, q)]
        formatted = " ".join(f"{'T' if val else 'F':<6}" for val in row)
        print(formatted)


if __name__ == "__main__":
    print("=== Truth Table: Simple & Compound Propositions ===\n")
    print_truth_table()
