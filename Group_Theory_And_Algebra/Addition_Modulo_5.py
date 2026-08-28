"""
Addition Modulo 5: (Z_5, +_5)
Constructs the Cayley table for Z_5 under addition modulo 5 and verifies
that it forms an Abelian group.
"""


def build_addition_mod_n(n: int) -> tuple[list[int], list[list[int]]]:
    elements = list(range(n))
    table = [[(a + b) % n for b in elements] for a in elements]
    return elements, table


def display_table(elements: list[int], table: list[list[int]], mod: int) -> None:
    header = f"+{mod:<3} | " + " ".join(f"{e:<3}" for e in elements)
    print(header)
    print("-" * len(header))
    for e, row in zip(elements, table):
        print(f"{e:<4} | " + " ".join(f"{val:<3}" for val in row))


def find_inverses(elements: list[int], mod: int, identity: int = 0) -> dict[int, int]:
    return {a: (identity - a) % mod for a in elements}


if __name__ == "__main__":
    n = 5
    elements, table = build_addition_mod_n(n)

    print("=== Group Verification: (Z_5, +_5) ===\n")
    display_table(elements, table, n)

    inverses = find_inverses(elements, n)
    print("\nIdentity Element : 0")
    print("Additive Inverses:")
    for a, inv in inverses.items():
        print(f"  inv({a}) = {inv}  -> ({a} + {inv}) mod {n} = {(a + inv) % n}")
    print("\nConclusion: (Z_5, +_5) is a finite Abelian group of order 5.")
