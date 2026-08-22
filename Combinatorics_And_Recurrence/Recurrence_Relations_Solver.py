"""
Recurrence Relations Solver
Solves linear homogeneous and non-homogeneous recurrence relations
iteratively and compares them with their closed-form solutions.
"""


def solve_fibonacci_iterative(n: int) -> list[int]:
    """a_n = a_(n-1) + a_(n-2), with a_0 = 0, a_1 = 1."""
    if n <= 0:
        return [0]
    seq = [0, 1]
    for _ in range(2, n + 1):
        seq.append(seq[-1] + seq[-2])
    return seq


def solve_linear_recurrence(c1: int, c2: int, a0: int, a1: int, n: int) -> list[int]:
    """Solves a_n = c1 * a_(n-1) + c2 * a_(n-2) up to index n."""
    seq = [a0, a1]
    for _ in range(2, n + 1):
        seq.append(c1 * seq[-1] + c2 * seq[-2])
    return seq


def tower_of_hanoi_moves(n: int) -> int:
    """Recurrence: T(n) = 2 * T(n-1) + 1, T(1) = 1 (Closed form: 2^n - 1)."""
    if n == 1:
        return 1
    return 2 * tower_of_hanoi_moves(n - 1) + 1


if __name__ == "__main__":
    print("=== Recurrence Relations Solver ===\n")

    fib = solve_fibonacci_iterative(10)
    print(f"Fibonacci (a_n = a_(n-1) + a_(n-2)) [0..10]:\n  {fib}\n")

    # Example: a_n = 5*a_(n-1) - 6*a_(n-2), a_0 = 1, a_1 = 4 -> Closed form: 2^n + 3^n - 2^n = ...
    # Actually for a_0 = 2, a_1 = 5 -> Closed form: 2^n + 3^n
    rec = solve_linear_recurrence(c1=5, c2=-6, a0=2, a1=5, n=6)
    closed = [2**i + 3**i for i in range(7)]
    print("Linear Homogeneous: a_n = 5*a_(n-1) - 6*a_(n-2), a_0 = 2, a_1 = 5")
    print(f"  Iterative   : {rec}")
    print(f"  Closed Form : {closed}")
    print(f"  Matches?    : {rec == closed}\n")

    print("Tower of Hanoi Recurrence T(n) = 2*T(n-1) + 1:")
    for disks in range(1, 6):
        rec_val = tower_of_hanoi_moves(disks)
        formula_val = (2**disks) - 1
        print(f"  n = {disks} -> Recursive: {rec_val:<3} | Closed Form (2^n - 1): {formula_val}")
