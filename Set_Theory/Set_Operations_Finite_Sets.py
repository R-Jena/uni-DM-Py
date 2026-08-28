"""
Set Operations on Finite Sets
Demonstrates union, intersection, difference, symmetric difference,
complement, and subset checks.
"""


def display_set_operations(universal: set, a: set, b: set) -> None:
    print(f"Universal Set U        : {sorted(universal)}")
    print(f"Set A                  : {sorted(a)}")
    print(f"Set B                  : {sorted(b)}\n")

    print(f"Union (A U B)          : {sorted(a | b)}")
    print(f"Intersection (A n B)   : {sorted(a & b)}")
    print(f"Difference (A - B)     : {sorted(a - b)}")
    print(f"Difference (B - A)     : {sorted(b - a)}")
    print(f"Symmetric Diff (A ^ B) : {sorted(a ^ b)}")
    print(f"Complement (A')        : {sorted(universal - a)}")
    print(f"Complement (B')        : {sorted(universal - b)}")
    print(f"Is A subset of U?      : {a.issubset(universal)}")
    print(f"Are A and B disjoint?  : {a.isdisjoint(b)}")


if __name__ == "__main__":
    U = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
    A = {1, 2, 3, 4, 5}
    B = {4, 5, 6, 7, 8}

    print("=== Finite Set Operations ===\n")
    display_set_operations(U, A, B)
