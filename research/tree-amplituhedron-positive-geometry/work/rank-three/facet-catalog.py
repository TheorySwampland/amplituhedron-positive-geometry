"""Combinatorial rank-three source-phase catalog for n=8, m=4.

Run with uv run python facet-catalog.py.
No numerical rank sampling or symbolic elimination is used.
"""
from collections import Counter
from itertools import combinations, permutations
import json
from pathlib import Path

N, K = 8, 3
ALL = (1 << N) - 1
BASES = list(combinations(range(N), K))
BASE_MASK = [sum(1 << i for i in base) for base in BASES]
BASE_INDEX = {mask: index for index, mask in enumerate(BASE_MASK)}
PAIRS = list(combinations(range(N), 2))
PAIR_CONTAINER = {
    pair: sum(1 << index for index, base in enumerate(BASES)
              if set(pair).issubset(base))
    for pair in PAIRS
}
SINGLE_CONTAINER = [
    sum(1 << index for index, base in enumerate(BASES) if label in base)
    for label in range(N)
]
GALE_ALLOWED = []
for start in range(N):
    ordered = [tuple(sorted((i - start) % N for i in base)) for base in BASES]
    GALE_ALLOWED.append({
        BASE_MASK[index]: sum(1 << other for other, candidate in enumerate(ordered)
                             if all(a <= b for a, b in zip(minimum, candidate)))
        for index, minimum in enumerate(ordered)
    })


