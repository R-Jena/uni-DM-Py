"""
Mathematical Induction Verification
Computationally verifies classic summation and divisibility identities
from base case n = 1 up to a given upper bound N.
"""


def verify_sum_of_naturals(limit: int) -> bool:
    """Verifies 1 + 2 + ... + n == n(n + 1) / 2."""
    running_sum = 0
    for n in range(1, limit + 1):
        running_sum += n
        formula = (n * (n + 1)) // 2
        if running_sum != formula:
            return False
    return True


def verify_sum_of_squares(limit: int) -> bool:
    """Verifies 1^2 + 2^2 + ... + n^2 == n(n + 1)(2n + 1) / 6."""
    running_sum = 0
    for n in range(1, limit + 1):
        running_sum += n * n
        formula = (n * (n + 1) * (2 * n + 1)) // 6
        if running_sum != formula:
            return False
    return True


def verify_divisibility(limit: int) -> bool:
    """Verifies that (n^3 - n) is always divisible by 6 for all n >= 1."""
    return all((n**3 - n) % 6 == 0 for n in range(1, limit + 1))


if __name__ == "__main__":
    N = 100
    print(f"=== Mathematical Induction Verification (n = 1 to {N}) ===\n")
    print(f"Sum of first n naturals [n(n+1)/2]          : {verify_sum_of_naturals(N)}")
    print(f"Sum of squares [n(n+1)(2n+1)/6]             : {verify_sum_of_squares(N)}")
    print(f"Divisibility [6 divides (n^3 - n)]          : {verify_divisibility(N)}")
