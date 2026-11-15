"""Loop-free descendant orbits of the balanced rank-three facet source.

Run: uv run python core-catalog.py
This reuses the exact positroid engine, not the earlier rank-two catalog.
"""
import importlib.util
from itertools import combinations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("facet_catalog", HERE / "facet-catalog.py")
catalog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)

CORE_BASES = list(combinations(range(6), 3))
CORE_NAMES = ["1", "2", "A=34", "5", "6", "B=78"]
REPRESENTATIVE = [0, 1, 2, 4, 5, 6]
SYMMETRY = [
    tuple(range(6)),
    tuple((i + 3) % 6 for i in range(6)),
    tuple((1 - i) % 6 for i in range(6)),
    tuple((4 - i) % 6 for i in range(6)),
]
CORE_INDEX = {base: i for i, base in enumerate(CORE_BASES)}


def compressed_mask(cell):
    answer = 0
    for index, base in enumerate(CORE_BASES):
        original = sum(1 << REPRESENTATIVE[i] for i in base)
        if cell["basis_mask"] >> catalog.BASE_INDEX[original] & 1:
            answer |= 1 << index
    return answer


def transform(mask, permutation):
    answer = 0
    for i, base in enumerate(CORE_BASES):
        if mask >> i & 1:
            moved = tuple(sorted(permutation[j] for j in base))
            answer |= 1 << CORE_INDEX[moved]
    return answer


def public(cell, core_mask):
    source = catalog.public(cell)
    return {
        "id": cell["id"],
        "affine_permutation": source["affine_permutation"],
        "source_dimension": source["source_dimension"],
        "core_dimension": source["source_dimension"] - 2,
        "fiber_dimension": source["fiber_dimension"],
        "image_dimension": source["image_dimension"],
        "core_basis_mask": core_mask,
        "original_basis_mask_hex": hex(cell["basis_mask"]),
        "core_basis": [[i + 1 for i in base] for index, base in enumerate(CORE_BASES)
                       if core_mask >> index & 1],
        "core_nonbasis": [[i + 1 for i in base] for index, base in enumerate(CORE_BASES)
                          if not core_mask >> index & 1],
        "parallel_class": source["parallel_class"],
        "rank_two_flat_with_three_parallel_classes": source["rank_two_flat_with_three_parallel_classes"],
        "physical_zero": source["physical_zero"],
    }


def main():
    cells = list(catalog.enumerate_cells())
    cells.sort(key=lambda item: item["affine_permutation"])
    for index, cell in enumerate(cells):
        cell["id"] = index
    full = next(cell for cell in cells if cell["affine_permutation"] == (5, 6, 4, 7, 9, 10, 8, 11))
    group = [cell for cell in cells if catalog.contained(cell, full)
             and all(cell["basis_mask"] & container for container in catalog.SINGLE_CONTAINER)]
    by_core = {compressed_mask(cell): cell for cell in group}
    assert len(group) == len(by_core)
    orbits = {}
    for mask, cell in by_core.items():
        canonical = min(transform(mask, permutation) for permutation in SYMMETRY)
        orbits.setdefault(canonical, []).append((mask, cell))
    orbit_record = []
    for canonical, members in sorted(orbits.items(), key=lambda item: (
            -item[1][0][1]["image_dimension"], -item[1][0][1]["source_dimension"], item[0])):
        representative = by_core[canonical]
        assert all((cell["source_dimension"], cell["fiber_dimension"], cell["image_dimension"]) ==
                   (representative["source_dimension"], representative["fiber_dimension"], representative["image_dimension"])
                   for _, cell in members)
        record = public(representative, canonical)
        record["orbit_size"] = len(members)
        record["orbit_member_id"] = sorted(cell["id"] for _, cell in members)
        orbit_record.append(record)
    from collections import Counter
    summary = {
        "core_label": CORE_NAMES,
        "marked_pair_preserving_symmetry": [[i + 1 for i in permutation] for permutation in SYMMETRY],
        "loop_free_descendant_count": len(group),
        "orbit_count": len(orbits),
        "source_dimension_count": dict(sorted(Counter(cell["source_dimension"] for cell in group).items())),
        "image_dimension_count": dict(sorted(Counter(cell["image_dimension"] for cell in group).items())),
        "source_and_image_count": [
            {"source_dimension": source, "image_dimension": image, "count": count}
            for (source, image), count in sorted(Counter(
                (cell["source_dimension"], cell["image_dimension"]) for cell in group).items())
        ],
        "maximal_proper_nonloop_descendant": [
            public(cell, compressed_mask(cell)) for cell in catalog.maximal(
                [cell for cell in group if cell["id"] != full["id"]])],
        "image_dimension_nine_orbit": [record for record in orbit_record if record["image_dimension"] == 9],
        "positive_fiber_orbit": [record for record in orbit_record if record["fiber_dimension"] > 0],
        "all_orbit": orbit_record,
    }
    (HERE / "core-catalog.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({key: value for key, value in summary.items()
                      if key not in ("all_orbit", "positive_fiber_orbit")}, indent=2))


if __name__ == "__main__":
    main()
