"""
Modular Arithmetic, Binary Exponentiation, and Modular Inverses
Implements fast modular exponentiation (a^b mod m) and computes modular
multiplicative inverses using the Extended Euclidean Algorithm.
"""


def mod_pow(base: int, exp: int, mod: int) -> int:
    """Computes (base^exp) % mod in O(log exp) time."""
    result = 1
    base %= mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp //= 2
    return result


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x1, y1 = extended_gcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def mod_inverse(a: int, m: int) -> int | None:
    """Returns x such that (a * x) % m == 1, or None if gcd(a, m) != 1."""
    g, x, _ = extended_gcd(a, m)
    if g != 1:
        return None
    return x % m


if __name__ == "__main__":
    print("=== Modular Arithmetic & Inverses ===\n")

    base, exp, mod = 3, 13, 17
    print(f"Fast Modular Exponentiation: {base}^{exp} mod {mod} = {mod_pow(base, exp, mod)}\n")

    for a, m in [(7, 26), (6, 15), (11, 29)]:
        inv = mod_inverse(a, m)
        if inv is not None:
            print(f"Inverse of {a} mod {m} = {inv}  (Verify: ({a} * {inv}) % {m} = {(a * inv) % m})")
        else:
            print(f"Inverse of {a} mod {m} does not exist (not coprime).")
