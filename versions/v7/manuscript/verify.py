"""Check four quaternion prefixes and a mixed-order Cayley example."""

from fractions import Fraction
from itertools import combinations, product
from math import prod
from random import Random


def factor(parameter):
    u, v, w, z = 1, parameter, parameter**2, parameter**4
    return (
        (u*u+v*v-w*w-z*z, 2*(v*w-u*z), 2*(v*z+u*w)),
        (2*(v*w+u*z), u*u-v*v+w*w-z*z, 2*(w*z-u*v)),
        (2*(v*z-u*w), 2*(w*z+u*v), u*u-v*v-w*w+z*z),
    )


def squares(matrix):
    return tuple(entry**2 for row in matrix for entry in row)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def cayley(skew):
    order = len(skew)
    augmented = [[Fraction(int(row == col) + skew[row][col]) for col in range(order)]
                 + [Fraction(int(row == col)) for col in range(order)] for row in range(order)]
    determinant = Fraction(1)
    for col in range(order):
        pivot_row = next(row for row in range(col, order) if augmented[row][col])
        if pivot_row != col:
            augmented[pivot_row], augmented[col] = augmented[col], augmented[pivot_row]
            determinant = -determinant
        pivot = augmented[col][col]
        determinant *= pivot
        augmented[col] = [value / pivot for value in augmented[col]]
        for row in range(order):
            if row != col:
                scale = augmented[row][col]
                augmented[row] = [value - scale * pivot_value for value, pivot_value
                                  in zip(augmented[row], augmented[col])]
    numerator = [[determinant * (2 * augmented[row][order + col] - int(row == col))
                  for col in range(order)] for row in range(order)]
    check(determinant > 0 and determinant.denominator == 1 and
          all(value.denominator == 1 for row in numerator for value in row),
          'Expected positive integer determinant and integer numerator')
    return int(determinant), [[int(value) for value in row] for row in numerator]


def check_mixed_orders():
    rng = Random(92)
    weights = {1}
    entries_by_factor = []
    orders = []
    for order in (4, 5, 6):
        size = order**2
        bound = 2 * size + 2 * size * (size - 1) * len(weights)**2
        for _ in range(200):
            skew = [[0] * order for _ in range(order)]
            for row, col in combinations(range(order), 2):
                skew[row][col] = rng.randrange(51)
                skew[col][row] = -skew[row][col]
            delta, matrix = cayley(skew)
            entries = squares(matrix)
            extended = {weight * entry for weight in weights for entry in entries}
            if 0 not in extended and len(extended) == size * len(weights):
                break
        else:
            raise ValueError('No witness in the finite mixed-order example')
        for row, col in product(range(order), repeat=2):
            dot = sum(left * right for left, right in zip(matrix[row], matrix[col]))
            check(dot == (delta**2 if row == col else 0), 'Orthogonality identity failed')
        check(max(abs(value) for row in matrix for value in row) <= delta,
              'Entry height exceeded determinant')
        check(delta**2 <= (1 + (order - 1) * bound**2)**order, 'Height bound failed')
        entries_by_factor.append(entries)
        orders.append(order)
        indexed = [prod(choice) for choice in product(*entries_by_factor)]
        check(len(indexed) == len(set(indexed)) == prod(orders)**2 and set(indexed) == extended,
              'Mixed-order indexed product count failed')
        weights = extended
        print(f'orders={tuple(orders)}: {len(indexed)} positive distinct products; '
              f'new determinant={delta}')


def main():
    products = {1}
    parameters = []
    all_squares = []
    for length in range(1, 5):
        last = 2 + 288*len(products)**2
        for parameter in range(2, last + 1):
            matrix = factor(parameter)
            entries = squares(matrix)
            extended = {old * entry for old in products for entry in entries}
            if 0 not in extended and len(extended) == 9*len(products):
                break
        else:
            raise ValueError('No admissible parameter in the stated interval')
        gamma = (1 + parameter**2 + parameter**4 + parameter**8)**2
        for i, j in product(range(3), repeat=2):
            dot = sum(left * right for left, right in zip(matrix[i], matrix[j]))
            check(dot == (gamma if i == j else 0), 'Orthogonality identity failed')
        products = extended
        parameters.append(parameter)
        all_squares.append(entries)
        indexed = [prod(choice) for choice in product(*all_squares)]
        check(len(indexed) == len(set(indexed)) == 9**length,
              'Collision in the indexed product list')
        check(set(indexed) == products and min(indexed) > 0,
              'Expected exactly the positive indexed products')
        print(f'k={length}: t={parameters}; {len(indexed)} positive distinct products; '
              f'new factor constant={gamma}')
    check_mixed_orders()


if __name__ == '__main__':
    main()
