"""Exact-arithmetic exploration of rank-two positroid images for n=7, m=4.

Run: uv run --with sympy==1.14.0 python catalog.py
Writes catalog.json and summary.json beside this source.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path

from sympy import Matrix, ZZ
from sympy.polys.matrices import DomainMatrix

N = 7
TARGET = 6
HERE = Path(__file__).resolve().parent


def rank(rows: list[list[int]]) -> int:
    if not rows:
        return 0
    return DomainMatrix([[ZZ(x) for x in row] for row in rows],
                        (len(rows), len(rows[0])), ZZ).to_field().rank()


def physical_supports() -> list[tuple[int, ...]]:
    pairs = [{i, (i + 1) % N} for i in range(N)]
    return sorted({tuple(sorted(a | b)) for a, b in combinations(pairs, 2)
                   if not a & b})


SUPPORTS = physical_supports()
ALL_BASES = list(combinations(range(N), 2))
Z = [[(j + 1) ** p for p in range(TARGET)] for j in range(N)]


def bracket_matrix(support: tuple[int, ...]) -> list[list[int]]:
    q = [[0] * TARGET for _ in range(TARGET)]
    for a, b in combinations(range(TARGET), 2):
        columns = [j for j in range(TARGET) if j not in (a, b)]
        value = int(Matrix([[Z[i][j] for j in columns]
                            for i in support]).det())
        value *= (-1) ** (a + b - 1)
        q[a][b], q[b][a] = value, -value
    return q


BRACKETS = [bracket_matrix(s) for s in SUPPORTS]


def cells():
    for count in range(2, N + 1):
        for nonloops in combinations(range(N), count):
            for cuts in range(1 << count):
                if cuts.bit_count() < 2:
                    continue
                parent = list(range(count))

                def root(x):
                    while parent[x] != x:
                        x = parent[x]
                    return x

                for a in range(count):
                    if not cuts >> a & 1:
                        parent[root(a)] = root((a + 1) % count)
                grouped = defaultdict(list)
                for a, label in enumerate(nonloops):
                    grouped[root(a)].append(label)
                blocks = sorted(grouped.values(), key=lambda block: min(block))
                class_of = {j: c for c, block in enumerate(blocks) for j in block}
                bases = [(a, b) for a, b in combinations(nonloops, 2)
                         if class_of[a] != class_of[b]]
                basis_mask = sum(1 << ALL_BASES.index(base) for base in bases)
                vanish = [i for i, support in enumerate(SUPPORTS)
                          if all(set(base) & set(support) for base in bases)]
                yield nonloops, blocks, class_of, bases, basis_mask, vanish


def sample(nonloops, blocks, class_of, vanish, seed):
    """Full cell parameters: positive scale per column, one slope per class.

    A wrapping parallel class uses negative terminal columns, representing
    antipodal endpoints. The redundant GL(2) directions vanish in the target.
    """
    last_other = max(j for block in blocks[1:] for j in block)
    wraps = nonloops[-1] in blocks[0]
    signs = {j: (-1 if wraps and class_of[j] == 0 and j > last_other else 1)
             for j in nonloops}
    scales = {j: 1 + ((j + 1) * 7 + seed * 3) % 11 for j in nonloops}
    slopes = [0]
    for c in range(1, len(blocks)):
        slopes.append(slopes[-1] + 1 + (c * 3 + seed * 2) % 7)
    columns = {j: (signs[j] * scales[j],
                   signs[j] * scales[j] * slopes[class_of[j]])
               for j in nonloops}
    # This checks the actual parameterization, especially wrapping signs.
    for a, b in combinations(nonloops, 2):
        minor = columns[a][0] * columns[b][1] - columns[a][1] * columns[b][0]
        assert minor >= 0
        assert (minor > 0) == (class_of[a] != class_of[b])
    a = [[sum(columns[j][r] * Z[j][p] for j in nonloops)
          for p in range(TARGET)] for r in range(2)]
    pivot = next((p, q) for p, q in combinations(range(TARGET), 2)
                 if a[0][p] * a[1][q] - a[0][q] * a[1][p])
    p, q = pivot
    det = a[0][p] * a[1][q] - a[0][q] * a[1][p]
    adj = [[a[1][q], -a[0][q]], [-a[1][p], a[0][p]]]
    norm_num = [[sum(adj[r][s] * a[s][j] for s in range(2))
                 for j in range(TARGET)] for r in range(2)]
    free = [j for j in range(TARGET) if j not in pivot]
    variations = []
    for j in nonloops:
        variations.append([[signs[j] * Z[j][p] for p in range(TARGET)],
                           [signs[j] * slopes[class_of[j]] * Z[j][p]
                            for p in range(TARGET)]])
    for c, block in enumerate(blocks):
        variations.append([[0] * TARGET,
                           [sum(signs[j] * scales[j] * Z[j][p] for j in block)
                            for p in range(TARGET)]])
    jac_columns = []
    for variation in variations:
        left = [[sum(adj[r][s] * variation[s][j] for s in range(2))
                 for j in range(TARGET)] for r in range(2)]
        delta_pivot = [[variation[r][p], variation[r][q]] for r in range(2)]
        correction = [[sum(adj[r][s] * delta_pivot[s][t] * norm_num[t][j]
                           for s in range(2) for t in range(2))
                       for j in range(TARGET)] for r in range(2)]
        jac_columns.append([det * left[r][j] - correction[r][j]
                            for r in range(2) for j in free])
    jacobian = [list(row) for row in zip(*jac_columns)]
    gradients = []
    for index in vanish:
        form = BRACKETS[index]
        value = sum(a[0][r] * form[r][s] * a[1][s]
                    for r in range(TARGET) for s in range(TARGET))
        assert value == 0
        gradients.append(
            [sum(form[j][s] * norm_num[1][s] for s in range(TARGET))
             for j in free] +
            [sum(norm_num[0][r] * form[r][j] for r in range(TARGET))
             for j in free])
    image_rank = rank(jacobian)
    constraint_rank = rank(gradients)
    assert image_rank + constraint_rank <= 8
    return image_rank, constraint_rank


def main():
    result = []
    for index, (nonloops, blocks, class_of, bases, basis_mask, vanish) in enumerate(cells()):
        source_dim = len(nonloops) + len(blocks) - 4
        samples = [sample(nonloops, blocks, class_of, vanish, seed)
                   for seed in (0, 1)]
        lower = max(s[0] for s in samples)
        constraint_rank = max(s[1] for s in samples)
        upper = min(source_dim, 8 - constraint_rank)
        assert lower <= upper
        result.append({
            "id": index,
            "nonloop": [j + 1 for j in nonloops],
            "parallel_block": [[j + 1 for j in block] for block in blocks],
            "basis": [[j + 1 for j in pair] for pair in bases],
            "basis_mask": basis_mask,
            "source_dimension": source_dim,
            "vanishing_support": [list(j + 1 for j in SUPPORTS[i]) for i in vanish],
            "vanishing_index": vanish,
            "sample_rank": [s[0] for s in samples],
            "sample_constraint_rank": [s[1] for s in samples],
            "generic_image_lower_bound": lower,
            "generic_image_upper_bound": upper,
            "generic_dimension_certified": lower == upper,
        })
    groups = defaultdict(list)
    for cell in result:
        groups[tuple(cell["vanishing_index"])].append(cell)
    signatures = []
    for signature, group in sorted(groups.items(), key=lambda item: (len(item[0]), item[0])):
        signatures.append({
            "vanishing_index": list(signature),
            "vanishing_support": [list(j + 1 for j in SUPPORTS[i]) for i in signature],
            "source_cell_count": len(group),
            "image_dimension_lower_bound": max(c["generic_image_lower_bound"] for c in group),
            "image_dimension_upper_bound": max(c["generic_image_upper_bound"] for c in group),
            "cell_id": [c["id"] for c in group],
        })
    pairs = []
    for left, right in combinations(range(len(SUPPORTS)), 2):
        group = [c for c in result if left in c["vanishing_index"] and right in c["vanishing_index"]]
        maximal = [c for c in group if not any(
            c["basis_mask"] != d["basis_mask"] and c["basis_mask"] & d["basis_mask"] == c["basis_mask"]
            for d in group)]
        pairs.append({
            "support": [[j + 1 for j in SUPPORTS[i]] for i in (left, right)],
            "overlap_size": len(set(SUPPORTS[left]) & set(SUPPORTS[right])),
            "cell_count": len(group),
            "dimension_lower_bound": max(c["generic_image_lower_bound"] for c in group),
            "dimension_upper_bound": max(c["generic_image_upper_bound"] for c in group),
            "maximal_source_cell": [c["id"] for c in maximal],
            "maximal_source_dimension": [c["source_dimension"] for c in maximal],
            "maximal_image_lower_bound": [c["generic_image_lower_bound"] for c in maximal],
            "maximal_image_upper_bound": [c["generic_image_upper_bound"] for c in maximal],
        })
    summary = {
        "n": N, "k": 2, "m": 4,
        "external_matrix": Z,
        "sample_seed": [0, 1],
        "physical_support": [[j + 1 for j in support] for support in SUPPORTS],
        "source_cell_count": len(result),
        "source_dimension_count": dict(sorted(Counter(c["source_dimension"] for c in result).items())),
        "certified_cell_count": sum(c["generic_dimension_certified"] for c in result),
        "uncertified_cell": [c["id"] for c in result if not c["generic_dimension_certified"]],
        "sample_image_dimension_count": dict(sorted(Counter(c["generic_image_lower_bound"] for c in result).items())),
        "vanishing_signature_count": len(signatures),
        "signature_dimension_count": dict(sorted(Counter(s["image_dimension_lower_bound"] for s in signatures).items())),
        "signature": signatures,
        "pair": pairs,
    }
    contact_cells = []
    for cell, raw in zip(result, cells()):
        if cell["id"] not in (556, 571, 1501):
            continue
        nonloops, blocks, class_of, _, _, vanish = raw
        pair_index = [SUPPORTS.index((0, 1, 2, 3)),
                      SUPPORTS.index((1, 2, 3, 4))]
        contact_cells.append({
            "cell_id": cell["id"],
            "parallel_block": cell["parallel_block"],
            "nonloop": cell["nonloop"],
            "source_dimension": cell["source_dimension"],
            "image_dimension": cell["generic_image_lower_bound"],
            "all_physical_constraint_rank": sample(
                nonloops, blocks, class_of, vanish, 0)[1],
            "selected_pair_constraint_rank": sample(
                nonloops, blocks, class_of, pair_index, 0)[1],
            "vanishing_support": cell["vanishing_support"],
        })
    summary["contact"] = contact_cells
    (HERE / "catalog.json").write_text(json.dumps(result, indent=2) + "\n")
    (HERE / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({key: value for key, value in summary.items()
                      if key not in ("signature", "pair")}, indent=2))
    print("Selected overlap pair:")
    print(json.dumps(next(p for p in pairs if p["support"] == [[1, 2, 3, 4], [2, 3, 4, 5]]), indent=2))


if __name__ == "__main__":
    main()
