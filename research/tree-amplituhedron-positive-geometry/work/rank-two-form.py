"""Exact pole and first-facet identities for the (2,7,4) candidate.

Run: uv run --with sympy==1.14.0 work/rank-two-form.py [pole|facet|symmetry|all]
These identities do not verify the full recursive positive-geometry axioms.
"""

import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations

import sympy as sp

variable = sp.symbols("a b c d e f g h")
a, b, c, d, e, f, g, h = variable
pair = [(6, 7), (4, 7), (4, 5), (2, 7), (2, 5), (2, 3)]
affine_row = [
    (1, -1, -1),
    (-a, e + 1, a),
    (a * f - b * e, -e - f, -a - b),
    (b * g - c * f, f + g, b + c),
    (c * h - d * g, -g - h, -c - d),
    (0, h, d),
    (0, 0, 1),
]


@lru_cache(None)
def term(i, j):
    normal = sp.det(sp.Matrix([affine_row[i - 1][1:], affine_row[j - 1][1:]]))
    denominator = sp.prod(
        sp.factor(sp.det(sp.Matrix([affine_row[i - 1], affine_row[j - 1], affine_row[t - 1]])))
        for t in range(1, 8)
        if t not in (i, j)
    )
    return sp.factor(normal**4 / denominator)


def monic(polynomial):
    return sp.Poly(polynomial, variable).monic().as_expr()


def physical_factor():
    target = sp.Matrix([[1, 0, a, b, c, d], [0, 1, e, f, g, h]])
    external = sp.eye(6).col_join(sp.Matrix([[-1, 1, -1, 1, -1, 1]]))
    result = {}
    for i, j in combinations(range(7), 2):
        support = sorted({i, (i + 1) % 7, j, (j + 1) % 7})
        if len(support) == 4:
            polynomial = target.col_join(external[support, :]).det()
            result[tuple(t + 1 for t in support)] = monic(polynomial)
    return result


def pole_identity():
    physical = physical_factor()
    print("physical support and affine equation:")
    for support, polynomial in physical.items():
        print(support, polynomial)
    occurrence = {}
    for ij in pair:
        _, denominator = sp.fraction(term(*ij))
        for polynomial, power in sp.factor_list(denominator)[1]:
            occurrence.setdefault(monic(polynomial), []).append((ij, power))
    spurious = 0
    for polynomial, hit in occurrence.items():
        if polynomial in physical.values():
            continue
        spurious += 1
        residue = sp.factor(sp.together(sum(polynomial * term(*ij) for ij, _ in hit)))
        numerator, _ = sp.fraction(residue)
        remainder = sp.Poly(numerator, variable).rem(sp.Poly(polynomial, variable)).as_expr()
        print("spurious:", polynomial, "terms:", hit, "remainder:", sp.factor(remainder), flush=True)
    print("distinct denominator factors:", len(occurrence))
    print("spurious factor count:", spurious)
    print("all individual denominator powers one:", all(power == 1 for hit in occurrence.values() for _, power in hit))


def facet_identity():
    separated = a * h - d * e
    actual = sp.factor(sp.cancel(separated * term(2, 3) / a).subs(h, d * e / a))
    plucker = a * f - b * e
    physical = plucker + a * g + b * g - c * e - c * f
    expected = -1 / (e * (a + d) * (a * g - c * e) * (a - e - 1) * (plucker - a - b) * physical)
    print("separated-facet coefficient:", actual)
    print("separated-facet difference:", sp.cancel(actual - expected), flush=True)

    p, q, r, x, y, z, w = sp.symbols("p q r x y z w")
    substitution = {a: q - p * x, b: r - p * y, c: -p * z, d: -p * w, e: x, f: y, g: z, h: w}
    quotient = sp.Matrix([
        [p, q, r, 0, 0], [0, q, r, 0, 0], [0, 0, 1, 0, 0],
        [0, 0, 0, 1, 0], [0, 0, 0, 0, 1], [p + 1, q - 1, r + 1, -1, 1],
    ])
    point = sp.Matrix([[1, x, y, z, w]])
    consecutive = c * h - d * g
    for ij, simplex in [((6, 7), (1, 2, 3, 4, 5)), ((4, 5), (1, 2, 3, 5, 6)), ((2, 5), (1, 3, 4, 5, 6))]:
        actual = sp.factor(sp.cancel(consecutive * term(*ij)).subs(substitution, simultaneous=True))
        row = [t - 1 for t in simplex]
        determinant = quotient[row, :].det()
        denominator = sp.prod(
            sp.factor(point.col_join(quotient[[t for t in row if t != omit], :]).det())
            for omit in row
        )
        expected = sp.factor(determinant**4 / (p * q * r * denominator))
        print("consecutive term:", ij, "simplex:", simplex, "ratio:", sp.factor(sp.cancel(actual / expected)), flush=True)


def symmetry_identity():
    root = sp.symbols("r0:6")
    vandermonde = sp.prod(root[i] - root[j] for i, j in combinations(range(6), 2))
    identity = sp.expand(sum(
        sp.cancel(vandermonde / sp.prod(root[i] - root[j] for j in range(6) if j != i))
        for i in range(6)
    ))
    print("universal six-root residue numerator:", identity)

    def edge_count(edge):
        count = Counter()
        for i, j in edge:
            count[tuple(sorted((i, j)))] += 1 if i < j else -1
        return count

    shifted = [(i % 7 + 1, j % 7 + 1) for i, j in pair]
    cut = [(i, j) for i in (1, 2, 4, 6) for j in (3, 5, 7)]
    difference = edge_count(pair)
    difference.subtract(edge_count(shifted))
    difference.subtract(edge_count(cut))
    print("cyclic difference equals complete cut:", all(value == 0 for value in difference.values()))
    cyclic = sp.Matrix([
        [1, -1, 1, -1, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0],
    ])
    print("target cyclic matrix determinant:", cyclic.det())


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    action = {"pole": pole_identity, "facet": facet_identity, "symmetry": symmetry_identity}
    if mode == "all":
        for operation in action.values():
            operation()
    elif mode in action:
        action[mode]()
    else:
        raise SystemExit("Expected pole, facet, symmetry, or all")
