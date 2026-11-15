"""Exact double residue of the six-term (2, 7, 4) candidate.

Run with: uv run --with sympy==1.14.0 work/corank-one-residue.py
This computes candidate-form residues, not the complete positive-geometry axioms.
"""

import sympy as sp

a, b, c, d, e, f, g, h = sp.symbols("a b c d e f g h")
affine_row = [
    (1, -1, -1),
    (-a, e + 1, a),
    (a * f - b * e, -e - f, -a - b),
    (b * g - c * f, f + g, b + c),
    (c * h - d * g, -g - h, -c - d),
    (0, h, d),
    (0, 0, 1),
]
facet = c * h - d * g
pair = [(6, 7), (4, 7), (4, 5), (2, 7), (2, 5), (2, 3)]
contribution = []

for i, j in pair:
    normal = sp.det(sp.Matrix([affine_row[i - 1][1:], affine_row[j - 1][1:]]))
    denominator = sp.prod(
        sp.factor(sp.det(sp.Matrix([affine_row[i - 1], affine_row[j - 1], affine_row[r - 1]])))
        for r in range(1, 8)
        if r not in (i, j)
    )
    first = sp.factor(sp.cancel(facet * normal**4 / denominator).subs(d, c * h / g))
    # The normal-last residue convention contributes the coordinate Jacobian -1/g.
    second = sp.factor(sp.cancel(-h * first / g).subs(h, 0))
    print((i, j), second, flush=True)
    contribution.append(second)

total = sp.factor(sp.together(sum(contribution)))
expected = 1 / (a * (a * f - b * e) * (b * g - c * f) * g)
print("total:", total)
print("difference from Gr(2,5) coefficient:", sp.factor(sp.together(total - expected)))
