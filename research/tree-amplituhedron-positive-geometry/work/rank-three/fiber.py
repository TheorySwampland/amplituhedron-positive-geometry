"""Illustrate the rank-three fiber theorem by exact source calculations.

Run: uv run --with sympy==1.14.0 python fiber.py
The theorem is proved in ../rank-three-fiber.md; this is not an enumeration.
"""
from itertools import combinations
import json
from pathlib import Path

from sympy import Matrix

N = 8
A = [(-1) ** (N - (j + 1)) for j in range(N)]


def analyze(name, columns):
    c = Matrix.hstack(*(Matrix(v) for v in columns))
    assert c.rank() == 3
    bases, nonbases, fiber_rows = [], [], []
    for subset in combinations(range(N), 3):
        vectors = [c[:, j] for j in subset]
        value = Matrix.hstack(*vectors).det()
        assert value >= 0, (name, subset, value)
        if value:
            bases.append(subset)
            continue
        nonbases.append(subset)
        row = []
        for coordinate in range(3):
            unit = Matrix.eye(3)[:, coordinate]
            derivative = 0
            for position, label in enumerate(subset):
                replaced = vectors.copy()
                replaced[position] = unit
                derivative += A[label] * Matrix.hstack(*replaced).det()
            row.append(derivative)
        fiber_rows.append(row)
    fiber_rank = Matrix(fiber_rows).rank() if fiber_rows else 0
    interval_rows, interval_record = [], []
    seen = set()
    for start in range(N):
        for size in range(1, N + 1):
            labels = tuple(sorted((start + offset) % N for offset in range(size)))
            if labels in seen:
                continue
            seen.add(labels)
            block = c[:, labels]
            rank = block.rank()
            if rank >= min(3, size):
                continue
            for normal in block.T.nullspace():
                interval_rows.append(list(normal))
            interval_record.append({"label": [j + 1 for j in labels], "rank": rank})
    interval_rank = Matrix(interval_rows).rank() if interval_rows else 0
    assert fiber_rank == interval_rank
    return {
        "name": name,
        "column": [list(map(int, v)) for v in columns],
        "basis_count": len(bases),
        "nonbasis_count": len(nonbases),
        "deficient_interval": interval_record,
        "fiber_coefficient_rank": fiber_rank,
        "interval_constraint_rank": interval_rank,
        "fiber_dimension": 3 - fiber_rank,
    }


def affine(points):
    return [(1, x, y) for x, y in points]


example = [
    ("simple_no_edge_constraint", [(1, t, t*t) for t in range(8)]),
    ("simple_one_edge_constraint", affine([
        (0, 0), (1, 0), (2, 0), (3, 1),
        (3, 3), (1, 4), (-1, 3), (-1, 1)])),
    ("simple_two_parallel_edge_constraints", affine([
        (0, 0), (1, 0), (2, 0), (3, 2),
        (2, 4), (1, 4), (0, 4), (-1, 2)])),
    ("simple_three_edge_constraints", affine([
        (0, 0), (1, 0), (2, 0), (4, 0),
        (2, 2), (0, 4), (0, 3), (0, 1)])),
    ("antiparallel_two_plane_case", [
        (1, 0, 0), (1, 1, 0), (0, 1, 0), (-1, 1, 0),
        (-1, 0, 0), (-1, 0, 1), (0, 0, 1), (1, 0, 1)]),
]
result = [analyze(name, columns) for name, columns in example]
path = Path(__file__).resolve().parent / "example.json"
path.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps([{key: value for key, value in item.items()
                   if key not in ("column", "deficient_interval")}
                  for item in result], indent=2))
