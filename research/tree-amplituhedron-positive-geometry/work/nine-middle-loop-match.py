# /// script
# dependencies = ["networkx==3.5"]
# ///
"""Match one-loop nine-point middle descendants to retained eight-point models.

This reads existing catalogs. It does not rerun source enumeration or a depth
certificate, and never uses a corank-one fiber rule on nine active labels.
"""

from collections import Counter, defaultdict
import importlib.util
from itertools import combinations
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("retained_h_match", WORK / "rank-three/h-catalog.py")
match = importlib.util.module_from_spec(spec)
spec.loader.exec_module(match)
BASE9 = list(combinations(range(9), 3))
BASE8 = list(combinations(range(8), 3))
INDEX8 = {b: i for i, b in enumerate(BASE8)}


def reduced_mask(mask, deleted):
    labels = [i for i in range(9) if i != deleted]
    relabel = {old: new for new, old in enumerate(labels)}
    return sum(
        1 << INDEX8[tuple(relabel[i] for i in b)]
        for j, b in enumerate(BASE9) if mask >> j & 1
    )


def necklace(mask):
    bases = [b for j, b in enumerate(BASE8) if mask >> j & 1]
    return tuple(
        sum(1 << i for i in min(bases, key=lambda b: tuple(sorted((j - start) % 8 for j in b))))
        for start in range(8)
    )


known = []
def add(mask, reference, source):
    known.append({"mask": mask, "reference": reference, "source": source})


h = json.loads((WORK / "rank-three/h-catalog.json").read_text())
for record in h["complex_model"]:
    if record["known_normality"]:
        add(int(record["basis_mask_hex"], 16), record["normality_reference"],
            {"catalog": "rank-three/h-catalog.json", "id": record["representative_source_id"]})
u = json.loads((WORK / "rank-three/closure-catalog.json").read_text())
for record in u["orbit"]:
    if record["normality_known"]:
        mask = match.expand(record["core_basis_mask"], [(0,), (1,), (2, 3), (4,), (5,), (6, 7)])
        add(mask, "rank-three-closure-catalog.md",
            {"catalog": "rank-three/closure-catalog.json", "id": record["id"]})
for filename, field, reference in (
    ("shared-endpoint-product-catalog.json", "record", "shared-endpoint-product.md"),
    ("rank-three/height-boundary-catalog.json", "cell", "rank-three-height-boundary.md"),
):
    data = json.loads((WORK / filename).read_text())
    for record in data[field]:
        add(int(record["source_basis_mask_hex"], 16), reference,
            {"catalog": filename, "core_basis_mask": record["core_basis_mask"]})

# This ambient is the ten-dimensional Schubert B12345. Its full recursive
# positivity is assembled from the ten exact facets in the companion note.
middle8 = match.expand(1047551, [(0,), (1,), (2,), (3,), (4,), (5, 6, 7)])
add(middle8, "nine-mixed-middle-recursion.md#the-eight-point-endpoint-tile",
    {"model": "eight-point H1 middle Schubert ambient"})
by_hash = defaultdict(list)
for record in known:
    by_hash[match.shape(record["mask"])["hash"]].append(record)

source = json.loads((WORK / "nine-middle-catalog.json").read_text())
records = []
cache = {}
for cell in source["cell"]:
    if len(cell["loop"]) != 1:
        continue
    deleted = cell["loop"][0] - 1
    mask = reduced_mask(int(cell["source_basis_mask_hex"], 16), deleted)
    fiber, fiber_case = match.engine.rank_three_fiber(mask, necklace(mask))
    row = {"source_basis_mask_hex": cell["source_basis_mask_hex"], "loop": deleted + 1,
           "reduced_eight_row_basis_mask_hex": hex(mask),
           "source_dimension": cell["source_dimension"], "fiber_dimension": fiber,
           "image_dimension": cell["source_dimension"] - fiber, "fiber_case": fiber_case}
    if fiber:
        row["normality_match"] = None
    else:
        if mask not in cache:
            family = match.known_family(mask)
            answer = None
            if family:
                answer = {"family": family[0], "reference": family[1],
                          "permutation_to_model": list(range(1, 9))}
            else:
                for model in by_hash[match.shape(mask)["hash"]]:
                    permutation = match.iso(mask, model["mask"])
                    if permutation:
                        answer = {"reference": model["reference"], "model": model["source"],
                                  "model_basis_mask_hex": hex(model["mask"]),
                                  "permutation_to_model": permutation}
                        break
            cache[mask] = answer
        row["normality_match"] = cache[mask]
    records.append(row)

summary = {
    "one_loop_source_count": len(records),
    "birational_count": sum(r["fiber_dimension"] == 0 for r in records),
    "positive_fiber_count": sum(r["fiber_dimension"] > 0 for r in records),
    "matched_birational_count": sum(r["normality_match"] is not None for r in records),
    "unmatched_birational_count": sum(r["fiber_dimension"] == 0 and r["normality_match"] is None for r in records),
    "birational_dimension_count": dict(sorted(Counter(r["source_dimension"] for r in records if r["fiber_dimension"] == 0).items())),
}
output = {"summary": summary, "record": records,
          "unmatched": [r for r in records if r["fiber_dimension"] == 0 and r["normality_match"] is None]}
(WORK / "nine-middle-loop-match.json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps(summary, indent=2))
