"""
Chinese Remainder Theorem (CRT)
Solves a system of simultaneous linear congruences:
    x ≡ a_i (mod m_i)
where all moduli m_i are pairwise coprime.
"""

from math import gcd


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x1, y1 = extended_gcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def mod_inverse(a: int, m: int) -> int:
    g, x, _ = extended_gcd(a, m)
    if g != 1:
        raise ValueError(f"Modular inverse does not exist for {a} mod {m}.")
    return x % m


def are_pairwise_coprime(moduli: list[int]) -> bool:
    for i in range(len(moduli)):
        for j in range(i + 1, len(moduli)):
            if gcd(moduli[i], moduli[j]) != 1:
                return False
    return True


def solve_crt(remainders: list[int], moduli: list[int]) -> tuple[int, int]:
    if not are_pairwise_coprime(moduli):
        raise ValueError("Moduli must be pairwise coprime for standard CRT.")

    M = 1
    for m in moduli:
        M *= m

    total = 0
    for a_i, m_i in zip(remainders, moduli):
        M_i = M // m_i
        y_i = mod_inverse(M_i, m_i)
        total += a_i * M_i * y_i

    return total % M, M


if __name__ == "__main__":
    # System: x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7)
    remainders = [2, 3, 2]
    moduli = [3, 5, 7]

    print("=== Chinese Remainder Theorem ===\n")
    print("System of Congruences:")
    for r, m in zip(remainders, moduli):
        print(f"  x ≡ {r} (mod {m})")

    solution, M = solve_crt(remainders, moduli)
    print(f"\nUnique Solution: x ≡ {solution} (mod {M})")

    print("\nVerification:")
    for r, m in zip(remainders, moduli):
        print(f"  {solution} % {m} = {solution % m} (Expected {r})")
