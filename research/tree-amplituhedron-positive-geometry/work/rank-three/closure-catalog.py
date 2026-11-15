"""Dimension-preserving U recursion and relative complex fiber catalog.

Uses the retained 302-cell core catalog; additionally expands looped six-label
cores to inspect whole-pair-zero strata. No symbolic elimination is used.
Run: uv run python closure-catalog.py
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = json.loads((HERE / "core-catalog.json").read_text())
CORE_BASES = list(combinations(range(6), 3))
CORE_INDEX = {base: i for i, base in enumerate(CORE_BASES)}
BASES = list(combinations(range(8), 3))
BASE_MASKS = [sum(1 << i for i in base) for base in BASES]
BASE_INDEX = {mask: i for i, mask in enumerate(BASE_MASKS)}
PAIR_MASK = {pair: sum(1 << i for i, base in enumerate(BASES) if set(pair) <= set(base))
             for pair in combinations(range(8), 2)}
SINGLE_MASK = [sum(1 << i for i, base in enumerate(BASES) if a in base) for a in range(8)]
ORIGINAL_GROUPS = [(0,), (1,), (2, 3), (4,), (5,), (6, 7)]
SYMMETRY = [tuple(range(6)), tuple((i + 3) % 6 for i in range(6)),
            tuple((1 - i) % 6 for i in range(6)),
            tuple((4 - i) % 6 for i in range(6))]
INTERVALS = [(start, size, sum(1 << ((start + d) % 8) for d in range(size)))
             for start in range(8) for size in range(1, 8)]
ORIGINAL_TARGET_PROOF = {
    **{i: "rank-three-six-direction.md" for i in (10780,19055,21018,21002)},
    **{i: "rank-three-eight-image.md" for i in (11349,18413,18427,18683,19061,21008)},
    **{i: "five-direction-model.md" for i in (19071,23092)},
    **{i: "rank-three-two-line.md" for i in (10806,11373,12515,19065,21012,21026,23104)},
    **{i: "rank-three-two-line-cm.md" for i in (19073,23094)},
}


def transform(mask, perm):
    return sum(1 << CORE_INDEX[tuple(sorted(perm[j] for j in base))]
               for i, base in enumerate(CORE_BASES) if mask >> i & 1)


def core_cells():
    n = 6
    subsets = [sum(1 << x for x in b) for b in CORE_BASES]
    allowed = []
    for start in range(n):
        order = [tuple(sorted((x - start) % n for x in b)) for b in CORE_BASES]
        allowed.append({
            subsets[i]: sum(1 << j for j, candidate in enumerate(order)
                            if all(x <= y for x, y in zip(minimum, candidate)))
            for i, minimum in enumerate(order)
        })
    for perm in permutations(range(n)):
        wraps = sum(x < i for i, x in enumerate(perm))
        fixed = [i for i, x in enumerate(perm) if x == i]
        if not 0 <= 3 - wraps <= len(fixed):
            continue
        for coloops in combinations(fixed, 3 - wraps):
            f = [x + (n if x < i or i in coloops else 0) for i, x in enumerate(perm)]
            necklace = []
            for start in range(n):
                necklace.append(sum(1 << ((f[j % n] + n*(j//n)) % n)
                                    for j in range(start-n, start)
                                    if f[j % n] + n*(j//n) >= start))
            mask = (1 << 20) - 1
            for start in range(n):
                mask &= allowed[start][necklace[start]]
            length = sum(f[i] > f[j % n] + n*(j//n)
                         for i in range(n) for j in range(i+1, i+n+1))
            yield mask, 9 - length


def source_necklace(mask):
    available = [base for i, base in enumerate(BASES) if mask >> i & 1]
    result = []
    for start in range(8):
        best = min(available, key=lambda b: tuple(sorted((i-start) % 8 for i in b)))
        result.append(sum(1 << i for i in best))
    return result


def make_source(core_mask, core_dimension, groups):
    mask = 0
    for index, base in enumerate(CORE_BASES):
        if core_mask >> index & 1:
            for choice in product(*(groups[i] for i in base)):
                mask |= 1 << BASE_INDEX[sum(1 << j for j in choice)]
    loops = [i for i in range(8) if not mask & SINGLE_MASK[i]]
    neck = source_necklace(mask)
    ranks = [(neck[start] & interval).bit_count() for start, _, interval in INTERVALS]
    source_dim = core_dimension + sum(len(groups[i]) == 2 for i in (2, 5))
    fiber = 0 if loops else LOOP_FREE[core_mask]["fiber_dimension"]
    return {"basis_mask": mask, "core_basis_mask": core_mask, "source_dimension": source_dim,
            "fiber_dimension": fiber, "image_dimension": source_dim-fiber,
            "loop": loops, "interval_rank": ranks}


def expand_all_source():
    result = {}
    count = 0
    for core_mask, core_dimension in core_cells():
        count += 1
        nonloop = {j for i, b in enumerate(CORE_BASES) if core_mask >> i & 1 for j in b}
        choices = []
        for j, block in enumerate(ORIGINAL_GROUPS):
            if j not in nonloop:
                choices.append([()])
            elif len(block) == 1:
                choices.append([block])
            else:
                choices.append([(block[0],), (block[1],), block])
        for groups in product(*choices):
            record = make_source(core_mask, core_dimension, groups)
            assert record["basis_mask"] not in result
            result[record["basis_mask"]] = record
    return result, count


def subset(left, right):
    return left & right == left


def source_span_cache(cell):
    mask = cell["basis_mask"]
    nonloops = {i for i in range(8) if mask & SINGLE_MASK[i]}
    independent = {pair: bool(mask & container) for pair, container in PAIR_MASK.items()}
    spans = []
    for (_, _, interval), rank in zip(INTERVALS, cell["interval_rank"]):
        labels = [i for i in nonloops if interval >> i & 1]
        if rank == 0:
            spans.append((0, 0))
        elif rank == 1:
            pivot = labels[0]
            flat = sum(1 << j for j in range(8) if j not in nonloops or j == pivot
                       or not independent[tuple(sorted((j, pivot)))])
            spans.append((1, flat))
        elif rank == 2:
            a, b = next(pair for pair in combinations(labels, 2) if independent[pair])
            flat = (1 << a) | (1 << b)
            for j in range(8):
                if j in (a, b):
                    continue
                triple = (1 << a) | (1 << b) | (1 << j)
                if not mask >> BASE_INDEX[triple] & 1:
                    flat |= 1 << j
            spans.append((2, flat))
        else:
            spans.append((3, 255))
    cell["interval_span"] = spans


def relative_fiber(parent, child):
    active = [(rank, span) for (_, size, _), bound, (rank, span)
              in zip(INTERVALS, parent["interval_rank"], child["interval_span"])
              if rank == bound and bound < min(3, size)]
    if any(rank == 0 for rank, _ in active):
        return 0
    lines = {span for rank, span in active if rank == 1}
    if lines:
        if len(lines) > 1:
            return 0
        line = next(iter(lines))
        return int(all(line & span == line for rank, span in active if rank == 2))
    planes = {span for rank, span in active if rank == 2}
    return max(3-len(planes), 0)


def maximal(records):
    result = []
    for cell in sorted(records, key=lambda x: -x["source_dimension"]):
        if not any(subset(cell["basis_mask"], other["basis_mask"]) for other in result):
            result.append(cell)
    return result


def brief(cell):
    return {"source_basis_mask_hex": hex(cell["basis_mask"]),
            "core_basis_mask": cell["core_basis_mask"],
            "source_dimension": cell["source_dimension"],
            "fiber_dimension": cell["fiber_dimension"],
            "image_dimension": cell["image_dimension"],
            "loop": [i+1 for i in cell["loop"]],
            "whole_marked_pair_zero": [name for name, pair in (("A=34", {2,3}), ("B=78", {6,7}))
                                      if pair <= set(cell["loop"])]}


def core_model(mask):
    available = [b for i, b in enumerate(CORE_BASES) if mask >> i & 1]
    parents = list(range(6))
    def root(a):
        while parents[a] != a: a = parents[a]
        return a
    for a,b in combinations(range(6),2):
        for base in available:
            if a in base and b not in base:
                moved = tuple(sorted((set(base)-{a})|{b}))
                if mask >> CORE_INDEX[moved] & 1:
                    parents[root(a)] = root(b)
                    break
    components = defaultdict(list)
    for a in range(6): components[root(a)].append(a)
    ranks = sorted(max(len(set(base)&set(comp)) for base in available)
                   for comp in components.values())
    parallel = []
    for a in range(6):
        if any(a in block for block in parallel):continue
        parallel.append([b for b in range(6) if b==a or not any(a in base and b in base for base in available)])
    flats = set()
    for a,b in combinations(range(6),2):
        if not any(a in base and b in base for base in available):continue
        flat={a,b}
        for c in range(6):
            if c in flat:continue
            if not mask >> CORE_INDEX[tuple(sorted((a,b,c)))] & 1:flat.add(c)
        class_count=sum(bool(set(block)&flat) for block in parallel)
        if class_count>=3:flats.add(tuple(sorted(flat)))
    line_pattern=sorted(sum(bool(set(block)&set(flat)) for block in parallel) for flat in flats)
    if ranks == [1,1,1]:
        model="three_rank_one_block_product_proved"
    elif ranks == [1,2]:
        model=f"line_times_rank_two_{len(parallel)-1}_direction"
    else:
        model=f"connected_{len(parallel)}_direction_line_pattern_"+"-".join(map(str,line_pattern))
    result={"model":model,"component_rank":ranks,
            "projective_direction_count":len(parallel),"line_size_pattern":line_pattern,
            "core_component":[[i+1 for i in comp] for comp in components.values()]}
    if ranks == [1,2]:
        line=next(comp for comp in components.values()
                  if max(len(set(base)&set(comp)) for base in available)==1)
        rest=set(range(6))-set(line)
        result["line_factor_size"]=sum(len(ORIGINAL_GROUPS[i]) for i in line)
        result["rank_two_class_size"]=sorted(
            sum(len(ORIGINAL_GROUPS[i]) for i in block)
            for block in parallel if set(block)<=rest)
    return result


def normality_reason(record):
    if record["model"]=="three_rank_one_block_product_proved":
        return "three-block inner-Segre projection theorem"
    if record["model"]=="connected_4_direction_line_pattern_":
        return "uniform-four-class quiver theorem"
    if record["source_dimension"]==10:
        return "normal irreducible two-physical-divisor intersection"
    if record.get("line_factor_size",0)>=2:
        return "disjoint interval rank-two/rank-one product theorem"
    if record["source_dimension"]==6:
        a=record.get("line_factor_size")
        parts=record.get("rank_two_class_size",[])
        if a is not None and a>=2 and parts.count(1)>=2:
            return "auxiliary-coordinate flag incidence positroid"
        if a==1 and parts in ([1,2,4],[1,3,3]):
            return "fixed-coloop quotient to rank-two Schubert incidence"
    if record.get("line_factor_size")==1:
        if record["source_dimension"]==6:
            return "fixed-coloop quotient and rank-two three-class Dynkin theorem"
        if record["source_dimension"]==7:
            return "fixed-coloop quotient to an R1 hypersurface"
        if record["source_dimension"]==8:
            return "fixed-coloop quotient onto the smooth Grassmannian"
    if record["source_dimension"]==9:
        return "nine-dimensional complete-intersection/linkage or positroid theorem"
    if record["id"] in (10780,19055,21018,21002):
        return "six-direction incidence/Cartier-section Cohen-Macaulay theorem"
    if record["id"] in (11349,18413,18427,18683,19061,19071,21008,23092):
        return "five-direction eight-dimensional positroid/linkage/flag-collapse theorem"
    if record["id"] in (10806,11373,12515,19065,21012,21026,23104):
        return "weighted two-line configuration normality theorem"
    if record["id"] in (19073,23094):
        return "complete 35-chart exact Cohen-Macaulay certificate and R1 theorem"
    return None


LOOP_FREE = {}
for orbit in OLD["all_orbit"]:
    for mask in {transform(orbit["core_basis_mask"], perm) for perm in SYMMETRY}:
        LOOP_FREE[mask] = orbit


def main():
    all_source, core_count = expand_all_source()
    for cell in all_source.values():source_span_cache(cell)
    loop_free_source={cell["core_basis_mask"]:cell for cell in all_source.values() if not cell["loop"]}
    assert len(loop_free_source)==302
    nonloop_edges={}
    for mask,parent in loop_free_source.items():
        nonloop_edges[mask]=[childmask for childmask,child in loop_free_source.items()
                            if child["source_dimension"]==parent["source_dimension"]-1
                            and subset(childmask,mask)]
    roots=[mask for mask,cell in loop_free_source.items() if cell["source_dimension"]==10]
    reached=set(roots); todo=list(roots)
    while todo:
        mask=todo.pop()
        for childmask in nonloop_edges[mask]:
            if LOOP_FREE[childmask]["fiber_dimension"]==0 and childmask not in reached:
                reached.add(childmask);todo.append(childmask)
    orbit_record=[]
    for orbit in OLD["all_orbit"]:
        if orbit["fiber_dimension"] or orbit["source_dimension"]==11:continue
        mask=orbit["core_basis_mask"];parent=loop_free_source[mask]
        descendants=[c for c in all_source.values() if subset(c["basis_mask"],parent["basis_mask"])]
        facets=[c for c in descendants if c["source_dimension"]==parent["source_dimension"]-1]
        contracting=[c for c in facets if c["fiber_dimension"]>0]
        jumps=[]
        for child in descendants:
            relative=relative_fiber(parent,child)
            if relative>0:
                item=brief(child);item["relative_complex_fiber_dimension"]=relative
                jumps.append((child,item))
        maximal_jump=[next(item for c,item in jumps if c is child)
                      for child in maximal([c for c,_ in jumps])]
        counts=Counter((item["relative_complex_fiber_dimension"],item["image_dimension"]) for _,item in jumps)
        record={key:orbit[key] for key in ("id","orbit_size","core_basis_mask","source_dimension",
                                          "physical_zero","parallel_class","rank_two_flat_with_three_parallel_classes")}
        record.update(core_model(mask))
        record["normality_reason"]=normality_reason(record)
        record["normality_known"]=record["normality_reason"] is not None
        record["source_facet_count"]=len(facets)
        record["loop_source_facet_count"]=sum(bool(c["loop"])for c in facets)
        record["loop_free_source_facet_count"]=sum(not c["loop"]for c in facets)
        record["contracting_source_facet"]=[brief(c) for c in contracting]
        record["dimension_preserving_nonloop_child_orbit"]=sorted({
            LOOP_FREE[ch]["id"] for ch in nonloop_edges[mask] if LOOP_FREE[ch]["fiber_dimension"]==0})
        record["relative_complex_fiber_maximum"]=max((item["relative_complex_fiber_dimension"] for _,item in jumps),default=0)
        record["relative_complex_jump_source_stratum_count"]=len(jumps)
        record["maximal_relative_complex_jump_source_stratum"]=maximal_jump
        record["relative_complex_jump_dimension_count"]=[
            {"complex_fiber_dimension":r,"image_dimension":image,"source_cell_count":count}
            for (r,image),count in sorted(counts.items())]
        orbit_record.append(record)
    by_id={record["id"]:record for record in orbit_record}
    for record in sorted(orbit_record,key=lambda x:x["source_dimension"]):
        record["positive_geometry_proved"]=(record["normality_known"] and all(
            by_id[child]["positive_geometry_proved"]
            for child in record["dimension_preserving_nonloop_child_orbit"]))
    covers=[]
    for orbit in OLD["all_orbit"]:
        if not orbit["fiber_dimension"]:continue
        parent=loop_free_source[orbit["core_basis_mask"]]
        e=parent["image_dimension"]
        candidates=[c for c in all_source.values() if subset(c["basis_mask"],parent["basis_mask"])
                    and c["source_dimension"]==e and c["fiber_dimension"]==0]
        covers.append({
            "contracting_cell_id":orbit["id"],"orbit_size":orbit["orbit_size"],
            "source_dimension":parent["source_dimension"],"image_dimension":e,
            "birational_full_image_source_cover_count":len(candidates),
            "loop_cover_count":sum(bool(c["loop"])for c in candidates),
            "loop_free_cover_count":sum(not c["loop"]for c in candidates),
            "source_cover":[brief(c)for c in candidates]})
    model_count=defaultdict(lambda:{"orbit_count":0,"cell_count":0,"contracting_facet_orbit_count":0})
    for record in orbit_record:
        value=model_count[record["model"]]
        value["orbit_count"]+=1;value["cell_count"]+=record["orbit_size"]
        value["contracting_facet_orbit_count"]+=bool(record["contracting_source_facet"])
    result={
        "six_label_core_cell_count":core_count,
        "balanced_source_descendant_count":len(all_source),
        "birational_loop_free_U_closure_cell_count":len(reached),
        "birational_loop_free_U_closure_orbit_count":len(orbit_record),
        "reachable_dimension_count":dict(sorted(Counter(LOOP_FREE[m]["source_dimension"] for m in reached).items())),
        "contracting_source_facet_parent_cell_count":sum(r["orbit_size"] for r in orbit_record if r["contracting_source_facet"]),
        "contracting_source_facet_parent_orbit_count":sum(bool(r["contracting_source_facet"])for r in orbit_record),
        "known_normality_orbit_count":sum(r["normality_known"]for r in orbit_record),
        "known_normality_cell_count":sum(r["orbit_size"]for r in orbit_record if r["normality_known"]),
        "proved_positive_geometry_orbit_count":sum(r["positive_geometry_proved"]for r in orbit_record),
        "proved_positive_geometry_cell_count":sum(r["orbit_size"]for r in orbit_record if r["positive_geometry_proved"]),
        "remaining_normality_orbit_count":sum(not r["normality_known"]for r in orbit_record),
        "remaining_normality_cell_count":sum(r["orbit_size"]for r in orbit_record if not r["normality_known"]),
        "original_normality_target":[
            {"id":r["id"],"source_dimension":r["source_dimension"],"orbit_size":r["orbit_size"],
             "model":r["model"],"line_factor_size":r.get("line_factor_size"),
             "rank_two_class_size":r.get("rank_two_class_size"),
             "core_basis_mask":r["core_basis_mask"],
             "normality_reason":r["normality_reason"],
             "normality_reference":ORIGINAL_TARGET_PROOF[r["id"]],
             "normality_known":r["normality_known"],
             "positive_geometry_proved":r["positive_geometry_proved"]}
            for r in sorted(orbit_record,key=lambda x:(x["source_dimension"],x["id"]))
            if r["id"] in ORIGINAL_TARGET_PROOF],
        "remaining_normality_target":[
            {"id":r["id"],"source_dimension":r["source_dimension"],"orbit_size":r["orbit_size"],
             "model":r["model"],"line_factor_size":r.get("line_factor_size"),
             "rank_two_class_size":r.get("rank_two_class_size"),
             "core_basis_mask":r["core_basis_mask"]}
            for r in sorted(orbit_record,key=lambda x:(x["source_dimension"],x["id"]))
            if not r["normality_known"]],
        "model_count":dict(model_count),
        "orbit":orbit_record,
        "contracting_image_birational_cover":covers,
    }
    (HERE/"closure-catalog.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ("orbit","contracting_image_birational_cover")},indent=2))
    print("Contracting-image covers:")
    print(json.dumps([{k:v for k,v in c.items() if k!="source_cover"}for c in covers],indent=2))


if __name__=="__main__":
    main()
