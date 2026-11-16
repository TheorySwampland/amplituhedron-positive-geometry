"""Exact source catalog for the nine-point mixed middle positroid.

Run with uv run python work/nine-middle-catalog.py from the research unit.
The six-label positroid enumeration is reused. No nine-point image-dimension
or constant-fiber assertion is inferred from this source enumeration.
"""

from collections import Counter
import importlib.util
from itertools import combinations, product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ENGINE_PATH = HERE / "rank-three" / "closure-catalog.py"
spec = importlib.util.spec_from_file_location("nine_middle_core_engine", ENGINE_PATH)
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)
N = 9
CORE_BASES = list(combinations(range(6), 3))
CORE_INDEX = {b: i for i, b in enumerate(CORE_BASES)}
BASES = list(combinations(range(N), 3))
BASE_INDEX = {b: i for i, b in enumerate(BASES)}
GROUPS = ((0,), (1,), (2, 3), (4,), (5,), (6, 7, 8))
ROOT_CORE = (1 << len(CORE_BASES)) - 1 - (1 << CORE_INDEX[(1, 2, 3)])


def subsets(block):
    return [choice for size in range(1, len(block) + 1)
            for choice in combinations(block, size)]


def affine_data(available):
    necklace = []
    for start in range(N):
        best = min(available, key=lambda b: tuple(sorted((j - start) % N for j in b)))
        necklace.append(set(best))
    window = []
    for i in range(N):
        if i not in necklace[i]:
            window.append(i)
            continue
        added = necklace[(i + 1) % N] - (necklace[i] - {i})
        assert len(added) == 1
        j = added.pop()
        window.append(j if j > i else j + N)
    length = sum(window[i] > window[j % N] + N * (j // N)
                 for i in range(N) for j in range(i + 1, i + N + 1))
    return [i + 1 for i in window], 3 * (N - 3) - length


def expanded(core_mask, core_dimension, groups):
    available = sorted(tuple(sorted(choice))
                       for index, base in enumerate(CORE_BASES)
                       if core_mask >> index & 1
                       for choice in product(*(groups[i] for i in base)))
    assert len(available) == len(set(available))
    mask = sum(1 << BASE_INDEX[base] for base in available)
    support = set().union(*(set(b) for b in available))
    coloops = set.intersection(*(set(b) for b in available))
    dimension = core_dimension + sum(max(len(block) - 1, 0) for block in groups)
    window, affine_dimension = affine_data(available)
    assert dimension == affine_dimension
    return {
        "source_basis_mask_hex": hex(mask),
        "core_basis_mask": core_mask,
        "core_dimension": core_dimension,
        "source_dimension": dimension,
        "affine_permutation": window,
        "active_group": [[j + 1 for j in group] for group in groups],
        "loop": [j + 1 for j in range(N) if j not in support],
        "coloop": [j + 1 for j in sorted(coloops)],
        "image_dimension": None,
        "image_dimension_status": "not inferred from source combinatorics",
    }, mask


core_cells = {mask: dimension for mask, dimension in engine.core_cells()}
source_cells = {}
core_descendants = {mask: d for mask, d in core_cells.items() if mask & ROOT_CORE == mask}
for core_mask, core_dimension in core_descendants.items():
    active = {j for i, b in enumerate(CORE_BASES) if core_mask >> i & 1 for j in b}
    choices = [subsets(block) if j in active else [()]
               for j, block in enumerate(GROUPS)]
    for groups in product(*choices):
        record, mask = expanded(core_mask, core_dimension, groups)
        assert mask not in source_cells
        source_cells[mask] = record

root, root_mask = expanded(ROOT_CORE, 8, GROUPS)
root = source_cells[root_mask]
assert root["source_dimension"] == 11
by_dimension = {}
for mask, cell in source_cells.items():
    by_dimension.setdefault(cell["source_dimension"], []).append(mask)
for mask, cell in source_cells.items():
    cell["source_facet_basis_mask_hex"] = [hex(child) for child in sorted(
        other for other in by_dimension.get(cell["source_dimension"] - 1, ())
        if other & mask == other)]

facet_masks = [int(value, 16) for value in root["source_facet_basis_mask_hex"]]
facets = [source_cells[mask] for mask in facet_masks]
assert len(facets) == 12
core_facets = sorted((cell for cell in facets if not cell["loop"]),
                     key=lambda cell: cell["core_basis_mask"])
assert len(core_facets) == 7

CONDITION = {
    "r1234": (tuple(range(4)), 2, "r(C12345) <= 2"),
    "r23": ((1, 2), 1, "r(C234) <= 1"),
    "r2345": ((1, 2, 3, 4), 2, "r(C23456) <= 2"),
    "r34": ((2, 3), 1, "r(C345) <= 1"),
    "d156": ((0, 4, 5), 2, "r(C16789) <= 2"),
    "d126": ((0, 1, 5), 2, "r(C12789) <= 2"),
    "d456": ((3, 4, 5), 2, "r(C56789) <= 2"),
}
for name, (labels, rank, original) in CONDITION.items():
    expected = sum(1 << i for i, base in enumerate(CORE_BASES)
                   if ROOT_CORE >> i & 1 and len(set(base) & set(labels)) <= rank)
    cell = next(cell for cell in core_facets if cell["core_basis_mask"] == expected)
    cell["name"] = "NM10_" + name
    cell["additional_core_rank_condition"] = {
        "label": [i + 1 for i in labels], "rank_bound": rank}
    cell["additional_original_rank_condition"] = original
    cell["compressed_eight_row_source_dimension"] = 9
    cell["compressed_eight_row_fiber_dimension"] = 0
    cell["compressed_eight_row_image_dimension"] = 9
    cell["image_dimension"] = 10
    cell["image_dimension_status"] = "proved using retained corank-one fiber theorem and recovered split parameter"
    cell["core_nonbasis"] = [[i + 1 for i in base]
                             for index, base in enumerate(CORE_BASES)
                             if not (expected >> index & 1)]

for cell in facets:
    if cell["loop"]:
        assert len(cell["loop"]) == 1
        label = cell["loop"][0]
        cell["name"] = f"NM10_loop{label}"
        cell["image_dimension"] = 10
        cell["image_dimension_status"] = "known eight-row birational positroid model"

TARGET = {
    "NM10_r1234": "D1256 intersection D6789",
    "NM10_r23": "Y meets L156",
    "NM10_r2345": "D1256 intersection D1789",
    "NM10_r34": "Y meets L126",
    "NM10_d156": "D1256 intersection D2345",
    "NM10_d126": "D1256 intersection D3456",
    "NM10_d456": "D1256 intersection D1234",
    "NM10_loop3": "dim(Y intersection L12456) >= 2",
    "NM10_loop4": "dim(Y intersection L12356) >= 2",
    "NM10_loop7": "D1256 intersection D1689",
    "NM10_loop8": "D1256 intersection D1679",
    "NM10_loop9": "D1256 intersection D1678",
}
for cell in facets:
    cell["complex_image_closure"] = TARGET[cell["name"]]
    cell["image_normality_proved"] = True
    cell["image_rational_singularities_proved"] = True
    cell["image_normality_proof"] = (
        "Schubert model or normal irreducible two-four-plane incidence; "
        "see nine-middle-catalog.md")

reachable = set()
stack = [root_mask]
while stack:
    mask = stack.pop()
    if mask in reachable:
        continue
    reachable.add(mask)
    stack.extend(int(value, 16) for value in source_cells[mask]["source_facet_basis_mask_hex"])
assert reachable == set(source_cells)

loop_free = [cell for cell in source_cells.values() if not cell["loop"]]
reflection = (5, 4, 3, 2, 1, 0, 8, 7, 6)
def reflected(mask):
    return sum(1 << BASE_INDEX[tuple(sorted(reflection[j] for j in base))]
               for i, base in enumerate(BASES) if mask >> i & 1)
for mask, cell in source_cells.items():
    partner = reflected(mask)
    assert partner in source_cells
    cell["reflection_partner_basis_mask_hex"] = hex(partner)
    cell["reflection_orbit_key"] = hex(min(mask, partner))
root["image_dimension"] = 11
root["image_dimension_status"] = "established birational middle section"
result = {
    "source": "rank C34 <= 1; rank C789 <= 1; rank C2345 <= 2",
    "marked_core": ["1", "2", "A=34", "5", "6", "B=789"],
    "core_root_basis_mask": ROOT_CORE,
    "source_root_basis_mask_hex": hex(root_mask),
    "source_root_affine_permutation": root["affine_permutation"],
    "core_descendant_count_including_root": len(core_descendants),
    "source_descendant_count_including_root": len(source_cells),
    "loop_free_source_descendant_count_including_root": len(loop_free),
    "source_reflection_permutation": [i + 1 for i in reflection],
    "all_source_reflection_orbit_count": len({cell["reflection_orbit_key"] for cell in source_cells.values()}),
    "loop_free_source_reflection_orbit_count": len({cell["reflection_orbit_key"] for cell in loop_free}),
    "loop_free_reflection_orbit_dimension_count": dict(sorted(Counter(
        cell["source_dimension"] for mask, cell in source_cells.items()
        if not cell["loop"] and mask <= reflected(mask)).items())),
    "all_source_facet_reachable_count": len(reachable),
    "source_dimension_count": dict(sorted(Counter(cell["source_dimension"] for cell in source_cells.values()).items())),
    "loop_free_source_dimension_count": dict(sorted(Counter(cell["source_dimension"] for cell in loop_free).items())),
    "source_loop_count": dict(sorted(Counter(len(cell["loop"]) for cell in source_cells.values()).items())),
    "source_facet_count": len(facets),
    "noncollapsed_first_source_facet_count": 12,
    "image_recursion_status": "first facets proved noncollapsed here; lower dimensions and generic theorem are in the retained image-class and normality records",
    "facet": sorted(facets, key=lambda cell: cell["name"]),
    "cell": sorted(source_cells.values(), key=lambda cell: (-cell["source_dimension"], cell["affine_permutation"])),
}
(HERE / "nine-middle-catalog.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: value for key, value in result.items() if key not in ("cell", "facet")}, indent=2))
for cell in result["facet"]:
    print(cell["name"], cell["core_basis_mask"], cell["affine_permutation"],
          cell.get("additional_original_rank_condition", cell["loop"]))
if (HERE / "nine-middle-generic-normality.json").exists():
    import runpy
    runpy.run_path(str(HERE / "nine-middle-theorem-metadata.py"), run_name="__main__")
