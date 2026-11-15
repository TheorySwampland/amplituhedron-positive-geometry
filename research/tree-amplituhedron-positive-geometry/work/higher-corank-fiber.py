"""Exact corank-two positive fiber-dimension jump.

Run with:
    uv run --with sympy==1.14.0 work/higher-corank-fiber.py

This checks the uniform pair equation and one positive (k,n)=(3,9)
certificate.  It does not enumerate positroids or rerun lower-case catalogs.
"""

from itertools import combinations
from math import comb

import sympy as sp


x, y, z, w, lam = sp.symbols("x y z w lam")
X = sp.Matrix([[x, y], [z, w]])
alpha, beta, gap, sigma = sp.symbols("alpha beta gap sigma", positive=True)

# Uniform adjacent-pair calculation, for arbitrary positive kernel data.
a_left = -alpha * sp.Matrix([1, sigma - gap / 2])
a_right = beta * sp.Matrix([1, sigma + gap / 2])
c_left = alpha * gap / 2 * sp.Matrix([1, sigma])
c_right = beta * gap / 2 * sp.Matrix([1, sigma])
pair_equation = sp.det(sp.Matrix.hstack(c_left + X * a_left, c_right + X * a_right))
uniform_equation = z + (w - x) * sigma - y * sigma**2 - X.det()
assert sp.expand(pair_equation - alpha * beta * gap * uniform_equation) == 0
parabola = sp.Matrix([[lam, 0], [lam**2, lam]])
assert (c_left + parabola * a_left
        - alpha * (gap / 2 - lam) * sp.Matrix([1, sigma + lam])).applyfunc(sp.expand).is_zero_matrix
assert (c_right + parabola * a_right
        - beta * (gap / 2 + lam) * sp.Matrix([1, sigma + lam])).applyfunc(sp.expand).is_zero_matrix

# All-positive external data: eight finite moment-curve rows and one row
# at projective infinity.  The last row also gives the fixed-coloop model.
Z = sp.Matrix([[i**j for j in range(7)] for i in range(1, 9)]
              + [[0, 0, 0, 0, 0, 0, 1]])
external_minors = [Z[list(rows), :].det() for rows in combinations(range(9), 7)]
assert len(external_minors) == 36
assert all(value > 0 for value in external_minors)

weights = [comb(7, i - 1) for i in range(1, 9)]
kernel = sp.Matrix([
    [(-1)**i * weights[i - 1] for i in range(1, 9)] + [0],
    [i * (-1)**i * weights[i - 1] for i in range(1, 9)] + [-5040],
])
assert (kernel * Z).is_zero_matrix
assert kernel.rank() == 2

slopes = [3, 3, 7, 7, 11, 11, 15, 15]
C = sp.Matrix([
    weights + [0],
    [a * t for a, t in zip(weights, slopes)] + [0],
    [0] * 8 + [1],
])
C_perturbed = C.copy()
for index in (2, 3):
    C_perturbed[1, index] = weights[index] * 8

def check_positive_cell(matrix):
    support = []
    for triple in combinations(range(9), 3):
        value = matrix[:, list(triple)].det()
        expected = (triple[-1] == 8 and triple[0] // 2 != triple[1] // 2)
        assert (value > 0) if expected else (value == 0)
        if value:
            support.append(tuple(i + 1 for i in triple))
    return support

bases = check_positive_cell(C)
assert len(bases) == 24
assert check_positive_cell(C_perturbed) == bases

# The source tangent/fiber directions preserve the first-eight-column rank
# precisely when the third row of the 3-by-2 lift variable vanishes.
# On its remaining 2-by-2 variable, the four parallel-pair equations are:
old_slopes = [3, 7, 11, 15]
def normalized_pair_equations(new_slopes):
    return [
        sp.expand(2 * z + old * w - new * (2 * x + old * y) - X.det())
        for old, new in zip(old_slopes, new_slopes)
    ]

equations = normalized_pair_equations(old_slopes)
expected_generators = [y, w - 2 * x, z - x**2]
groebner = sp.groebner(equations, x, y, z, w)
expected_groebner = sp.groebner(expected_generators, x, y, z, w)
assert all(groebner.reduce(g)[1] == 0 for g in expected_generators)
assert all(expected_groebner.reduce(f)[1] == 0 for f in equations)

def tangent_matrix(new_slopes):
    return sp.Matrix([
        [f.diff(variable).subs({x: 0, y: 0, z: 0, w: 0})
         for variable in (x, y, z, w)]
        for f in normalized_pair_equations(new_slopes)
    ])

critical_tangent = tangent_matrix(old_slopes)
ordinary_tangent = tangent_matrix([3, 8, 11, 15])
assert critical_tangent.rank() == 3
assert ordinary_tangent.rank() == 4
ordinary_groebner = sp.groebner(
    normalized_pair_equations([3, 8, 11, 15]), x, y, z, w)
assert all(ordinary_groebner.reduce(variable)[1] == 0
           for variable in (x, y, z, w))

# Exact fixed-target representative of the entire exceptional fiber.
lift = sp.Matrix([[lam, 0], [lam**2, 2 * lam], [0, 0]])
C_curve = C + lift * kernel
assert ((C_curve - C) * Z).is_zero_matrix
for index in range(8):
    sign = (-1)**(index + 1)
    assert sp.expand(C_curve[0, index] - weights[index] * (1 + sign * lam)) == 0
    assert sp.expand(C_curve[1, index]
                     - weights[index] * (1 + sign * lam) * (slopes[index] + lam)) == 0
for value in (sp.Rational(-1, 2), sp.Rational(1, 2)):
    assert check_positive_cell(C_curve.subs(lam, value)) == bases

# A midpoint of two fixed-target positive representatives need not remain
# in the source positroid.  This demonstrates failure of affine convexity.
midpoint = (C_curve.subs(lam, sp.Rational(-1, 2))
            + C_curve.subs(lam, sp.Rational(1, 2))) / 2
midpoint_minor = midpoint[:, [0, 1, 8]].det()
assert midpoint_minor != 0

# Nearby targets omitted by the entire ordinary complex four-pair image.
# The first three pair equations force the same parabola.  On it the last
# pair equation is a nonzero constant for every epsilon != 0.
epsilon = sp.symbols("epsilon")
direction = sp.zeros(3, 9)
direction[1, 6] = 7
direction[1, 7] = -1
missing_lift = C + epsilon * direction + lift * kernel
for pair in ((0, 1), (2, 3), (4, 5)):
    assert sp.expand(missing_lift[:, [*pair, 8]].det()) == 0
missing_residual = sp.expand(missing_lift[:, [6, 7, 8]].det())
assert missing_residual == -14 * epsilon
ambient_positive_source = C - direction
assert all(ambient_positive_source[:, list(triple)].det() >= 0
           for triple in combinations(range(9), 3))
assert (ambient_positive_source * Z).rank() == 3

print({
    "positive_external_seven_minors": len(external_minors),
    "positive_source_bases": len(bases),
    "source_cell_dimension": 8,
    "critical_fiber_ideal": [str(g) for g in expected_generators],
    "critical_local_fiber_dimension": 1,
    "ordinary_local_fiber_dimension": 0,
    "ordinary_full_normalized_fiber": "single point",
    "critical_projection_differential_rank": 7,
    "ordinary_projection_differential_rank": 8,
    "ordinary_tangent_constraint_determinant": int(ordinary_tangent.det()),
    "midpoint_nonbasis_minor_129": str(midpoint_minor),
    "missing_target_residual_789": str(missing_residual),
    "uniform_pair_identity": "passed",
})
