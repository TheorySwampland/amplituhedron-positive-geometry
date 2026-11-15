"""Exact Schubert classes of 31 frozen H1 connected boundary targets.

Run: uv run --no-project sage -python height-boundary-class.py

The input is frozen from height-boundary-catalog.json, marked core
(1,2,3,4,5,D=678), roots 1047543 and 1047039, on 2026-11-15.
The affine Stanley normalization is inherited from corank-one-class.py;
its already completed convention checks are not rerun here.
"""

import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("corank_one_class", HERE / "corank-one-class.py")
CLASS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CLASS)

# core basis mask, original basis mask, bounded affine window, dimension
TARGET = [
    (227839, '0xf03fc07fff', (5, 4, 9, 10, 6, 7, 8, 11), 8),
    (522367, '0x7f1ffc007ff', (5, 4, 10, 6, 9, 7, 8, 11), 8),
    (523255, '0x7f1ffc3ffc7', (5, 4, 9, 6, 11, 7, 8, 10), 8),
    (850415, '0x1c701ffc07fbf', (5, 6, 4, 10, 9, 7, 8, 11), 8),
    (850919, '0x1c701ffc3ff87', (5, 6, 4, 9, 11, 7, 8, 10), 8),
    (971263, '0x1c7e1fb807fff', (6, 4, 5, 10, 9, 7, 8, 11), 8),
    (971767, '0x1c7e1fb83ffc7', (6, 4, 5, 9, 11, 7, 8, 10), 8),
    (1014259, '0x1c7f03fc07fc3', (5, 4, 6, 11, 9, 7, 8, 10), 8),
    (1040894, '0x1c7f1fc007ffe', (5, 3, 6, 10, 9, 7, 8, 12), 8),
    (1041334, '0x1c7f1fc03f8c6', (5, 3, 6, 9, 12, 7, 8, 10), 8),
    (1046711, '0x1c7f1ffc008c7', (5, 4, 6, 10, 11, 7, 8, 9), 8),
    (1047020, '0x1c7f1ffc07fbc', (3, 4, 6, 10, 9, 7, 8, 13), 8),
    (1047520, '0x1c7f1ffc3ff80', (2, 4, 6, 9, 11, 7, 8, 13), 8),
    (64487, '0x1ffc3ff87', (5, 9, 4, 6, 11, 7, 8, 10), 7),
    (227455, '0xf03fc007ff', (5, 4, 10, 9, 6, 7, 8, 11), 7),
    (227827, '0xf03fc07fc3', (5, 4, 9, 11, 6, 7, 8, 10), 7),
    (446591, '0x7e1fb8007ff', (6, 4, 10, 5, 9, 7, 8, 11), 7),
    (447351, '0x7e1fb83f7c7', (6, 4, 9, 5, 11, 7, 8, 10), 7),
    (517046, '0x7f1fc03f8c6', (5, 3, 9, 6, 12, 7, 8, 10), 7),
    (522295, '0x7f1ffc000c7', (5, 4, 10, 6, 11, 7, 8, 9), 7),
    (522348, '0x7f1ffc007bc', (3, 4, 10, 6, 9, 7, 8, 13), 7),
    (523232, '0x7f1ffc3ff80', (2, 4, 9, 6, 11, 7, 8, 13), 7),
    (840175, '0x1c701fb807fbf', (6, 5, 4, 10, 9, 7, 8, 11), 7),
    (840679, '0x1c701fb83ff87', (6, 5, 4, 9, 11, 7, 8, 10), 7),
    (850412, '0x1c701ffc07fbc', (3, 6, 4, 10, 9, 7, 8, 13), 7),
    (938483, '0x1c7e03b807fc3', (6, 4, 5, 11, 9, 7, 8, 10), 7),
    (967166, '0x1c7e1f8007ffe', (6, 3, 5, 10, 9, 7, 8, 12), 7),
    (967606, '0x1c7e1f803f8c6', (6, 3, 5, 9, 12, 7, 8, 10), 7),
    (1013939, '0x1c7f03fc008c3', (5, 4, 6, 11, 10, 7, 8, 9), 7),
    (1014240, '0x1c7f03fc07f80', (2, 4, 6, 11, 9, 7, 8, 13), 7),
    (1040876, '0x1c7f1fc007fbc', (4, 3, 6, 10, 9, 7, 8, 13), 7),
]


def main():
    records = []
    for mask, source_mask, window, dimension in TARGET:
        affine, expansion = CLASS.stanley(window, 3)
        assert affine.length() == 15 - dimension
        target_class = CLASS.truncate(expansion)
        assert target_class
        assert all(sum(term["partition"]) == 12 - dimension for term in target_class)
        record = {
            "core_basis_mask": mask,
            "source_basis_mask_hex": source_mask,
            "affine_permutation": list(window),
            "normalized_affine_window": [int(value) for value in affine],
            "affine_length": int(affine.length()),
            "source_dimension": dimension,
            "image_dimension": dimension,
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
        print(mask, target_class, "multiplicity_free", record["multiplicity_free"], flush=True)

    answer = {
        "marked_core": ["1", "2", "3", "4", "5", "D=678"],
        "root_core_basis_mask": [1047543, 1047039],
        "input_scope": "31 connected normality targets frozen from the initial H1 descendant catalog",
        "method": "Lam affine Stanley function with v(i)=f(i)-3; exact Schur truncation by one height-three column",
        "normalization_reference": "corank-one-class.md and corank-one-class.py",
        "target_count": len(records),
        "multiplicity_free_count": sum(record["multiplicity_free"] for record in records),
        "multiplicity_free_core_basis_mask": [record["core_basis_mask"] for record in records
                                                if record["multiplicity_free"]],
        "record": records,
    }
    (HERE / "rank-three/height-boundary-class.json").write_text(json.dumps(answer, indent=2) + "\n")


if __name__ == "__main__":
    main()
