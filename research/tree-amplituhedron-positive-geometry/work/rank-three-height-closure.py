"""Exact quotient-ray certificate on every generic Gr(2,5) base facet.

Run: uv run --with sympy==1.14.0 work/rank-three-height-closure.py
Positive column weights factor out of the ordered coefficient minors.
"""

from itertools import combinations

import sympy as sp

x, y, z = sp.symbols("x y z", positive=True)
exterior = [[int(i == j) for i in range(8)] for j in range(5, 8)]

case = {
    "12": (
        [[1, 1, 1, 1, 1, 0, 0, 0], [0, 0, x, x + y, x + y + z, 0, 0, 0]],
        [[1, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, y, y + z, 0, 0, 0],
         [0, 0, 0, 0, z, 0, 0, 0]] + exterior,
    ),
    "23": (
        [[1, 1, 1, 1, 1, 0, 0, 0], [0, x, x, x + y, x + y + z, 0, 0, 0]],
        [[0, 0, 0, y, y + z, 0, 0, 0],
         [0, 0, 0, 0, z, 0, 0, 0]] + exterior,
    ),
    "34": (
        [[1, 1, 1, 1, 1, 0, 0, 0], [0, x, x + y, x + y, x + y + z, 0, 0, 0]],
        [[0, 0, y, y, y + z, 0, 0, 0],
         [0, 0, 0, 0, z, 0, 0, 0]] + exterior,
    ),
    "45": (
        [[1, 1, 1, 1, 1, 0, 0, 0], [0, x, x + y, x + y + z, x + y + z, 0, 0, 0]],
        [[0, 0, y, y + z, y + z, 0, 0, 0],
         [0, 0, 0, z, z, 0, 0, 0],
         [0, 0, 0, 0, 1, 0, 0, 0]] + exterior,
    ),
    "15": (
        [[0, 1, 1, 1, 0, 0, 0, 0], [-1, 0, x, x + y, 1, 0, 0, 0]],
        [[0, 0, x, x + y, 1, 0, 0, 0],
         [0, 0, 0, y, 1, 0, 0, 0],
         [0, 0, 0, 0, 1, 0, 0, 0]] + exterior,
    ),
}

for name, (base, ray) in case.items():
    selections = (
        [[i for i in range(6) if i != omitted] for omitted in range(6)]
        if len(ray) == 6 else [list(range(5))]
    )
    counts = []
    for selected in selections:
        matrix = sp.Matrix(base + [ray[i] for i in selected])
        nonzero = 0
        for columns in combinations(range(8), 7):
            minor = sp.expand(matrix[:, columns].det())
            if not minor:
                continue
            coefficients = sp.Poly(minor, x, y, z).coeffs()
            assert all(coefficient > 0 for coefficient in coefficients), (
                name, selected, columns, minor
            )
            nonzero += 1
        assert nonzero, (name, selected)
        counts.append(nonzero)
    print(name, {"ray_count": len(ray), "positive_minor_count": counts})
