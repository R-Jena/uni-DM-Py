"""
Function Composition and Inverse
Computes composite functions (g o f)(x) and (f o g)(x) and derives
the inverse mapping f^(-1) for bijective functions.
"""


def compose(g: dict, f: dict) -> dict:
    """Computes (g o f)(x) = g(f(x)) for all x in domain of f."""
    result = {}
    for x, fx in f.items():
        if fx not in g:
            raise ValueError(f"f({x}) = {fx} is not in the domain of g.")
        result[x] = g[fx]
    return result


def inverse_function(f: dict, codomain: set) -> dict | None:
    """Returns f^(-1) if f is bijective, otherwise None."""
    if len(set(f.values())) != len(f) or set(f.values()) != codomain:
        return None
    return {v: k for k, v in f.items()}


if __name__ == "__main__":
    A = {1, 2, 3}
    B = {10, 20, 30}
    C = {100, 200, 300}

    f = {1: 10, 2: 20, 3: 30}       # f: A -> B
    g = {10: 200, 20: 300, 30: 100}  # g: B -> C

    print("=== Function Composition & Inverse ===\n")
    print(f"f (A -> B) = {f}")
    print(f"g (B -> C) = {g}\n")

    gof = compose(g, f)
    print(f"Composition (g o f) : {gof}")

    f_inv = inverse_function(f, B)
    g_inv = inverse_function(g, C)
    print(f"Inverse f^(-1)      : {f_inv}")
    print(f"Inverse g^(-1)      : {g_inv}")

    if f_inv is not None:
        identity = compose(f_inv, f)
        print(f"Verification (f^-1 o f) == Identity: {identity}")
