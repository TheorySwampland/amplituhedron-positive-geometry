"""Exact classes for the remaining rank-three corank-one image targets.

Run: uv run --no-project sage -python corank-one-class.py

Lam arXiv:1408.5531v2, Sections 4.1--4.3: normalize a bounded
affine permutation f by v(i)=f(i)-k, expand its affine Stanley
function in Schur functions, and remove one full column of height
k=3. All target projections here are already known birational.
"""

import json
from pathlib import Path

from sage.all import QQ, SymmetricFunctions
from sage.combinat.affine_permutation import AffinePermutationGroup


HERE = Path(__file__).resolve().parent
AFFINE = AffinePermutationGroup(["A", 7, 1])
SCHUR = SymmetricFunctions(QQ).schur()
TARGET_ID = (
    10806, 11373, 12515, 19065, 19073, 21012, 21026, 23094, 23104,
    10780, 11349, 18413, 18427, 18683, 19055, 19061, 19071, 21002,
    21008, 21018, 23092,
)
TARGET_FIELD = (
    "id", "source_dimension", "orbit_size", "model", "line_factor_size",
    "rank_two_class_size", "core_basis_mask",
)


def stanley(window, k):
    affine = AFFINE([value - k for value in window])
    expansion = SCHUR(affine.stanley_symmetric_function())
    return affine, expansion


def truncate(expansion, k=3, removed_column_count=1, target_width=4):
    result = []
    for partition, coefficient in expansion:
        if len(partition) != k:
            continue
        if partition[-1] < removed_column_count:
            continue
        if partition[0] > target_width + removed_column_count:
            continue
        mu = [int(value) - removed_column_count for value in partition]
        mu = [value for value in mu if value]
        result.append({"partition": mu, "coefficient": int(coefficient)})
    return sorted(result, key=lambda item: item["partition"], reverse=True)


def main():
    core = json.loads((HERE / "rank-three/core-catalog.json").read_text())
    closure = json.loads((HERE / "rank-three/closure-catalog.json").read_text())
    by_id = {record["id"]: record for record in core["all_orbit"]}
    closure_by_id = {record["id"]: record for record in closure["orbit"]}

    # These controls fix the cyclically decreasing convention, affine shift,
    # and projection truncation. They are not an independent catalog rerun.
    decreasing = SCHUR(AFFINE.from_reduced_word([2, 1]).stanley_symmetric_function())
    assert decreasing == SCHUR[2]
    _, lam_example = stanley([4, 3, 6, 5, 8, 7, 10, 9], 2)
    assert truncate(lam_example, k=2, removed_column_count=2) == [
        {"partition": [], "coefficient": 2}
    ]
    _, balanced = stanley([5, 6, 4, 7, 9, 10, 8, 11], 3)
    assert truncate(balanced) == [{"partition": [1], "coefficient": 1}]
    _, u_face = stanley(by_id[18401]["affine_permutation"], 3)
    assert truncate(u_face) == [
        {"partition": [2], "coefficient": 1},
        {"partition": [1, 1], "coefficient": 1},
    ]

    records = []
    # Keep the dcbcfe9 target set fixed when the live catalog marks progress.
    for target_id in TARGET_ID:
        target = {field: closure_by_id[target_id].get(field) for field in TARGET_FIELD}
        source = by_id[target["id"]]
        affine, expansion = stanley(source["affine_permutation"], 3)
        assert affine.length() == 15 - source["source_dimension"]
        target_class = truncate(expansion)
        assert target_class
        assert all(sum(term["partition"]) == 12 - source["image_dimension"]
                   for term in target_class)
        record = {
            **target,
            "affine_permutation": source["affine_permutation"],
            "normalized_affine_window": [int(value) for value in affine],
            "affine_length": int(affine.length()),
            "image_dimension": source["image_dimension"],
            "projection_degree": 1,
            "full_schur_expansion": sorted(
                [{"partition": [int(value) for value in partition],
                  "coefficient": int(coefficient)}
                 for partition, coefficient in expansion],
                key=lambda item: item["partition"], reverse=True),
            "image_class": target_class,
            "multiplicity_free": all(term["coefficient"] == 1 for term in target_class),
        }
        records.append(record)
        print(record["id"], record["image_class"],
              "multiplicity_free", record["multiplicity_free"], flush=True)

    answer = {
        "method": "Lam affine Stanley function with v(i)=f(i)-3; Schur truncation by one height-three column",
        "software": "SageMath affine_permutation.stanley_symmetric_function and exact rational Schur basis conversion",
        "normalization_control": {
            "decreasing_word_2_1": "s_(2)",
            "lam_example_4_5_degree": 2,
            "balanced_facet_class": "s_(1)",
            "u_face_18401_class": "s_(2)+s_(1,1)",
        },
        "target_orbit_count": len(records),
        "target_cell_count": sum(record["orbit_size"] for record in records),
        "multiplicity_free_orbit_count": sum(record["multiplicity_free"] for record in records),
        "multiplicity_free_cell_count": sum(record["orbit_size"] for record in records
                                             if record["multiplicity_free"]),
        "record": records,
    }
    (HERE / "rank-three/corank-one-class.json").write_text(json.dumps(answer, indent=2) + "\n")


if __name__ == "__main__":
    main()
