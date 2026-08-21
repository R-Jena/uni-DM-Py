"""
Function Classification: Injective, Surjective, and Bijective
Tests whether a mapping f: A -> B is one-to-one (injective),
onto (surjective), and one-to-one correspondence (bijective).
"""


def classify_function(domain: set, codomain: set, mapping: dict) -> None:
    if set(mapping.keys()) != domain:
        print("Invalid function: not every domain element is mapped.\n")
        return
    if not set(mapping.values()).issubset(codomain):
        print("Invalid function: mapped value lies outside the codomain.\n")
        return

    image = set(mapping.values())
    is_injective = len(image) == len(domain)
    is_surjective = image == codomain
    is_bijective = is_injective and is_surjective

    print(f"Domain A    : {sorted(domain)}")
    print(f"Codomain B  : {sorted(codomain)}")
    print(f"Mapping f   : {mapping}")
    print(f"Range f(A)  : {sorted(image)}")
    print(f"Injective (One-to-One) : {is_injective}")
    print(f"Surjective (Onto)      : {is_surjective}")
    print(f"Bijective              : {is_bijective}\n")


if __name__ == "__main__":
    print("=== Function Classification ===\n")

    print("--- Case 1: Bijective Function ---")
    classify_function({1, 2, 3}, {"a", "b", "c"}, {1: "a", 2: "b", 3: "c"})

    print("--- Case 2: Injective Only ---")
    classify_function({1, 2}, {"a", "b", "c"}, {1: "a", 2: "b"})

    print("--- Case 3: Surjective Only ---")
    classify_function({1, 2, 3}, {"a", "b"}, {1: "a", 2: "b", 3: "b"})
