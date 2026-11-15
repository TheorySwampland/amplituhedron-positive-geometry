"""Ten positroid residue sources and their physical-facet restrictions.

Uses local rank/Gale operations, without enumerating Gr(3,8) positroids.
"""

from itertools import combinations
import importlib.util
import json
from pathlib import Path

import sympy as sp

directory = Path(__file__).parent
spec = importlib.util.spec_from_file_location("catalog", directory / "rank-three/facet-catalog.py")
catalog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)
bases = list(combinations(range(1, 9), 3))


def rank_mask(constraints):
    return sum(1 << i for i, b in enumerate(bases) if all(len(set(b) & set(labels)) <= rank for labels, rank in constraints))


def describe(mask):
    allowed = [b for i, b in enumerate(bases) if mask >> i & 1]
    necklace = []
    recovered = (1 << len(bases)) - 1
    for start in range(8):
        b = min(allowed, key=lambda b: sorted((j - 1 - start) % 8 for j in b))
        bit = sum(1 << (j - 1) for j in b)
        necklace.append(bit)
        recovered &= catalog.GALE_ALLOWED[start][bit]
    assert recovered == mask
    window = []
    for i in range(8):
        if not necklace[i] >> i & 1:
            window.append(i)
        else:
            added = necklace[(i + 1) % 8] & ~necklace[i]
            j = added.bit_length() - 1 if added else i
            window.append(j + (8 if j <= i else 0))
    assert catalog.necklace(tuple(window)) == tuple(necklace)
    fiber, kind = catalog.rank_three_fiber(mask, tuple(necklace))
    cyclic_zero = [i + 1 for i in range(8) if tuple(sorted(((i + j) % 8) + 1 for j in range(3))) not in allowed]
    return {"basis_mask": mask, "basis_count": len(allowed), "affine_permutation": [j + 1 for j in window], "source_dimension": catalog.dimension(tuple(window)), "fiber_dimension": fiber, "fiber_kind": kind, "cyclic_zero": cyclic_zero}


source = {
    "678": [([8], 0)],
    "478": [([8, 1], 1), ([4, 5, 6], 2)],
    "458": [([5, 6], 1), ([8, 1, 2], 2)],
    "456": [([6], 0)],
    "278": [([8, 1], 1), ([2, 3, 4], 2)],
    "258": [([2, 3, 4], 2), ([5, 6, 7], 2), ([8, 1, 2], 2)],
    "256": [([6, 7], 1), ([2, 3, 4], 2)],
    "238": [([3, 4], 1), ([8, 1, 2], 2)],
    "236": [([3, 4], 1), ([6, 7, 8], 2)],
    "234": [([4], 0)],
}
records = {}
for key, constraints in source.items():
    record = describe(rank_mask(constraints))
    assert record["source_dimension"] == 12 and record["fiber_dimension"] == 0
    assert record["cyclic_zero"] == sorted(map(int, key))
    record["constraints"] = constraints
    records[key] = record

physical = {
    "1245": rank_mask([([3], 0), ([6, 7, 8], 2)]),
    "1256": rank_mask([([3, 4], 1), ([7, 8], 1)]),
}
physical_records = {}
for support, mask in physical.items():
    record = describe(mask)
    assert record["source_dimension"] == 11 and record["fiber_dimension"] == 0
    containing = [key for key, value in records.items() if mask & value["basis_mask"] == mask]
    assert containing == ["236"]
    record["containing_source"] = containing
    physical_records[support] = record

lower_to_upper = {"67": "678", "47": "458", "45": "456", "27": "258", "25": "256", "23": "236"}
boundary_records = {}
for lower, upper in lower_to_upper.items():
    if lower in {"67", "45", "23"}:
        loop = {"67": 7, "45": 5, "23": 3}[lower]
        columns = [sp.Matrix([1, i]) if i != loop else sp.zeros(2, 1) for i in range(1, 8)]
    elif lower in {"47", "27"}:
        slopes = [0, 1, 2, 3, 4, 5]
        pair = {"47": 4, "27": 2}[lower]
        slopes[pair] = slopes[pair - 1]
        columns = [sp.Matrix([1, t]) for t in slopes] + [sp.Matrix([-1, 0])]
    else:
        columns = [sp.Matrix([1, t]) for t in [0, 1, 1, 3, 4, 4, 6]]
    for i, j in combinations(range(7), 2):
        assert sp.Matrix.hstack(columns[i], columns[j]).det() >= 0
    bottom = [sp.zeros(2, 1), columns[0], columns[0] + columns[1], columns[0] + columns[1] + columns[2], *columns[3:]]
    matrix = sp.Matrix.hstack(*[sp.Matrix([int(i < 4), *bottom[i]]) for i in range(8)])
    minors = [matrix[:, [j - 1 for j in b]].det() for b in bases]
    assert min(minors) >= 0
    mask = sum(1 << i for i, value in enumerate(minors) if value)
    record = describe(mask)
    assert record["source_dimension"] == 11 and record["fiber_dimension"] == 0
    assert mask & records[upper]["basis_mask"] == mask
    record["lower_residue"] = lower
    record["source_matrix"] = [list(matrix.row(i)) for i in range(3)]
    boundary_records[upper] = record

report = {"status": "exact new source/Gale certificate; current derivation pending independent review", "source": records, "separated_physical": physical_records, "consecutive_physical": boundary_records}
path = directory / "rank-three-form-source.json"
path.write_text(json.dumps(report, default=int, indent=2) + "\n")
print(json.dumps({"source": len(records), "separated_physical": len(physical_records), "consecutive_terms": len(boundary_records), "output": str(path)}, indent=2))
