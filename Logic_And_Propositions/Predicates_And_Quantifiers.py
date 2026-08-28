"""
Predicates and Quantifiers
Evaluates universal (forall) and existential (exists) quantifiers
over a finite integer domain.
"""


def universal_quantifier(domain: list[int], predicate) -> bool:
    return all(predicate(x) for x in domain)


def existential_quantifier(domain: list[int], predicate) -> bool:
    return any(predicate(x) for x in domain)


def nested_quantifier_demo(domain: list[int]) -> None:
    # For every x in domain, there exists y in domain such that x + y == 0
    result = all(any(x + y == 0 for y in domain) for x in domain)
    print(f"Nested Quantifier (forall x, exists y: x + y == 0): {result}")


if __name__ == "__main__":
    domain = [-3, -2, -1, 0, 1, 2, 3]
    print(f"Domain D = {domain}\n")

    is_even = lambda x: x % 2 == 0
    square_non_neg = lambda x: x * x >= 0
    greater_than_five = lambda x: x > 5

    print(f"forall x in D, x^2 >= 0       : {universal_quantifier(domain, square_non_neg)}")
    print(f"forall x in D, x is even      : {universal_quantifier(domain, is_even)}")
    print(f"exists x in D, x is even      : {existential_quantifier(domain, is_even)}")
    print(f"exists x in D, x > 5          : {existential_quantifier(domain, greater_than_five)}")
    nested_quantifier_demo(domain)
