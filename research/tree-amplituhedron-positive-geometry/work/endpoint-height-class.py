"""Exact classes of 17 frozen H2/H3/H4 normality model representatives.

Run: uv run --no-project sage -python endpoint-height-class.py

Input is the full-parent birational-descendant normality scope of
rank-three/h-catalog.json, frozen on 2026-11-15. It includes the two
parent-only models 7591 and 7597 beyond the fifteen section targets.
Previously checked affine Stanley conventions are reused without reruns.
"""

import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("corank_one_class", HERE / "corank-one-class.py")
CLASS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CLASS)

# Representative ID, model class, source mask, affine window, dimension, member IDs.
TARGET = [
    (6048, 6, '0xfffeffb9ff700', (2, 4, 5, 9, 7, 8, 11, 14), 9,
     (6048, 6166, 10303, 10307, 10411, 10547, 10551, 10570, 10778, 11140, 11152, 11340, 11652, 13960, 14078)),
    (6408, 30, '0x3feffb9ff700', (2, 4, 9, 5, 7, 8, 11, 14), 8,
     (6408, 6434, 7153, 10188, 10194, 10308, 10412, 10522, 10528, 10552, 10571, 10804, 11155, 11364, 11655, 13986, 14102, 14320, 14346, 17615)),
    (6433, 8, '0x3fffffdfff80', (2, 4, 9, 6, 7, 8, 11, 13), 9,
     (6433, 7150, 10162, 10168, 10284, 10393, 11363, 14101, 14345, 17612)),
    (6794, 31, '0xfff0ffb9ff700', (2, 5, 4, 9, 7, 8, 11, 14), 8,
     (6794, 7489, 10413, 10572, 11658)),
    (6903, 9, '0x7dff7fceff9c0', (2, 5, 6, 9, 7, 12, 8, 11), 9,
     (6903, 10908, 11008, 14867, 15305, 17365)),
    (7488, 15, '0xfff0fffdfff80', (2, 6, 4, 9, 7, 8, 11, 13), 9,
     (7488, 10394)),
    (7591, 16, '0xfffeffdfffbc0', (2, 6, 5, 9, 7, 8, 12, 11), 9,
     (7591, 11448)),
    (7592, 17, '0x7dfe7ffefffc0', (2, 6, 5, 9, 7, 11, 8, 12), 9,
     (7592, 17995)),
    (7594, 38, '0x7dfe7fceff9c0', (2, 6, 5, 9, 7, 12, 8, 11), 8,
     (7594, 11466, 18103)),
    (7597, 39, '0xdf7edfdfbfbc0', (2, 6, 5, 9, 8, 7, 12, 11), 8,
     (7597,)),
    (7600, 40, '0x1c7e1ffe3ffc0', (2, 6, 5, 9, 11, 7, 8, 12), 8,
     (7600, 18007)),
    (7604, 62, '0x1c7e1fc63f8c0', (2, 6, 5, 9, 12, 7, 8, 11), 7,
     (7604, 7615, 7618, 18019, 18157)),
    (7610, 42, '0x7dfe03fe07fc0', (2, 6, 5, 11, 7, 9, 8, 12), 8,
     (7610, 18017)),
    (11445, 18, '0x7dfe7fceff9ce', (3, 6, 5, 9, 7, 12, 8, 10), 9,
     (11445, 11460, 18085)),
    (11910, 19, '0xfbecfbdff7bde', (3, 7, 5, 9, 6, 8, 12, 10), 9,
     (11910, 20135, 20600)),
    (11922, 45, '0xfbecfbde03bde', (3, 7, 5, 10, 6, 8, 12, 9), 8,
     (11922, 20138, 20738, 22403)),
    (15201, 22, '0x7dfe03fe07fc3', (4, 6, 5, 11, 7, 9, 8, 10), 9,
     (15201, 17939)),
]


def main():
    records = []
    for identifier, model, source_mask, window, dimension, members in TARGET:
        affine, expansion = CLASS.stanley(window, 3)
        assert affine.length() == 15 - dimension
        target_class = CLASS.truncate(expansion)
        assert target_class
        assert all(sum(term["partition"]) == 12 - dimension for term in target_class)
        record = {
            "representative_source_id": identifier,
            "complex_model_class": model,
            "source_basis_mask_hex": source_mask,
            "affine_permutation": list(window),
            "normalized_affine_window": [int(value) for value in affine],
            "affine_length": int(affine.length()),
            "source_dimension": dimension,
            "image_dimension": dimension,
            "projection_degree": 1,
            "member_id": list(members),
            "parent_only_model": identifier in (7591, 7597),
            "full_schur_expansion": sorted(
                [{"partition": [int(value) for value in partition],
                  "coefficient": int(coefficient)}
                 for partition, coefficient in expansion],
                key=lambda item: item["partition"], reverse=True),
            "image_class": target_class,
            "multiplicity_free": all(term["coefficient"] == 1 for term in target_class),
        }
        records.append(record)
        print(identifier, target_class, "multiplicity_free", record["multiplicity_free"], flush=True)

    answer = {
        "input_scope": "17 frozen full-parent H2/H3/H4 birational-descendant normality model representatives, including parent-only 7591 and 7597",
        "method": "Lam affine Stanley function with v(i)=f(i)-3; exact Schur truncation by one height-three column",
        "normalization_reference": "corank-one-class.md and corank-one-class.py",
        "target_model_count": len(records),
        "target_cell_count": sum(len(record["member_id"]) for record in records),
        "multiplicity_free_model_count": sum(record["multiplicity_free"] for record in records),
        "multiplicity_free_cell_count": sum(len(record["member_id"]) for record in records
                                             if record["multiplicity_free"]),
        "multiplicity_free_representative_source_id": [record["representative_source_id"] for record in records
                                                        if record["multiplicity_free"]],
        "record": records,
    }
    (HERE / "rank-three/endpoint-height-class.json").write_text(json.dumps(answer, indent=2) + "\n")


if __name__ == "__main__":
    main()
