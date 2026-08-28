"""
Boolean Expression Evaluator
Evaluates Boolean expressions using AND (*), OR (+), and NOT (~)
and displays the complete truth table.
"""

from itertools import product


def evaluate_boolean_function(a: int, b: int, c: int) -> int:
    """Example Boolean Function: F(A, B, C) = (A * B) + (~A * C)"""
    return int((a and b) or ((not a) and c))


def print_boolean_truth_table() -> None:
    print("Function: F(A, B, C) = (A . B) + (A' . C)\n")
    print(f"{'A':<4} {'B':<4} {'C':<4} {'A.B':<5} {'A\'.C':<6} {'F(A,B,C)'}")
    print("-" * 34)

    for a, b, c in product([0, 1], repeat=3):
        term1 = int(bool(a and b))
        term2 = int(bool((not a) and c))
        res = evaluate_boolean_function(a, b, c)
        print(f"{a:<4} {b:<4} {c:<4} {term1:<5} {term2:<6} {res}")


if __name__ == "__main__":
    print("=== Boolean Expression Evaluator ===\n")
    print_boolean_truth_table()
