"""Noncollapsed positroid recursion for the shared-endpoint R_5 region.

Run: uv run python work/shared-endpoint-product-catalog.py
Uses the retained six-label positroid enumeration; writes only its own JSON.
"""
from collections import Counter
from itertools import combinations, permutations, product
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE = HERE / "rank-three" / "closure-catalog.py"
spec = importlib.util.spec_from_file_location("retained_positroid_engine", ENGINE)
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)
CORE_BASES = list(combinations(range(6), 3))
BASES = list(combinations(range(8), 3))
BASE_INDEX = {b: i for i, b in enumerate(BASES)}
GROUPS = [(0,), (1,), (2,), (3,), (4,), (5, 6, 7)]
U_GROUPS = [(0,), (1,), (2, 3), (4,), (5,), (6, 7)]
ROOT = sum(1 << i for i, b in enumerate(CORE_BASES)
           if not set(b) <= {0, 1, 2, 3})


def bases(mask):
    return [b for i, b in enumerate(CORE_BASES) if mask >> i & 1]


def rank(bs, labels):
    return max(len(set(b) & set(labels)) for b in bs)


def classes(bs):
    result = []
    for a in range(6):
        if any(a in block for block in result):
            continue
        result.append([b for b in range(6)
                       if a == b or not any(a in t and b in t for t in bs)])
    return result


def expand(mask, groups=GROUPS):
    return sum(1 << BASE_INDEX[tuple(sorted(choice))]
               for base in bases(mask)
               for choice in product(*(groups[i] for i in base)))


def canonical(mask, groups=GROUPS):
    bs = bases(mask)
    cl = classes(bs)
    expanded = [sorted(j for a in block for j in groups[a]) for block in cl]
    simple = {tr for tr in combinations(range(len(cl)), 3)
              if tuple(sorted(cl[j][0] for j in tr)) in bs}
    options = []
    for order in permutations(range(len(cl))):
        weight = tuple(len(expanded[j]) for j in order)
        bit = sum(1 << i for i, tr in enumerate(combinations(range(len(cl)), 3))
                  if tuple(sorted(order[j] for j in tr)) in simple)
        options.append(((weight, bit), [expanded[j] for j in order]))
    return min(options)


def witness(mask, target_mask, target_groups=GROUPS):
    key, left = canonical(mask)
    other, right = canonical(target_mask, target_groups)
    assert key == other
    permutation = [None] * 8
    for source_class, target_class in zip(left, right):
        for a, b in zip(source_class, target_class):
            permutation[a] = b
    transformed = sum(1 << BASE_INDEX[tuple(sorted(permutation[j] for j in b))]
                      for i, b in enumerate(BASES) if expand(mask) >> i & 1)
    assert transformed == expand(target_mask, target_groups)
    return [j + 1 for j in permutation]


def source_fiber(mask):
    """The outer 678 line is always one deficient interval constraint."""
    bs = bases(mask)
    for start in range(8):
        for length in range(1, 8):
            selected = {min((start + j) % 8, 5) for j in range(length)}
            r = rank(bs, selected)
            if r < min(3, length) and rank(bs, selected | {5}) > r:
                return 0
    return 1


def disconnected_data(mask, info):
    if info["component_rank"] != [1, 2]:
        return {}
    bs = bases(mask)
    components = [[j - 1 for j in c] for c in info["core_component"]]
    line = next(c for c in components if rank(bs, c) == 1)
    other = set(range(6)) - set(line)
    return {
        "line_factor_size": sum(len(GROUPS[j]) for j in line),
        "rank_two_class_size": sorted(
            sum(len(GROUPS[j]) for j in block)
            for block in classes(bs) if set(block) <= other),
    }


TRIPLE_SHARED = canonical(0xF79E0)[0]
TWO_PAIRS_SHARED = canonical(0x7FBE0)[0]


