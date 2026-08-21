"""
Equivalence Relation Verification using Adjacency Matrix
Checks whether a relation represented as an n x n binary matrix is reflexive,
symmetric, and transitive, and extracts equivalence classes if applicable.
"""


def is_reflexive(matrix: list[list[int]]) -> bool:
    return all(matrix[i][i] == 1 for i in range(len(matrix)))


def is_symmetric(matrix: list[list[int]]) -> bool:
    n = len(matrix)
    return all(matrix[i][j] == matrix[j][i] for i in range(n) for j in range(n))


def is_transitive(matrix: list[list[int]]) -> bool:
    n = len(matrix)
    for i in range(n):
        for j in range(n):
            if matrix[i][j] == 1:
                for k in range(n):
                    if matrix[j][k] == 1 and matrix[i][k] == 0:
                        return False
    return True


def get_equivalence_classes(elements: list, matrix: list[list[int]]) -> dict:
    classes = {}
    for i, elem in enumerate(elements):
        classes[elem] = [elements[j] for j in range(len(elements)) if matrix[i][j] == 1]
    return classes


def print_matrix(matrix: list[list[int]]) -> None:
    for row in matrix:
        print("  ", " ".join(str(val) for val in row))


if __name__ == "__main__":
    elements = [1, 2, 3, 4]
    # Relation: (a - b) is even on {1, 2, 3, 4}
    adj_matrix = [
        [1, 0, 1, 0],
        [0, 1, 0, 1],
        [1, 0, 1, 0],
        [0, 1, 0, 1],
    ]

    print("=== Equivalence Relation via Adjacency Matrix ===\n")
    print(f"Set A = {elements}")
    print("Adjacency Matrix:")
    print_matrix(adj_matrix)

    ref = is_reflexive(adj_matrix)
    sym = is_symmetric(adj_matrix)
    trans = is_transitive(adj_matrix)
    is_equiv = ref and sym and trans

    print(f"\nReflexive  : {ref}")
    print(f"Symmetric  : {sym}")
    print(f"Transitive : {trans}")
    print(f"Equivalence Relation: {is_equiv}")

    if is_equiv:
        print("\nEquivalence Classes:")
        for key, eq_class in get_equivalence_classes(elements, adj_matrix).items():
            print(f"  [{key}] = {eq_class}")
