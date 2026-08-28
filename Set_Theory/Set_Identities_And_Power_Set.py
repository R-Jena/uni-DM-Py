"""
Set Identities and Power Set Generation
Verifies Distributive and De Morgan's Set Laws and generates the Power Set P(A).
"""

from itertools import combinations


def power_set(s: set) -> list[set]:
    elements = sorted(s)
    result = []
    for r in range(len(elements) + 1):
        for subset in combinations(elements, r):
            result.append(set(subset))
    return result


def verify_identities(u: set, a: set, b: set, c: set) -> None:
    dist_union = (a | (b & c)) == ((a | b) & (a | c))
    dist_inter = (a & (b | c)) == ((a & b) | (a & c))
    demorgan_1 = (u - (a | b)) == ((u - a) & (u - b))
    demorgan_2 = (u - (a & b)) == ((u - a) | (u - b))

    print("--- Set Identities Verification ---")
    print(f"Distributive Law 1 (A U (B n C)) : {dist_union}")
    print(f"Distributive Law 2 (A n (B U C)) : {dist_inter}")
    print(f"De Morgan's Law 1  ((A U B)')    : {demorgan_1}")
    print(f"De Morgan's Law 2  ((A n B)')    : {demorgan_2}\n")


if __name__ == "__main__":
    U = {1, 2, 3, 4, 5, 6}
    A = {1, 2, 3}
    B = {2, 3, 4}
    C = {3, 4, 5}

    verify_identities(U, A, B, C)

    pset = power_set(A)
    print(f"--- Power Set of A = {sorted(A)} ---")
    for idx, subset in enumerate(pset):
        print(f"  {idx + 1}. {sorted(subset)}")
    print(f"\n|P(A)| = {len(pset)} | Expected 2^|A| = {2 ** len(A)}")
