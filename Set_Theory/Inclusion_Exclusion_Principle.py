"""
Principle of Inclusion-Exclusion
Verifies the inclusion-exclusion formula for 2 sets and 3 sets.
"""


def inclusion_exclusion_two(a: set, b: set) -> None:
    lhs = len(a | b)
    rhs = len(a) + len(b) - len(a & b)

    print("--- Two-Set Inclusion-Exclusion ---")
    print(f"|A U B| = {lhs}")
    print(f"|A| + |B| - |A n B| = {len(a)} + {len(b)} - {len(a & b)} = {rhs}")
    print(f"Verified: {lhs == rhs}\n")


def inclusion_exclusion_three(a: set, b: set, c: set) -> None:
    lhs = len(a | b | c)
    rhs = (
        len(a) + len(b) + len(c)
        - len(a & b) - len(b & c) - len(a & c)
        + len(a & b & c)
    )

    print("--- Three-Set Inclusion-Exclusion ---")
    print(f"|A U B U C| = {lhs}")
    print(
        f"|A|+|B|+|C| - |AnB|-|BnC|-|AnC| + |AnBnC| = "
        f"{len(a)}+{len(b)}+{len(c)} - {len(a & b)}-{len(b & c)}-{len(a & c)} + {len(a & b & c)} = {rhs}"
    )
    print(f"Verified: {lhs == rhs}")


if __name__ == "__main__":
    # Example: Students enrolled in Python (A), C++ (B), and Go (C)
    A = {"R1", "R2", "R3", "R4", "R5"}
    B = {"R3", "R4", "R6", "R7"}
    C = {"R4", "R5", "R7", "R8", "R9"}

    inclusion_exclusion_two(A, B)
    inclusion_exclusion_three(A, B, C)
