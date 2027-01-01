"""Exact finite examples of the two quartic estimates in Section 2."""

from itertools import product
from math import prod


def rotation(a, b, c, d):
    """Classical Euler–Rodrigues matrix in the convention of Mehat (4)."""
    return (
        (a*a + b*b - c*c - d*d, 2*(b*c - a*d), 2*(b*d + a*c)),
        (2*(b*c + a*d), a*a - b*b + c*c - d*d, 2*(c*d - a*b)),
        (2*(b*d - a*c), 2*(c*d + a*b), a*a - b*b - c*c + d*d),
    )


def require(condition, message):
    if not condition:
        raise ValueError(message)


def largest_line_point(weights, h):
    """Choose the largest admissible integer in the theorem's interval."""
    for t in range(h, -h - 1, -1):
        q = (t, 1, 2, 3)
        cells = [x*x for row in rotation(*q) for x in row]
        extended = {p*x for p in weights for x in cells}
        if min(cells) > 0 and len(extended) == 9*len(weights):
            return q
    raise ValueError("No admissible point in the line interval")


def check_prefixes(family, parameters=None):
    weights = {1}
    factors = []
    for step in range(1, 5):
        h = 9 + 72 * len(weights)**2
        q = largest_line_point(weights, h) if family == "line" else parameters[step - 1]
        if family == "grid":
            require(q[0] == 1 and max(map(abs, q[1:])) <= h, "Point outside the grid")
            bound = 1 + 3*h*h
        elif family == "line":
            require(q[1:] == (1, 2, 3) and abs(q[0]) <= h, "Point outside the line interval")
            bound = 14 + h*h
        else:
            raise ValueError("Unknown family")
        matrix = rotation(*q)
        delta = sum(x*x for x in q)
        require(0 < delta <= bound, "Row length exceeds the bound")
        for i, j in product(range(3), repeat=2):
            dot = sum(x*y for x, y in zip(matrix[i], matrix[j]))
            require(dot == (delta**2 if i == j else 0), "Gram identity failed")
        cells = [x*x for row in matrix for x in row]
        require(min(cells) > 0 and max(cells) <= delta**2, "Invalid cell")
        extended = {p*x for p in weights for x in cells}
        factors.append(cells)
        indexed = [prod(choice) for choice in product(*factors)]
        require(len(extended) == 9*len(weights) == 9**step, "Weighted squares collide")
        require(len(indexed) == len(extended) and set(indexed) == extended,
                "Indexed products disagree with the weight update")
        print(f"{family} k={step}  q={q}  delta={delta}  products={len(extended)}")
        weights = extended


if __name__ == "__main__":
    check_prefixes("grid", [(1, 2, 3, 7), (1, 2, 3, 15), (1, 2, 6, 17), (1, 2, 7, 27)])
    check_prefixes("line")
