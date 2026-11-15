"""Noncollapsed source recursion for two nonloop H1 vertical tiles.

Run: uv run python research/tree-amplituhedron-positive-geometry/work/rank-three/height-boundary-catalog.py
The marked core is (1,2,3,4,5,D=678), unlike the balanced U core.
"""

from collections import Counter
import importlib.util
from itertools import combinations, product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


engine = module("height_facet_engine", "facet-catalog.py")
core_engine = module("height_core_engine", "closure-catalog.py")
groups = [(0,), (1,), (2,), (3,), (4,), (5, 6, 7)]
bases = list(combinations(range(8), 3))
base_index = {base: i for i, base in enumerate(bases)}
core_bases = list(combinations(range(6), 3))
core_index = {base: i for i, base in enumerate(core_bases)}


def affine_permutation(necklace):
    answer = []
    for i in range(8):
        if not (necklace[i] >> i & 1):
            answer.append(i)
            continue
        remaining = necklace[i] & ~(1 << i)
        added = necklace[(i + 1) % 8] & ~remaining
        assert added.bit_count() == 1
        j = added.bit_length() - 1
        answer.append(j if j > i else j + 8)
    assert engine.necklace(answer) == tuple(necklace)
    return answer


cells = {}
for core_mask, core_dimension in core_engine.core_cells():
    nonloop = {j for i, base in enumerate(core_bases)
               if core_mask >> i & 1 for j in base}
    if len(nonloop) != 6:
        continue
    mask = sum(1 << base_index[tuple(sorted(choice))]
               for i, base in enumerate(core_bases) if core_mask >> i & 1
               for choice in product(*(groups[j] for j in base)))
    necklace = core_engine.source_necklace(mask)
    affine = affine_permutation(necklace)
    source_dimension = core_dimension + 2
    assert engine.dimension(affine) == source_dimension
    fiber, fiber_case = engine.rank_three_fiber(mask, necklace)
    model = core_engine.core_model(core_mask)
    if model["component_rank"] == [1, 2]:
        available = [base for i, base in enumerate(core_bases) if core_mask >> i & 1]
        components = [{i - 1 for i in comp} for comp in model["core_component"]]
        line = next(comp for comp in components
                    if max(len(set(base) & comp) for base in available) == 1)
        parallel = []
        for a in range(6):
            if any(a in block for block in parallel):
                continue
            parallel.append({b for b in range(6)
                             if b == a or not any(a in base and b in base for base in available)})
        model["line_factor_size"] = sum(len(groups[i]) for i in line)
        model["rank_two_class_size"] = sorted(
            sum(len(groups[i]) for i in block) for block in parallel if not block & line
        )
    cells[core_mask] = {
        "core_basis_mask": core_mask,
        "source_basis_mask_hex": hex(mask),
        "affine_permutation": [i + 1 for i in affine],
        "source_dimension": source_dimension,
        "fiber_dimension": fiber,
        "image_dimension": source_dimension - fiber,
        "fiber_case": fiber_case,
        "core_nonbasis": [[j + 1 for j in base]
                          for i, base in enumerate(core_bases)
                          if not (core_mask >> i & 1)],
        **model,
    }

full = (1 << 20) - 1
roots = {
    "endpoint": full ^ (1 << core_index[(0, 1, 5)]) ^ (1 << core_index[(1, 2, 3)]),
    "cyclic": full ^ (1 << core_index[(0, 4, 5)]) ^ (1 << core_index[(1, 2, 3)]),
}

root_records = {}
reachable_union = set()
birational_union = set()
for name, root in roots.items():
    stack = [root]
    reached = set()
    while stack:
        mask = stack.pop()
        if mask in reached:
            continue
        reached.add(mask)
        parent = cells[mask]
        facets = [other for other, cell in cells.items()
                  if other & mask == other
                  and cell["source_dimension"] == parent["source_dimension"] - 1]
        kept = sorted(other for other in facets if cells[other]["fiber_dimension"] == 0)
        parent["noncollapsed_nonloop_child"] = kept
        parent["contracting_nonloop_facet"] = sorted(set(facets) - set(kept))
        stack.extend(kept)
    reachable_union |= reached
    all_birational = {m for m, cell in cells.items()
                      if m & root == m and cell["fiber_dimension"] == 0}
    birational_union |= all_birational
    root_records[name] = {
        "root_core_basis_mask": root,
        "source_condition": "rank C678 <= 1; core minors "
                            + ("126,234" if name == "endpoint" else "156,234")
                            + " vanish",
        "noncollapsed_nonloop_cell_count": len(reached),
        "dimension_count": dict(sorted(Counter(cells[m]["source_dimension"] for m in reached).items())),
        "reachable_core_basis_mask": sorted(reached),
        "all_birational_nonloop_descendant_count": len(all_birational),
        "birational_descendant_outside_noncollapsed_recursion": sorted(all_birational - reached),
    }

targets = [cells[m] for m in reachable_union
           if len(cells[m]["component_rank"]) == 1
           and cells[m]["projective_direction_count"] >= 5
           and m not in roots.values()]
result = {
    "marked_core": ["1", "2", "3", "4", "5", "D=678"],
    "loop_free_core_cell_count": len(cells),
    "root": root_records,
    "union_cell_count": len(reachable_union),
    "connected_normality_target_count": len(targets),
    "connected_normality_target": sorted(targets, key=lambda a: (-a["source_dimension"], a["core_basis_mask"])),
    "all_birational_union_count": len(birational_union),
    "additional_birational_descendant": [cells[m] for m in sorted(birational_union - reachable_union)],
    "cell": [cells[m] for m in sorted(reachable_union)],
}
output = HERE / "height-boundary-catalog.json"
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"root": root_records, "union_cell_count": len(reachable_union),
                  "connected_normality_target_count": len(targets)}, indent=2))
