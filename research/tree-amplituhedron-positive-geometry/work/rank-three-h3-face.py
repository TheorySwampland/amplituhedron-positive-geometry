"""Exact generic fiber dimensions of the nine H3 horizontal faces.

Run with uv run --with sympy==1.14.0 work/rank-three-h3-face.py.
"""

from itertools import combinations

import sympy as sp


base = sp.Matrix([[1, 1, 1, 1, 1, 1, 1, 0], [0, 0, 0, 1, 2, 2, 2, 0]])
rays = [
    sp.Matrix([row])
    for row in (
        [1, 0, 0, 0, 0, 0, 0, 0],
        [1, 1, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0, 1, 1, 0],
        [0, 0, 0, 0, 0, 0, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 1],
    )
]
kernel = (-1, 1, -1, 1, -1, 1, -1, 1)

for omitted in combinations(range(6), 2):
    if sum(omitted) % 2 != 1:
        continue
    height = sum((rays[i] for i in range(6) if i not in omitted), sp.zeros(1, 8))
    source = base.col_join(height)
    equations = []
    for columns in combinations(range(8), 3):
        minor = source[:, columns]
        assert minor.det() >= 0
        if minor.det():
            continue
        row = []
        for index in range(3):
            varied = minor.copy()
            varied[index, :] = sp.Matrix([[kernel[i] for i in columns]])
            row.append(varied.det())
        equations.append(row)
    dimension = 3 - sp.Matrix(equations).rank()
    assert dimension == 0
    print(tuple(i + 1 for i in omitted), "fiber", dimension)