def necklace(f):
    result = []
    for start in range(N):
        selected = 0
        for j in range(start - N, start):
            target = f[j % N] + N * (j // N)
            if target >= start:
                selected |= 1 << (target % N)
        assert selected.bit_count() == K
        result.append(selected)
    return tuple(result)


def dimension(f):
    length = sum(f[i] > f[j % N] + N * (j // N)
                 for i in range(N) for j in range(i + 1, i + N + 1))
    return K * (N - K) - length


def rank_three_fiber(mask, neck):
    if any(not mask & container for container in SINGLE_CONTAINER):
        return 0, "loop"
    independent = {pair: bool(mask & container)
                   for pair, container in PAIR_CONTAINER.items()}

    def pair_independent(a, b):
        return a != b and independent[tuple(sorted((a, b)))]

    constraints = {}
    for start in range(N):
        interval = 0
        for size in range(1, N + 1):
            interval |= 1 << ((start + size - 1) % N)
            rank = (neck[start] & interval).bit_count()
            if rank < min(K, size):
                constraints[interval] = rank

    def plane_flat(interval):
        labels = [i for i in range(N) if interval >> i & 1]
        a, b = next(pair for pair in combinations(labels, 2)
                    if independent[pair])
        flat = (1 << a) | (1 << b)
        for c in range(N):
            if c in (a, b):
                continue
            triple = (1 << a) | (1 << b) | (1 << c)
            if not mask >> BASE_INDEX[triple] & 1:
                flat |= 1 << c
        return flat

    line_interval = next((interval for interval, rank in constraints.items()
                          if rank == 1), None)
    if line_interval is not None:
        label = (line_interval & -line_interval).bit_length() - 1
        for interval, rank in constraints.items():
            if rank == 1:
                other = (interval & -interval).bit_length() - 1
                if pair_independent(label, other):
                    return 0, "incompatible_line"
            elif rank == 2 and not plane_flat(interval) >> label & 1:
                return 0, "line_outside_plane"
        return 1, "common_line"
    if not all(independent.values()):
        return 1, "antiparallel"
    planes = {plane_flat(interval) for interval, rank in constraints.items()
              if rank == 2}
    return max(3 - len(planes), 0), f"simple_{len(planes)}_plane"


def enumerate_cells():
    seen_masks = set()
    for permutation in permutations(range(N)):
        wraps = sum(target < i for i, target in enumerate(permutation))
        fixed = [i for i, target in enumerate(permutation) if target == i]
        need = K - wraps
        if not 0 <= need <= len(fixed):
            continue
        for coloops in combinations(fixed, need):
            coloops = set(coloops)
            f = tuple(target + (N if target < i or i in coloops else 0)
                      for i, target in enumerate(permutation))
            assert sum(f[i] - i for i in range(N)) == N * K
            neck = necklace(f)
            mask = (1 << len(BASES)) - 1
            for start in range(N):
                mask &= GALE_ALLOWED[start][neck[start]]
            assert mask and mask not in seen_masks
            seen_masks.add(mask)
            source_dim = dimension(f)
            fiber_dim, fiber_case = rank_three_fiber(mask, neck)
            image_dim = source_dim - fiber_dim
            assert 0 <= image_dim <= 12
            yield {
                "affine_permutation": tuple(value + 1 for value in f),
                "necklace_mask": neck,
                "basis_mask": mask,
                "source_dimension": source_dim,
                "fiber_dimension": fiber_dim,
                "image_dimension": image_dim,
                "fiber_case": fiber_case,
            }


def contained(cell, other):
    return cell["basis_mask"] & other["basis_mask"] == cell["basis_mask"]


def maximal(group):
    result = []
    for cell in sorted(group, key=lambda item: (-item["source_dimension"], item["affine_permutation"])):
        if not any(contained(cell, parent) for parent in result):
            result.append(cell)
    return result


def labels(mask):
    return [i + 1 for i in range(N) if mask >> i & 1]


def physical_supports():
    edges = [{i, (i + 1) % N} for i in range(N)]
    return sorted({tuple(sorted(left | right))
                   for left, right in combinations(edges, 2) if not left & right})


PHYSICAL = physical_supports()
PHYSICAL_FORBIDDEN = [
    sum(1 << index for index, base in enumerate(BASES)
        if not set(base) & set(support))
    for support in PHYSICAL
]


def public(cell):
    mask = cell["basis_mask"]
    nonloops = [i for i in range(N) if mask & SINGLE_CONTAINER[i]]
    parallel = []
    for i in nonloops:
        if any(i in block for block in parallel):
            continue
        parallel.append([j for j in nonloops if j == i or not
                         mask & PAIR_CONTAINER[tuple(sorted((i, j)))]])
    line_flats = set()
    for a, b in combinations(nonloops, 2):
        if not mask & PAIR_CONTAINER[(a, b)]:
            continue
        flat = {a, b}
        for c in nonloops:
            if c in flat:
                continue
            triple = (1 << a) | (1 << b) | (1 << c)
            if not mask >> BASE_INDEX[triple] & 1:
                flat.add(c)
        if sum(bool(set(block) & flat) for block in parallel) >= 3:
            line_flats.add(tuple(sorted(flat)))
    return {
        "id": cell["id"],
        "affine_permutation": cell["affine_permutation"],
        "grassmann_necklace": [labels(value) for value in cell["necklace_mask"]],
        "basis": [[i + 1 for i in base] for index, base in enumerate(BASES)
                  if mask >> index & 1],
        "source_dimension": cell["source_dimension"],
        "fiber_dimension": cell["fiber_dimension"],
        "image_dimension": cell["image_dimension"],
        "fiber_case": cell["fiber_case"],
        "loop": [i + 1 for i in range(N) if i not in nonloops],
        "parallel_class": [[i + 1 for i in block] for block in parallel if len(block) > 1],
        "rank_two_flat_with_three_parallel_classes": [
            [i + 1 for i in flat] for flat in sorted(line_flats)],
        "physical_zero": [[i + 1 for i in support]
                          for support, forbidden in zip(PHYSICAL, PHYSICAL_FORBIDDEN)
                          if not mask & forbidden],
    }


def brief(cell):
    return {key: value for key, value in public(cell).items()
            if key not in ("basis", "grassmann_necklace")}


def main():
    cells = list(enumerate_cells())
    cells.sort(key=lambda item: item["affine_permutation"])
    for index, cell in enumerate(cells):
        cell["id"] = index
    output = {
        "n": N, "k": K, "m": 4,
        "source_cell_count": len(cells),
        "source_dimension_count": dict(sorted(Counter(c["source_dimension"] for c in cells).items())),
        "image_dimension_count": dict(sorted(Counter(c["image_dimension"] for c in cells).items())),
        "facet": [],
    }
    for support in ((0, 1, 2, 3), (0, 1, 3, 4), (0, 1, 4, 5)):
        outside = set(range(N)) - set(support)
        forbidden = sum(1 << index for index, base in enumerate(BASES)
                        if set(base).issubset(outside))
        group = [cell for cell in cells if not cell["basis_mask"] & forbidden]
        phases = maximal(group)
        phase_record = []
        for phase_index, phase in enumerate(phases):
            cover = [c for c in group
                     if c["source_dimension"] == phase["source_dimension"] - 1
                     and contained(c, phase)]
            contracted = [c for c in group if contained(c, phase)
                          and c["fiber_dimension"] > 0]
            boundary_candidate = []
            if phase["image_dimension"] == 11:
                for other_support, other_forbidden in zip(PHYSICAL, PHYSICAL_FORBIDDEN):
                    if other_support == support:
                        continue
                    sub = [c for c in group if contained(c, phase)
                           and not c["basis_mask"] & other_forbidden]
                    top = [c for c in maximal(sub) if c["image_dimension"] == 10]
                    if top:
                        boundary_candidate.append({
                            "additional_support": [i + 1 for i in other_support],
                            "maximal_source_cell_with_ten_dimensional_image": [
                                public(c) for c in top],
                        })
            phase_record.append({
                "phase": phase_index,
                "cell": public(phase),
                "source_codimension_one": [brief(c) for c in cover],
                "source_cover_image_dimension_count": dict(sorted(
                    Counter(c["image_dimension"] for c in cover).items())),
                "maximal_positive_fiber_cell": [
                    public(c) for c in maximal(contracted)],
                "ten_dimensional_physical_boundary_candidate": boundary_candidate,
            })
        common = []
        for left, right in combinations(range(len(phases)), 2):
            sub = [c for c in group if contained(c, phases[left]) and contained(c, phases[right])]
            top = maximal(sub)
            common.append({
                "phase_pair": [left, right],
                "maximal_common_source_cell": [public(c) for c in top],
                "maximum_common_image_dimension": max(c["image_dimension"] for c in sub),
            })
        facet = {
            "support": [i + 1 for i in support],
            "outside": sorted(i + 1 for i in outside),
            "preimage_cell_count": len(group),
            "preimage_source_dimension_count": dict(sorted(Counter(c["source_dimension"] for c in group).items())),
            "preimage_image_dimension_count": dict(sorted(Counter(c["image_dimension"] for c in group).items())),
            "maximal_phase_count": len(phases),
            "phase": phase_record,
            "common_source_frontier": common,
            "all_eleven_dimensional_cell": [brief(c) for c in group if c["image_dimension"] == 11],
        }
        output["facet"].append(facet)
    path = Path(__file__).resolve().parent / "facet-catalog.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: value for key, value in output.items() if key != "facet"}, indent=2))
    for facet in output["facet"]:
        print(json.dumps({
            "support": facet["support"],
            "preimage_cell_count": facet["preimage_cell_count"],
            "maximal_phase": [{
                "phase": p["phase"],
                "id": p["cell"]["id"],
                "affine_permutation": p["cell"]["affine_permutation"],
                "source_dimension": p["cell"]["source_dimension"],
                "fiber_dimension": p["cell"]["fiber_dimension"],
                "image_dimension": p["cell"]["image_dimension"],
                "physical_zero": p["cell"]["physical_zero"],
                "source_cover_image_dimension_count": p["source_cover_image_dimension_count"],
            } for p in facet["phase"]],
            "common": [{
                "phase_pair": common["phase_pair"],
                "maximum_common_image_dimension": common["maximum_common_image_dimension"],
                "maximal_common_cell_dimension": [
                    [c["source_dimension"], c["fiber_dimension"], c["image_dimension"]]
                    for c in common["maximal_common_source_cell"]],
            } for common in facet["common_source_frontier"]],
            "eleven_dimensional_source_cell_count": len(facet["all_eleven_dimensional_cell"]),
        }, indent=2))


if __name__ == "__main__":
    main()
