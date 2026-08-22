"""
Euclidean Algorithm and Extended Euclidean Algorithm
Computes GCD, LCM, and Bezout coefficients (x, y) such that a*x + b*y = gcd(a, b).
"""


def gcd(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Returns (g, x, y) such that a*x + b*y = g = gcd(a, b)."""
    if b == 0:
        return a, 1, 0
    g, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return g, x, y


if __name__ == "__main__":
    a, b = 240, 46

    g, x, y = extended_gcd(a, b)
    print("=== Euclidean & Extended Euclidean Algorithm ===\n")
    print(f"a = {a}, b = {b}")
    print(f"GCD({a}, {b}) = {gcd(a, b)}")
    print(f"LCM({a}, {b}) = {lcm(a, b)}\n")

    print("Bezout's Identity (a*x + b*y = gcd):")
    print(f"  x = {x}, y = {y}")
    print(f"  Check: {a}*({x}) + {b}*({y}) = {a * x + b * y} == {g}")
