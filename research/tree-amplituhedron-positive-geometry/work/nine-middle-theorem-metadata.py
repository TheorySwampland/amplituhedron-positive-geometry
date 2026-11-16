"""Refresh theorem metadata from retained records; no source enumeration.

Run after nine-middle-generic-normality.py. The original source, basis, and
dimension records remain unchanged. This script checks graph closure only.
"""

from collections import Counter
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent


def refresh():
    catalog = json.loads((WORK / "nine-middle-catalog.json").read_text())
    images = json.loads((WORK / "nine-middle-image-class.json").read_text())
    normality = json.loads((WORK / "nine-middle-generic-normality.json").read_text())
    source = {r["source_basis_mask_hex"]: r for r in images["record"]}
    rows = [r for r in normality["record"] if r["noncollapsed_facet_reachable"]]
    assert len(rows) == 166
    assert all(r["normality_and_top_form_vanishing_proved"] for r in rows)
    assert all(r["positive_geometry_recursion_complete"] for r in rows)
    completed = {m for m, r in source.items() if r["loop"] and r["noncollapsed_facet_reachable"]}
    for row in sorted(rows, key=lambda r: r["source_dimension"]):
        assert all(m in completed for m in row["noncollapsed_source_facet"])
        completed.add(row["source_basis_mask_hex"])
    assert len(completed) == 10437
    assert catalog["source_root_basis_mask_hex"] in completed
    theorem = {
        "status": "full middle-tile positive geometry proved; independent review pending",
        "scope": "one common nonempty real Zariski-open subset of positive 9-by-7 external data",
        "reference": "nine-mixed-middle-recursion.md#complete-generic-middle-tile-theorem",
        "normality_and_top_form_reference": "nine-middle-generic-normality.md",
        "actual_interior_reference": "nine-middle-fiber-admissibility.md",
        "boundary_and_unit_residue_reference": "higher-corank-birational.md",
        "source_descendant_count": 10529,
        "completed_birational_pair_count": len(completed),
        "completed_loop_containing_pair_count": len(completed) - len(rows),
        "completed_loop_free_pair_count": len(rows),
        "completed_loop_free_dimension_count": dict(sorted(Counter(r["source_dimension"] for r in rows).items())),
        "unmatched_loop_free_normality_or_top_form_count": 0,
        "full_mixed_phase_strict_gluing_inferred": False,
    }
    for name, document in (("nine-middle-catalog.json", catalog),
                           ("nine-middle-image-class.json", images),
                           ("nine-middle-generic-normality.json", normality)):
        document["generic_positive_geometry_theorem"] = theorem
        if name == "nine-middle-catalog.json":
            document["image_recursion_status"] = "all 10437 birational descendants complete for generic positive data; independent review pending"
        (WORK / name).write_text(json.dumps(document, indent=2) + "\n")
    print(json.dumps(theorem, indent=2))


if __name__ == "__main__":
    refresh()
