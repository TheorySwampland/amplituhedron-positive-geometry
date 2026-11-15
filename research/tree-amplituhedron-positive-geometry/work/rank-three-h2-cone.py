"""Symbolic height-cone certificate for p12=p56=0 in Gr_{>=0}(2,6).

Run: uv run --with sympy==1.14.0 work/rank-three-h2-cone.py
All class gaps are symbolic and positive. Positive column weights factor out.
"""

from collections import Counter, defaultdict
from itertools import combinations, permutations
import json
from pathlib import Path

import sympy as sp
from functools import lru_cache

GAPS = sp.symbols("g1:5", positive=True)
HERE = Path(__file__).resolve().parent


@lru_cache(maxsize=None)
def sign(expression):
    expression = sp.expand(expression)
    if expression == 0:
        return 0
    coefficients = sp.Poly(expression, *GAPS).coeffs()
    if all(c > 0 for c in coefficients):
        return 1
    if all(c < 0 for c in coefficients):
        return -1
    coefficient, factors = sp.factor_list(expression)
    answer = 1 if coefficient > 0 else -1
    for factor, power in factors:
        values = sp.Poly(factor, *GAPS).coeffs()
        if all(c > 0 for c in values):
            continue
        if all(c < 0 for c in values):
            answer *= (-1) ** power
            continue
        raise AssertionError(("uncertified sign", expression, factor))
    return answer


def cells():
    seen = set()
    for size in range(2, 7):
        for nonloop in combinations(range(6), size):
            for cuts in range(1 << size):
                if cuts.bit_count() < 2:
                    continue
                parent = list(range(size))

                def root(i):
                    while parent[i] != i:
                        i = parent[i]
                    return i

                for i in range(size):
                    if not (cuts >> i & 1):
                        parent[root(i)] = root((i + 1) % size)
                grouped = defaultdict(list)
                for i, label in enumerate(nonloop):
                    grouped[root(i)].append(label)
                blocks = sorted(grouped.values(), key=min)
                membership = {label: i for i, block in enumerate(blocks) for label in block}
                basis = tuple((a, b) for a, b in combinations(nonloop, 2)
                              if membership[a] != membership[b])
                if basis in seen:
                    continue
                seen.add(basis)
                if (0, 1) in basis or (4, 5) in basis:
                    continue
                slopes = [sp.Integer(0)]
                for gap in GAPS[:len(blocks) - 1]:
                    slopes.append(slopes[-1] + gap)
                last_other = max(label for block in blocks[1:] for label in block)
                wraps = nonloop[-1] in blocks[0]
                columns = [sp.Matrix([0, 0]) for _ in range(6)]
                for label in nonloop:
                    orientation = -1 if wraps and membership[label] == 0 and label > last_other else 1
                    columns[label] = sp.Matrix([orientation, orientation * slopes[membership[label]]])
                yield nonloop, blocks, basis, sp.Matrix.hstack(*columns)


def quotient_certificate(base, height):
    exterior = [sp.eye(8).row(i) for i in (6, 7)]
    padded_base = base.row_join(sp.zeros(2, 2))
    for order in permutations(range(len(height))):
        rays = [sp.Matrix([height[i] + [0, 0]]) for i in order] + exterior
        selected_sets = list(combinations(range(len(rays)), 5)) if len(rays) >= 5 else [tuple(range(len(rays)))]
        common_sign = None
        counts = []
        valid = True
        for selected in selected_sets:
            matrix = padded_base.col_join(sp.Matrix.vstack(*(rays[i] for i in selected)))
            minor_signs = []
            for columns in combinations(range(8), matrix.rows):
                value = sign(matrix[:, columns].det())
                if value:
                    minor_signs.append(value)
            if not minor_signs or len(set(minor_signs)) != 1:
                valid = False
                break
            if common_sign is None:
                common_sign = minor_signs[0]
            elif common_sign != minor_signs[0]:
                valid = False
                break
            counts.append(len(minor_signs))
        if valid:
            return order, common_sign, counts
    raise AssertionError(("no positive quotient order", base, height))


records = []
for nonloop, blocks, basis, base in cells():
    pivot = basis[0]
    free = [i for i in range(6) if i not in pivot]
    normals = []
    for triple in combinations(range(6), 3):
        coefficients = []
        for label in free:
            if label not in triple:
                coefficients.append(sp.Integer(0))
                continue
            other = [i for i in triple if i != label]
            coefficients.append((-1) ** triple.index(label) * base[:, other].det())
        if any(coefficients):
            common = sp.gcd_list([value for value in coefficients if value != 0])
            common *= sign(common)
            normal = sp.Matrix([sp.cancel(value / common) for value in coefficients])
            if normal not in normals:
                normals.append(normal)
    rays = {}
    for active in combinations(normals, 3):
        active_matrix = sp.Matrix.vstack(*(normal.T for normal in active))
        candidate = sp.Matrix([(-1) ** j * active_matrix[:, [i for i in range(4) if i != j]].det() for j in range(4)]).applyfunc(sp.expand)
        if not any(candidate):
            continue
        # At least one component stays nonzero throughout the positive gap domain.
        assert any(sign(value) for value in candidate)
        for vector in (candidate, -candidate):
            signs = [sign(normal.dot(vector)) for normal in normals]
            if any(value < 0 for value in signs):
                continue
            key = tuple(i for i, value in enumerate(signs) if value == 0)
            if key in rays:
                continue
            common = sp.gcd_list([value for value in vector if value != 0])
            common *= sign(common)
            rays[key] = [sp.cancel(value / common) for value in vector]
    ray_vectors = list(rays.values())
    height_dimension = len(ray_vectors)
    assert 1 <= height_dimension <= 4
    matrix = sp.Matrix(ray_vectors)
    assert any(sign(matrix[:, columns].det())
               for columns in combinations(range(4), height_dimension))
    height = []
    for vector in ray_vectors:
        full = [sp.Integer(0)] * 6
        for label, value in zip(free, vector):
            full[label] = value
        height.append(full)
    order, orientation, counts = quotient_certificate(base, height)
    records.append({
        "basis": [[i + 1 for i in b] for b in basis],
        "nonloop": [i + 1 for i in nonloop],
        "parallel_block": [[i + 1 for i in block] for block in blocks],
        "base_dimension": len(nonloop) + len(blocks) - 4,
        "base_matrix": [[str(base[i, j]) for j in range(6)] for i in range(2)],
        "height_dimension": height_dimension,
        "height_ray": [[str(v) for v in height[i]] for i in order],
        "coefficient_orientation": orientation,
        "nonzero_coefficient_minor_count": counts,
    })

assert len(records) == 217
summary = Counter(record["height_dimension"] for record in records)
output = {"base_cell_count": len(records), "height_dimension_count": dict(sorted(summary.items())),
          "cell": records}
(HERE / "rank-three-h2-cone.json").write_text(json.dumps(output, indent=2) + "\n")
print({"base_cell_count": len(records), "height_dimension_count": dict(sorted(summary.items())),
       "quotient_certificate": "all ordered maximal coefficient minors have one sign"})
