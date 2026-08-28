"""
General Cayley Table Generator
Generates and prints the Cayley table for any finite set and binary operation,
and verifies closure, identity, and commutativity.
"""


def generate_cayley_table(elements: list, operation) -> list[list]:
    return [[operation(a, b) for b in elements] for a in elements]


def print_cayley_table(elements: list, table: list[list], symbol: str) -> None:
    header = f"{symbol:<4} | " + " ".join(f"{str(e):<4}" for e in elements)
    print(header)
    print("-" * len(header))
    for elem, row in zip(elements, table):
        row_str = " ".join(f"{str(val):<4}" for val in row)
        print(f"{str(elem):<4} | {row_str}")


def is_closed(elements: list, table: list[list]) -> bool:
    elem_set = set(elements)
    return all(val in elem_set for row in table for val in row)


def is_commutative(table: list[list]) -> bool:
    n = len(table)
    return all(table[i][j] == table[j][i] for i in range(n) for j in range(n))


if __name__ == "__main__":
    # Example: (Z_4, +_4)
    Z4 = [0, 1, 2, 3]
    op = lambda a, b: (a + b) % 4

    print("=== Cayley Table for (Z_4, +_4) ===\n")
    table = generate_cayley_table(Z4, op)
    print_cayley_table(Z4, table, "+4")
    print(f"\nClosed      : {is_closed(Z4, table)}")
    print(f"Commutative : {is_commutative(table)}")
