# /// script
# dependencies = ["networkx==3.5"]
# ///
"""Image dimensions for the nine-point middle source by recovered compression.

The corank-one rule is applied only after a source loop is deleted or G34 is
compressed. Nine G/H-dependent cases use the coloop calculation in the note.
"""

from collections import Counter, deque
import importlib.util
from itertools import combinations
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("retained_h_dimension", WORK / "rank-three/h-catalog.py")
match = importlib.util.module_from_spec(spec)
spec.loader.exec_module(match)
BASE8 = list(combinations(range(8), 3))
CORE = list(combinations(range(6), 3))


def necklace(mask):
    bases = [b for i, b in enumerate(BASE8) if mask >> i & 1]
    return tuple(sum(1 << i for i in min(bases, key=lambda b: tuple(sorted((j - start) % 8 for j in b))))
                 for start in range(8))


source = json.loads((WORK / "nine-middle-catalog.json").read_text())
one_loop = {r["source_basis_mask_hex"]: r for r in json.loads((WORK / "nine-middle-loop-match.json").read_text())["record"]}
records = []
for cell in source["cell"]:
    row = dict(cell)
    if len(cell["loop"]) >= 2:
        fiber, proof = 0, "invertible supporting external map on at most seven rows"
    elif cell["loop"]:
        fiber = one_loop[cell["source_basis_mask_hex"]]["fiber_dimension"]
        proof = "retained corank-one theorem after deleting the unique loop"
    else:
        dependent = not any(cell["core_basis_mask"] >> i & 1 for i, b in enumerate(CORE) if {2, 5} <= set(b))
        if not dependent:
            reduced = match.expand(cell["core_basis_mask"], [(0,), (1,), (2,), (3,), (4,), (5, 6, 7)])
            fiber, case = match.engine.rank_three_fiber(reduced, necklace(reduced))
            proof = "recovered G split plus retained eight-row rule: " + case
            row["compressed_eight_row_basis_mask_hex"] = hex(reduced)
        else:
            assert len(cell["coloop"]) in (1, 2)
            image = 4 if len(cell["coloop"]) == 2 else 5
            fiber = cell["source_dimension"] - image
            assert fiber in (1, 2)
            proof = "G/H dependence: fixed coloop residual interval or cyclic polytope"
    row["fiber_dimension"] = fiber
    row["image_dimension"] = cell["source_dimension"] - fiber
    row["image_dimension_proof"] = proof
    records.append(row)

by_mask = {r["source_basis_mask_hex"]: r for r in records}
root = source["source_root_basis_mask_hex"]
reached = {root}
queue = deque([root])
while queue:
    mask = queue.popleft()
    row = by_mask[mask]
    assert row["fiber_dimension"] == 0
    for child in row["source_facet_basis_mask_hex"]:
        if by_mask[child]["fiber_dimension"] == 0 and child not in reached:
            reached.add(child)
            queue.append(child)
for row in records:
    row["noncollapsed_facet_reachable"] = row["source_basis_mask_hex"] in reached
    row["noncollapsed_source_facet"] = [m for m in row["source_facet_basis_mask_hex"]
                                        if by_mask[m]["fiber_dimension"] == 0]
    row["birational"] = row["fiber_dimension"] == 0

loop_free_orbits = {r["reflection_orbit_key"]: r for r in records
                    if not r["loop"] and r["noncollapsed_facet_reachable"]}
summary = {
    "source_count": len(records),
    "birational_source_count": sum(r["birational"] for r in records),
    "noncollapsed_facet_reachable_count": len(reached),
    "birational_sources_outside_recursion": sum(r["birational"] and not r["noncollapsed_facet_reachable"] for r in records),
    "loop_free_source_count": sum(not r["loop"] for r in records),
    "loop_free_birational_count": sum(not r["loop"] and r["birational"] for r in records),
    "loop_free_reachable_count": sum(not r["loop"] and r["noncollapsed_facet_reachable"] for r in records),
    "loop_free_reachable_reflection_orbit_count": len(loop_free_orbits),
    "loop_free_reachable_reflection_orbit_dimension_count": dict(sorted(Counter(r["source_dimension"] for r in loop_free_orbits.values()).items())),
    "loop_free_reachable_dimension_count": dict(sorted(Counter(r["source_dimension"] for r in records if not r["loop"] and r["noncollapsed_facet_reachable"]).items())),
    "loop_free_fiber_dimension_count": dict(sorted(Counter(r["fiber_dimension"] for r in records if not r["loop"]).items())),
}
output = {"summary": summary, "record": records}
(WORK / "nine-middle-image-class.json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps(summary, indent=2))
if (WORK / "nine-middle-generic-normality.json").exists():
    import runpy
    runpy.run_path(str(WORK / "nine-middle-theorem-metadata.py"), run_name="__main__")
