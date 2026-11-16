"""Exact laminar and dual-laminar classification of retained nine-point sources.

Run: uv run python work/nine-middle-generic-normality.py
Reads the retained image-class catalog; no positroid enumeration is repeated.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent
N = 9
ALL = (1 << N) - 1
BASE3 = [sum(1 << i for i in b) for b in combinations(range(N), 3)]
BASE6 = [sum(1 << i for i in b) for b in combinations(range(N), 6)]
INDEX6 = {b: i for i, b in enumerate(BASE6)}


def labels(mask):
    return [i + 1 for i in range(N) if mask >> i & 1]


def bits(mask):
    return [1 << i for i in range(N) if mask >> i & 1]


def cartan_test(vertices, edges):
    index = {v: i for i, v in enumerate(vertices)}
    matrix = [[Fraction(2 * (i == j)) for j in range(len(vertices))]
              for i in range(len(vertices))]
    adjacency = {v: [] for v in vertices}
    for a, b in edges:
        i, j = index[a], index[b]
        matrix[i][j] = matrix[j][i] = -1
        adjacency[a].append(b)
        adjacency[b].append(a)
    pivots = []
    positive = True
    for i in range(len(vertices)):
        pivot = matrix[i][i]
        pivots.append(str(pivot))
        if pivot <= 0:
            positive = False
            break
        for j in range(i + 1, len(vertices)):
            for k in range(i + 1, len(vertices)):
                matrix[j][k] -= matrix[j][i] * matrix[i][k] / pivot
    degree = {v: len(adjacency[v]) for v in vertices}
    branching = [v for v in vertices if degree[v] >= 3]
    arms = []
    dynkin = None
    if positive:
        if not branching:
            dynkin = "A" + str(len(vertices))
        else:
            assert len(branching) == 1 and degree[branching[0]] == 3
            center = branching[0]
            for neighbor in adjacency[center]:
                previous, current, length = center, neighbor, 1
                while degree[current] == 2:
                    following = next(x for x in adjacency[current] if x != previous)
                    previous, current, length = current, following, length + 1
                arms.append(length)
            arms.sort()
            if arms[:2] == [1, 1]:
                dynkin = "D" + str(len(vertices))
            else:
                assert arms in ([1, 2, 2], [1, 2, 3], [1, 2, 4])
                dynkin = "E" + str(len(vertices))
    return {"type": dynkin, "positive_definite_cartan": positive,
            "cartan_ldl_pivots": pivots, "degree": {str(v): degree[v] for v in vertices},
            "branch_arm_length": arms}


def presentation(bases, rank, size=N):
    full = (1 << size) - 1
    ranks = [max((s & b).bit_count() for b in bases) for s in range(full + 1)]
    loops = sum(1 << i for i in range(size) if ranks[1 << i] == 0)
    active = full ^ loops
    circuits = []
    closures = {}
    for c in range(1, full + 1):
        if c & loops or ranks[c] == c.bit_count():
            continue
        if not all(ranks[c ^ e] == c.bit_count() - 1 for e in bits(c)):
            continue
        closure = sum(e for e in bits(active) if ranks[c | e] == ranks[c])
        circuits.append((c, closure))
        closures[closure] = ranks[c]
    crossing = next(((a, b) for a, b in combinations(closures, 2)
                     if a & b and a & b != a and a & b != b), None)
    caps = {a: r for a, r in closures.items() if r < rank}
    if loops:
        caps[loops] = 0
    possible_bases = [sum(1 << i for i in b) for b in combinations(range(size), rank)]
    recovered = {b for b in possible_bases
                 if all((b & a).bit_count() <= r for a, r in caps.items())}
    assert recovered == set(bases)
    if crossing:
        witness = next(((c, d, a, b) for (c, a), (d, b) in combinations(circuits, 2)
                        if c & d and a & b != a and a & b != b), None)
        assert witness is not None
        c, d, a, b = witness
        return {"laminar": False, "loop": labels(loops), "intrinsic_witness": {
            "circuit_1": labels(c), "circuit_2": labels(d),
            "closure_1_without_loops": labels(a), "closure_2_without_loops": labels(b),
            "circuit_intersection": labels(c & d)}, "exact_basis_reconstruction": True,
            "constraint": [{"set": labels(a), "set_mask": a, "rank_bound": r,
                            "defect": a.bit_count() - r}
                           for a, r in sorted(caps.items(), key=lambda item: (item[0].bit_count(), item[0]))]}
    sets = sorted(caps, key=lambda a: (a.bit_count(), a))
    parents = {}
    for a in sets:
        supersets = [b for b in sets if a != b and a & b == a]
        parents[a] = min(supersets, key=lambda b: b.bit_count()) if supersets else 0
    for a in sets:
        children = [b for b in sets if parents[b] == a]
        assert a.bit_count() - caps[a] >= sum(b.bit_count() - caps[b] for b in children)
    roots = [a for a in sets if parents[a] == 0]
    quiver = cartan_test([0] + sets, [(a, parents[a]) for a in sets])
    defect = sum(a.bit_count() - caps[a] for a in roots)
    quiver.update({"central_alpha": rank + 2, "central_beta": 2,
                   "edge": [[a, parents[a]] for a in sets],
                   "maximal_total_defect": defect,
                   "small_total_defect_bound": 3,
                   "small_total_defect_pass": defect <= 3})
    return {"laminar": True, "loop": labels(loops),
            "exact_basis_reconstruction": True, "rank": rank,
            "constraint": [{"set": labels(a), "set_mask": a, "rank_bound": caps[a],
                            "defect": a.bit_count() - caps[a], "parent_mask": parents[a]}
                           for a in sets], "quiver": quiver,
            "dropped_full_rank_closure": [labels(a) for a, r in closures.items() if r == rank]}


def two_line_shape(bases):
    rank = lambda a: max((b & a).bit_count() for b in bases)
    parallel = []
    for i in range(N):
        if any(block >> i & 1 for block in parallel):
            continue
        parallel.append(sum(1 << j for j in range(N) if rank((1 << i) | (1 << j)) == 1))
    if len(parallel) != 5:
        return None
    flats = set()
    for i, j in combinations(range(N), 2):
        a = (1 << i) | (1 << j)
        if rank(a) != 2:
            continue
        flat = sum(1 << k for k in range(N) if rank(a | (1 << k)) == 2)
        if sum(bool(flat & block) for block in parallel) >= 3:
            flats.add(flat)
    if len(flats) != 2:
        return None
    left, right = sorted(flats)
    center = left & right
    if center not in parallel:
        return None
    arms = [[block for block in parallel if block != center and block & flat == block]
            for flat in (left, right)]
    if any(len(arm) != 2 for arm in arms):
        return None
    return {"center": labels(center), "center_weight": center.bit_count(),
            "arm": [[labels(block) for block in arm] for arm in arms],
            "arm_weight": [[block.bit_count() for block in arm] for arm in arms],
            "rank_two_flat": [labels(left), labels(right)],
            "disjoint_supported_line_block": [labels(ALL ^ left), labels(ALL ^ right)]}


data = json.loads((WORK / "nine-middle-image-class.json").read_text())
TRIPLE_MODEL = {
    1047020: [[1, 2, 5, 6], [2, 3, 4, 5], [6, 7, 8, 9]],
    523244: [[1, 2, 3, 4], [1, 2, 5, 6], [6, 7, 8, 9]],
    971767: [[1, 2, 5, 6], [1, 7, 8, 9], [3, 4, 5, 6]],
    971263: [[1, 2, 5, 6], [1, 7, 8, 9], [2, 3, 4, 5]],
}
INCIDENCE_MODEL = {1014259: [3, 4, 5], 522367: [2, 3, 4]}
records = []
for source in data["record"]:
    if source["loop"]:
        continue
    source_mask = int(source["source_basis_mask_hex"], 16)
    bases = [b for i, b in enumerate(BASE3) if source_mask >> i & 1]
    dual_bases = [ALL ^ b for b in bases]
    dual_mask = sum(1 << INDEX6[b] for b in dual_bases)
    direct = presentation(bases, 3)
    dual = presentation(dual_bases, 6)
    direct_dynkin = direct["laminar"] and direct["quiver"]["type"] is not None
    direct_small = direct["laminar"] and direct["quiver"]["small_total_defect_pass"]
    dual_laminar = dual["laminar"]
    raw_generic_match = bool(direct_dynkin or direct_small or dual_laminar)
    coloop_mask = ALL
    for b in bases:
        coloop_mask &= b
    coloop_reduction = None
    coloop_match = False
    if coloop_mask:
        remaining = [i for i in range(N) if not coloop_mask >> i & 1]
        reduced_bases = [sum(1 << j for j, i in enumerate(remaining) if b >> i & 1) for b in bases]
        reduced_rank = 3 - coloop_mask.bit_count()
        reduced = presentation(reduced_bases, reduced_rank, len(remaining))
        coloop_match = reduced["laminar"] and (reduced["quiver"]["type"] is not None or reduced["quiver"]["small_total_defect_pass"])
        coloop_reduction = {"coloop": labels(coloop_mask), "remaining_original_label": [i + 1 for i in remaining],
                            "rank": reduced_rank, "kernel_dimension": 2,
                            "reduced_basis_masks": reduced_bases, "presentation": reduced,
                            "generic_normality_match": bool(coloop_match)}
    generic_match = raw_generic_match or bool(coloop_match)
    all_positive = source["source_dimension"] >= 10 or not source["birational"] and "G/H dependence" in source["image_dimension_proof"]
    additional = None
    additional_generic = None
    core_mask = source["core_basis_mask"]
    two_line = two_line_shape(bases)
    if source["birational"] and source["source_dimension"] == 8 and coloop_mask.bit_count() == 1:
        additional = {"model": "entire Gr(2,6) after quotient by a fixed coloop",
                      "scope": "all positive external data", "normal": True,
                      "rational_singularities": True, "top_form_vanishing": True}
    elif core_mask in TRIPLE_MODEL:
        supports = TRIPLE_MODEL[core_mask]
        for support in supports:
            complement = ALL ^ sum(1 << (i - 1) for i in support)
            assert max((b & complement).bit_count() for b in bases) <= 2
        additional = {"model": "irreducible normal triple-divisor complete intersection",
                      "support": supports, "scope": "all positive external data",
                      "normal": True, "rational_singularities": None,
                      "top_form_vanishing": True, "reference": "three-divisor-irreducibility.md"}
    elif core_mask in INCIDENCE_MODEL:
        support = INCIDENCE_MODEL[core_mask]
        complement = ALL ^ sum(1 << (i - 1) for i in support)
        assert max((b & complement).bit_count() for b in bases) <= 2
        additional = {"model": "three-plane/four-plane incidence positroid",
                      "three_support": support, "four_support": [1, 2, 5, 6],
                      "scope": "all positive external data", "normal": True,
                      "rational_singularities": True, "top_form_vanishing": True}
    elif core_mask == 523255:
        additional = {"model": "residual component of triple 1234/1256/3456",
                      "excluded_component": "Gr(3,L123456)",
                      "exclusion_reason": "nonzero positive H789 combination cannot lie in L123456",
                      "scope": "all positive external data", "normal": True,
                      "rational_singularities": None, "top_form_vanishing": True,
                      "reference": "rank-three-u-closure.md#residual-component-linked-to-a-grassmannian"}
    elif source["birational"] and source["source_dimension"] == 8 and two_line and two_line["center_weight"] == 3:
        additional = {"model": "two-supported-line incidence with support-size sum six",
                      "supported_line_block": two_line["disjoint_supported_line_block"],
                      "scope": "all positive external data", "normal": True,
                      "rational_singularities": True, "top_form_vanishing": True,
                      "reference": "nine-middle-generic-normality.md#center-weight-three"}
    elif source["birational"] and source["source_dimension"] == 8 and two_line and two_line["center_weight"] == 2:
        supports = sorted(two_line["disjoint_supported_line_block"], key=len)
        assert list(map(len, supports)) == [3, 4]
        assert not set(supports[0]) & set(supports[1])
        assert len(set(supports[0]) & {1, 2, 5, 6}) == 1
        assert len(set(supports[1]) & {1, 2, 5, 6}) == 1
        additional = {"model": "center-two three-subspace incidence",
                      "three_support": supports[0], "four_support": supports[1],
                      "third_support": [1, 2, 5, 6], "scope": "all positive external data",
                      "normal": True, "rational_singularities": None, "top_form_vanishing": True,
                      "reference": "nine-middle-center-two.md"}
    elif source["birational"] and source["source_dimension"] == 8 and two_line and two_line["center_weight"] == 1 and sorted(sorted(a) for a in two_line["arm_weight"]) == [[1, 2], [1, 4]]:
        large = next(arm for pair in two_line["arm"] for arm in pair if len(arm) == 4)
        five = sorted(set(range(1, 10)) - set(large))
        three = next(a for a in two_line["disjoint_supported_line_block"] if len(a) == 3)
        assert set(three) <= set(five)
        assert len(set(three) & {1, 2, 5, 6}) == 1
        assert len(set(five) & {1, 2, 5, 6}) == 3
        additional = {"model": "proper Cartier cut of a flag Schubert variety, with a common interval basis",
                      "three_support": three, "five_support": five,
                      "four_support": [1, 2, 5, 6], "scope": "all positive external data",
                      "normal": True, "rational_singularities": True, "top_form_vanishing": True,
                      "reference": "nine-middle-generic-normality.md#center-weight-one-with-a-four-label-arm"}
    elif core_mask == 447296:
        additional_generic = {"model": "generic Schubert section of the six-span residual component",
                              "scope": "generic positive external data", "normal": True,
                              "rational_singularities": None, "top_form_vanishing": True,
                              "reference": "nine-middle-product-section.md"}
    elif source["birational"] and source["source_dimension"] == 8 and two_line and two_line["center_weight"] == 1 and sorted(sorted(a) for a in two_line["arm_weight"]) == [[1, 3], [2, 2]]:
        additional_generic = {"model": "center-one Cartier section of the six-span main component",
                              "center": two_line["center"], "arm": two_line["arm"],
                              "scope": "generic positive external data", "normal": True,
                              "cohen_macaulay": True, "rational_singularities": None,
                              "top_form_vanishing": True,
                              "reference": "nine-middle-center-one.md"}
    elif source["birational"] and source["source_dimension"] == 8 and two_line and two_line["center_weight"] == 1 and sorted(sorted(a) for a in two_line["arm_weight"]) == [[1, 3], [1, 3]]:
        additional = {"model": "center-one two-triple three-subspace incidence",
                      "center": two_line["center"], "arm": two_line["arm"],
                      "scope": "every external matrix with all seven-row minors nonzero",
                      "normal": True, "cohen_macaulay": True,
                      "rational_singularities": None, "top_form_vanishing": True,
                      "generic_rational_singularities": True,
                      "reference": "nine-middle-two-triples.md"}
    row = {"source_basis_mask_hex": hex(source_mask), "dual_basis_mask_hex": hex(dual_mask),
           "source_dimension": source["source_dimension"], "image_dimension": source["image_dimension"],
           "core_basis_mask": source["core_basis_mask"], "affine_permutation": source["affine_permutation"],
           "birational": source["birational"], "noncollapsed_facet_reachable": source["noncollapsed_facet_reachable"],
           "noncollapsed_source_facet": source["noncollapsed_source_facet"],
           "reflection_orbit_key": source["reflection_orbit_key"], "direct": direct, "dual": dual,
           "direct_dynkin": bool(direct_dynkin), "direct_small_defect": bool(direct_small),
           "dual_laminar": dual_laminar, "raw_generic_normality_match": raw_generic_match,
           "coloop_reduction": coloop_reduction, "generic_normality_match": generic_match,
           "previous_all_positive_normality": all_positive,
           "additional_all_positive_normality": additional,
           "additional_generic_normality": additional_generic,
           "five_direction_two_line": two_line,
           "matched_by_either_old_or_generic": generic_match or all_positive or additional is not None or additional_generic is not None}
    if dual_laminar:
        row["dual_supported_intersection_presentation"] = [
            {"set": c["set"], "intersection_lower_bound": c["defect"],
             "complementary_original_rank_upper_bound": 3 - c["defect"]}
            for c in dual["constraint"]]
    records.append(row)


def summary(rows):
    return {"source_count": len(rows), "reflection_orbit_count": len({r["reflection_orbit_key"] for r in rows}),
            "direct_laminar": sum(r["direct"]["laminar"] for r in rows),
            "direct_dynkin": sum(r["direct_dynkin"] for r in rows),
            "direct_small_defect": sum(r["direct_small_defect"] for r in rows),
            "dual_laminar": sum(r["dual_laminar"] for r in rows),
            "raw_generic_matched": sum(r["raw_generic_normality_match"] for r in rows),
            "new_coloop_reduction_matched": sum(r["generic_normality_match"] and not r["raw_generic_normality_match"] for r in rows),
            "generic_matched": sum(r["generic_normality_match"] for r in rows),
            "previous_all_positive_matched": sum(r["previous_all_positive_normality"] for r in rows),
            "additional_all_positive_matched": sum(r["additional_all_positive_normality"] is not None for r in rows),
            "additional_generic_matched": sum(r["additional_generic_normality"] is not None for r in rows),
            "matched_old_or_generic": sum(r["matched_by_either_old_or_generic"] for r in rows),
            "unmatched": sum(not r["matched_by_either_old_or_generic"] for r in rows),
            "dynkin_count": dict(sorted(Counter(r["direct"]["quiver"]["type"] for r in rows if r["direct_dynkin"]).items())),
            "unmatched_dimension_count": dict(sorted(Counter(r["source_dimension"] for r in rows if not r["matched_by_either_old_or_generic"]).items()))}


birational = [r for r in records if r["noncollapsed_facet_reachable"]]
completed = {r["source_basis_mask_hex"] for r in data["record"]
             if r["loop"] and r["noncollapsed_facet_reachable"]}
for row in sorted(birational, key=lambda r: r["source_dimension"]):
    row["normality_and_top_form_vanishing_proved"] = row["matched_by_either_old_or_generic"]
    row["actual_interior_smooth_if_normal_reference"] = "nine-middle-fiber-admissibility.md"
    row["positive_geometry_recursion_complete"] = bool(
        row["normality_and_top_form_vanishing_proved"] and
        all(child in completed for child in row["noncollapsed_source_facet"]))
    if row["positive_geometry_recursion_complete"]:
        completed.add(row["source_basis_mask_hex"])

unmatched = [r for r in birational if not r["matched_by_either_old_or_generic"]]
unmatched_orbits = defaultdict(list)
for row in unmatched:
    unmatched_orbits[row["reflection_orbit_key"]].append(row)
unmatched_representatives = []
for members in unmatched_orbits.values():
    row = min(members, key=lambda r: r["core_basis_mask"])
    bases = [b for i, b in enumerate(BASE3) if int(row["source_basis_mask_hex"], 16) >> i & 1]
    rank = lambda a: max((b & a).bit_count() for b in bases)
    parallel = []
    for i in range(N):
        if any(block >> i & 1 for block in parallel):
            continue
        parallel.append(sum(1 << j for j in range(N) if rank((1 << i) | (1 << j)) == 1))
    flats = set()
    for i, j in combinations(range(N), 2):
        a = (1 << i) | (1 << j)
        if rank(a) != 2:
            continue
        flat = sum(1 << k for k in range(N) if rank(a | (1 << k)) == 2)
        if sum(bool(flat & block) for block in parallel) >= 3:
            flats.add(flat)
    unmatched_representatives.append({
        "source_basis_mask_hex": row["source_basis_mask_hex"],
        "dual_basis_mask_hex": row["dual_basis_mask_hex"],
        "core_basis_mask": row["core_basis_mask"], "source_dimension": row["source_dimension"],
        "orbit_size": len(members), "orbit_source_basis_mask_hex": [r["source_basis_mask_hex"] for r in members],
        "parallel_class": [labels(block) for block in parallel if block.bit_count() >= 2],
        "rank_two_flat_with_three_directions": [labels(flat) for flat in sorted(flats)],
        "five_direction_two_line": row["five_direction_two_line"],
        "direct_laminar": row["direct"]["laminar"], "dual_laminar": row["dual_laminar"]})
unmatched_representatives.sort(key=lambda r: (-r["source_dimension"], r["core_basis_mask"]))
output = {"method": "canonical circuit-closure presentations; exact source and dual basis reconstruction; exact Cartan LDL; retained intrinsic image theorems",
          "scope": "one common nonempty real Zariski-open subset of positive external data",
          "review_status": "complete derivation; independent review pending",
          "kernel_dimension": 2, "all_loop_free_summary": summary(records),
          "birational_recursion_summary": summary(birational),
          "completed_loop_free_positive_geometry_count": sum(r["positive_geometry_recursion_complete"] for r in birational),
          "completed_loop_free_positive_geometry_dimension_count": dict(sorted(Counter(r["source_dimension"] for r in birational if r["positive_geometry_recursion_complete"]).items())),
          "record": records,
          "unmatched_birational": unmatched,
          "unmatched_reflection_representative": unmatched_representatives}
(WORK / "nine-middle-generic-normality.json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({k: output[k] for k in ("all_loop_free_summary", "birational_recursion_summary")}, indent=2))
import runpy
runpy.run_path(str(WORK / "nine-middle-theorem-metadata.py"), run_name="__main__")
