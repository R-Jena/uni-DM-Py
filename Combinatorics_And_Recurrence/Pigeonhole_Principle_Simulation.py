"""
Pigeonhole Principle and Generalized Pigeonhole Principle
Demonstrates the basic and generalized pigeonhole principles using
deterministic allocation and birthday-collision simulations.
"""

import math


def generalized_pigeonhole_min(pigeons: int, holes: int) -> int:
    """Returns the guaranteed minimum number of pigeons in at least one hole: ceil(N / K)."""
    if holes <= 0:
        raise ValueError("Number of holes must be positive.")
    return math.ceil(pigeons / holes)


def distribute_pigeons(pigeons: int, holes: int) -> list[list[int]]:
    buckets = [[] for _ in range(holes)]
    for p in range(1, pigeons + 1):
        buckets[(p - 1) % holes].append(p)
    return buckets


if __name__ == "__main__":
    print("=== Pigeonhole Principle Demonstration ===\n")

    # Basic Pigeonhole Principle: N > K guarantees at least one collision
    n_pigeons, n_holes = 10, 9
    buckets = distribute_pigeons(n_pigeons, n_holes)
    max_in_hole = max(len(b) for b in buckets)

    print(f"Basic Case: {n_pigeons} pigeons into {n_holes} holes")
    print(f"  Guaranteed minimum in at least one hole : {generalized_pigeonhole_min(n_pigeons, n_holes)}")
    print(f"  Actual maximum in a hole                : {max_in_hole}")
    print(f"  Collision occurred?                     : {max_in_hole >= 2}\n")

    # Generalized Pigeonhole Principle: 100 people across 12 birth months
    people, months = 100, 12
    min_shared = generalized_pigeonhole_min(people, months)
    print(f"Generalized Case: {people} people across {months} months")
    print(f"  At least {min_shared} people must share the same birth month (ceil({people}/{months}) = {min_shared}).")
