"""Exact obstruction to covering the nine-point mixed phase by eight-row pieces.

Run with uv run --with sympy==1.14.0 work/rank-three-eight-row-cover.py.
"""

from itertools import combinations

import sympy as sp


z = sp.Matrix([[i**j for j in range(7)] for i in range(1, 10)])
parameters = [1, 2, 3, 3, 4, 5, 6, 6, 6]
source = sp.Matrix([[1] * 9, parameters, [t * t for t in parameters]])
target = source * z
support = [0, 1, 4, 5]
eta = target.col_join(z[support, :]).nullspace()[0]
evaluations = [(z[i, :] * eta)[0] for i in [2, 3, 6, 7, 8]]
assert evaluations == [sp.Rational(216, 7), -sp.Rational(216, 7), -360, -792, 1152]
assert all(source[:, cols].det() >= 0 for cols in combinations(range(9), 3))

s = sp.symbols("s", real=True)
gap_g = z[2, :] + z[3, :]
gap_h = 16 * (1 - s) * z[6, :] + 16 * s * z[7, :] + (5 + 6 * s) * z[8, :]
frame = sp.Matrix.vstack(z[0, :], z[1, :], gap_g, z[4, :], z[5, :], gap_h)
pivots = frame.subs(s, 0).rref()[1]
core = sp.simplify(target[:, pivots] * frame[:, pivots].inv())
assert sp.simplify(core * frame - target) == sp.zeros(3, 7)

denominator = 13 + 22 * s
lower = [sp.Integer(0)]
upper = [sp.Integer(1)]
minor = {}
for cols in combinations(range(6), 3):
    value = sp.factor(core[:, cols].det())
    numerator = sp.factor(denominator * value)
    assert sp.degree(numerator, s) <= 1
    slope = sp.diff(numerator, s)
    constant = numerator.subs(s, 0)
    if slope > 0:
        lower.append(-constant / slope)
    elif slope < 0:
        upper.append(-constant / slope)
    else:
        assert constant > 0
    minor[tuple(i + 1 for i in cols)] = value

feasible = (max(lower), min(upper))
assert feasible == (sp.Rational(41, 90), sp.Rational(49, 90))
assert minor[(3, 4, 5)].subs(s, feasible[0]) == 0
assert minor[(2, 3, 4)].subs(s, feasible[1]) == 0
assert minor[(1, 2, 3)].subs(s, 0) == -sp.Rational(276, 13)
assert minor[(1, 2, 4)].subs(s, 0) == sp.Rational(612, 13)
assert minor[(1, 2, 4)].subs(s, 1) == -sp.Rational(324, 35)
assert minor[(1, 2, 3)].subs(s, 1) == sp.Rational(372, 35)

print("outside evaluations:", evaluations)
print("complete positive fiber interval:", feasible)
print("left endpoint core minor:", minor[(3, 4, 5)])
print("right endpoint core minor:", minor[(2, 3, 4)])
print("eight-row gap pairs (7,9) and (8,9): both excluded by mixed-sign minors")
