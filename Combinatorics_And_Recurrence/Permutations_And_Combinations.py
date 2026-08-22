"""
Permutations and Combinations
Computes nPr, nCr, Pascal's Triangle, and generates sample permutations
and combinations using Python's standard library.
"""

from itertools import permutations, combinations


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Factorial is undefined for negative integers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def nPr(n: int, r: int) -> int:
    if r < 0 or r > n:
        return 0
    return factorial(n) // factorial(n - r)


def nCr(n: int, r: int) -> int:
    if r < 0 or r > n:
        return 0
    return factorial(n) // (factorial(r) * factorial(n - r))


def print_pascals_triangle(rows: int) -> None:
    print(f"--- Pascal's Triangle ({rows} rows) ---")
    for n in range(rows):
        row = [str(nCr(n, r)) for r in range(n + 1)]
        print(" " * (rows - n) + " ".join(row))


if __name__ == "__main__":
    n, r = 5, 3
    items = ["A", "B", "C", "D"]

    print("=== Permutations & Combinations ===\n")
    print(f"n = {n}, r = {r}")
    print(f"P({n}, {r}) = {nPr(n, r)}")
    print(f"C({n}, {r}) = {nCr(n, r)}\n")

    print(f"Sample 2-Permutations of {items}:")
    print(" ", ["".join(p) for p in permutations(items, 2)])

    print(f"\nSample 2-Combinations of {items}:")
    print(" ", ["".join(c) for c in combinations(items, 2)], "\n")

    print_pascals_triangle(6)
