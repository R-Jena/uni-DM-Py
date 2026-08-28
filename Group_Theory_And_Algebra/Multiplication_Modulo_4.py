"""
Multiplication Modulo 4: (Z_4, *_4) and (Z_4*, *_4)
Constructs the Cayley table for multiplication modulo 4 and checks
whether every element has a multiplicative inverse.
"""


def build_mult_mod_n(elements: list[int], mod: int) -> list[list[int]]:
    return [[(a * b) % mod for b in elements] for a in elements]


def display_table(elements: list[int], table: list[list[int]], mod: int) -> None:
    header = f"*{mod:<3} | " + " ".join(f"{e:<3}" for e in elements)
    print(header)
    print("-" * len(header))
    for e, row in zip(elements, table):
        print(f"{e:<4} | " + " ".join(f"{val:<3}" for val in row))


def check_inverses(elements: list[int], mod: int, identity: int = 1) -> dict[int, int | None]:
    inverses = {}
    for a in elements:
        inv = next((b for b in elements if (a * b) % mod == identity), None)
        inverses[a] = inv
    return inverses


if __name__ == "__main__":
    mod = 4
    Z4 = [0, 1, 2, 3]
    table = build_mult_mod_n(Z4, mod)

    print("=== Multiplication Modulo 4: (Z_4, *_4) ===\n")
    display_table(Z4, table, mod)

    inverses = check_inverses(Z4, mod)
    print("\nIdentity Element : 1")
    print("Multiplicative Inverses in Z_4:")
    for a, inv in inverses.items():
        status = str(inv) if inv is not None else "Does not exist"
        print(f"  inv({a}) = {status}")

    is_group = all(inv is not None for inv in inverses.values())
    print(f"\nIs (Z_4, *_4) a Group? {is_group}")
    print("Note: Only coprime elements Z_4* = {1, 3} form a multiplicative group.")
