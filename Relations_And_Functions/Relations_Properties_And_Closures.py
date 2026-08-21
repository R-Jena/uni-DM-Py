"""
Relation Properties and Closures
Checks reflexive, irreflexive, symmetric, antisymmetric, and transitive properties
of a relation on a finite set, and computes reflexive, symmetric, and transitive
(Warshall's algorithm) closures.
"""


def analyze_properties(elements: set, relation: set[tuple]) -> dict[str, bool]:
    reflexive = all((a, a) in relation for a in elements)
    irreflexive = all((a, a) not in relation for a in elements)
    symmetric = all((b, a) in relation for (a, b) in relation)
    antisymmetric = all((b, a) not in relation or a == b for (a, b) in relation)
    transitive = all(
        (a, c) in relation
        for (a, b) in relation
        for (x, c) in relation
        if b == x
    )
    return {
        "Reflexive": reflexive,
        "Irreflexive": irreflexive,
        "Symmetric": symmetric,
        "Antisymmetric": antisymmetric,
        "Transitive": transitive,
    }


def reflexive_closure(elements: set, relation: set[tuple]) -> set[tuple]:
    return relation | {(a, a) for a in elements}


def symmetric_closure(relation: set[tuple]) -> set[tuple]:
    return relation | {(b, a) for (a, b) in relation}


def transitive_closure_warshall(elements: list, relation: set[tuple]) -> set[tuple]:
    n = len(elements)
    index = {elem: i for i, elem in enumerate(elements)}
    mat = [[0] * n for _ in range(n)]

    for a, b in relation:
        mat[index[a]][index[b]] = 1

    for k in range(n):
        for i in range(n):
            for j in range(n):
                mat[i][j] = mat[i][j] or (mat[i][k] and mat[k][j])

    closure = set()
    for i in range(n):
        for j in range(n):
            if mat[i][j] == 1:
                closure.add((elements[i], elements[j]))
    return closure


if __name__ == "__main__":
    A = {1, 2, 3, 4}
    R = {(1, 2), (2, 3), (3, 4)}

    print("=== Relation Properties & Closures ===\n")
    print(f"Set A = {sorted(A)}")
    print(f"Relation R = {sorted(R)}\n")

    print("--- Properties ---")
    for prop, status in analyze_properties(A, R).items():
        print(f"  {prop:<14}: {status}")

    print("\n--- Closures ---")
    print(f"  Reflexive Closure  : {sorted(reflexive_closure(A, R))}")
    print(f"  Symmetric Closure  : {sorted(symmetric_closure(R))}")
    print(f"  Transitive Closure : {sorted(transitive_closure_warshall(sorted(A), R))}")