def reason(record):
    model = record["model"]
    if record["core_basis_mask"] == ROOT:
        return "normal nine-dimensional Richardson ambient"
    if model == "connected_6_direction_line_pattern_3-4":
        return "Cartier cut of a normal flag Schubert variety"
    if model == "connected_5_direction_line_pattern_3":
        return "Cartier cut of a normal flag Schubert variety"
    if model == "connected_5_direction_line_pattern_3-3":
        key = canonical(record["core_basis_mask"])[0]
        if key == TRIPLE_SHARED:
            return "shared-triple Cartier cut of a normal flag Schubert variety"
        assert key == TWO_PAIRS_SHARED
        return "two-pair Cartier cut of an auxiliary positroid variety"
    if model == "connected_4_direction_line_pattern_":
        return "uniform-four-direction quiver normality theorem"
    if model == "three_rank_one_block_product_proved":
        return "three-block inner-Segre projection theorem"
    if record.get("line_factor_size", 0) >= 2:
        return "disjoint-product theorem p=3,4,5,6"
    assert record.get("line_factor_size") == 1
    if record["source_dimension"] == 7:
        return "fixed-coloop rank-two hypersurface, R1 plus Cartier CM"
    assert record["source_dimension"] == 6
    return "fixed-coloop rank-two three-class Dynkin normality theorem"


def main():
    records = {}
    for mask, core_dimension in engine.core_cells():
        if mask & ROOT != mask:
            continue
        bs = bases(mask)
        if len(set().union(*(set(b) for b in bs))) != 6:
            continue
        info = engine.core_model(mask)
        fiber = source_fiber(mask)
        record = {
            "core_basis_mask": mask,
            "core_basis_mask_hex": hex(mask),
            "source_basis_mask_hex": hex(expand(mask)),
            "source_dimension": core_dimension + 2,
            "fiber_dimension": fiber,
            "image_dimension": core_dimension + 2 - fiber,
            "core_nonbasis": [[j + 1 for j in b] for b in CORE_BASES if b not in bs],
            **info,
        }
        record.update(disconnected_data(mask, info))
        records[mask] = record
    assert len(records) == 87
    reached = {ROOT}
    todo = [ROOT]
    while todo:
        parent = records[todo.pop()]
        for mask, child in records.items():
            if (child["source_dimension"] == parent["source_dimension"] - 1
                    and mask & parent["core_basis_mask"] == mask
                    and child["fiber_dimension"] == 0 and mask not in reached):
                reached.add(mask)
                todo.append(mask)
    assert len(reached) == 77
    u_orbits = json.loads((HERE / "rank-three" / "closure-catalog.json").read_text())["orbit"]
    for mask in reached:
        record = records[mask]
        record["normality_reason"] = reason(record)
        record["noncollapsed_child"] = [hex(m) for m in sorted(reached)
            if records[m]["source_dimension"] == record["source_dimension"] - 1
            and m & mask == m]
        record["contracted_nonloop_source_facet"] = [hex(m) for m, c in records.items()
            if c["source_dimension"] == record["source_dimension"] - 1
            and m & mask == m and c["fiber_dimension"] > 0]
        if record["model"] == "connected_5_direction_line_pattern_3-3":
            representative = 0xF79E0 if canonical(mask)[0] == TRIPLE_SHARED else 0x7FBE0
            record["normality_model_reference"] = hex(representative)
            record["permutation_to_normality_model"] = witness(mask, representative)
        if record["model"].startswith("connected_5_direction"):
            record["balanced_U_complex_isomorphism"] = [
                {"id": u["id"],
                 "permutation_source_to_U": witness(mask, u["core_basis_mask"], U_GROUPS)}
                for u in u_orbits
                if canonical(mask)[0] == canonical(u["core_basis_mask"], U_GROUPS)[0]
            ]
    result = {
        "root_core_basis_mask_hex": hex(ROOT),
        "source_parallel_block": [6, 7, 8],
        "source_rank_two_block": [1, 2, 3, 4],
        "loop_free_source_descendant_count": len(records),
        "reachable_birational_count": len(reached),
        "reachable_dimension_count": dict(sorted(Counter(
            records[m]["source_dimension"] for m in reached).items())),
        "normality_model_count": dict(sorted(Counter(
            records[m]["normality_reason"] for m in reached).items())),
        "all_reachable_image_normality_proved": True,
        "record": [records[m] for m in sorted(reached,
                    key=lambda x: (-records[x]["source_dimension"], x))],
    }
    target = HERE / "shared-endpoint-product-catalog.json"
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "record"}, indent=2))


if __name__ == "__main__":
    main()
