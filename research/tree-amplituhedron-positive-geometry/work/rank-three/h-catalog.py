# /// script
# dependencies = ["networkx==3.5"]
# ///
"""Exact H2/H3/H4 section recursion and arbitrary-label normality matching.

Run with uv run research/tree-amplituhedron-positive-geometry/work/rank-three/h-catalog.py.
Enumerates rank-three n=8 positroids once. Existing catalogs are read, not rerun.
"""
from collections import Counter, defaultdict
from functools import lru_cache
import importlib.util
from itertools import combinations, product
import json
from pathlib import Path
import sys
import time
import networkx as nx

HERE=Path(__file__).resolve().parent
WORK=HERE.parent
spec=importlib.util.spec_from_file_location("h_source_engine",HERE/"facet-catalog.py")
engine=importlib.util.module_from_spec(spec);spec.loader.exec_module(engine)
BASES=engine.BASES
INDEX={base:i for i,base in enumerate(BASES)}
ALL_MASK=(1<<len(BASES))-1
PARENT_CONDITION={
    "H2":[("78",1),("1278",2),("5678",2)],
    "H3":[("1238",2),("5678",2)],
    "H4":[("1234",2),("5678",2)],
}
SECTION_CONDITION={
    "H2":[("234",2),("56",1),("8",0)],
    "H3":[("23",1),("56",1),("8",0)],
    "H4":[("23",1),("56",1),("78",1)],
}
INITIAL_TARGET_ID={6048,6433,6903,7488,7591,7592,11445,11910,15201,
                   6408,6794,7594,7597,7600,7610,11922,7604}


def mask_for(conditions):
    conditions=[({int(a)-1 for a in label},rank) for label,rank in conditions]
    return sum(1<<i for i,b in enumerate(BASES)
               if all(len(set(b)&s)<=r for s,r in conditions))


def expand(core_mask, groups):
    return sum(1<<INDEX[tuple(sorted(choice))]
               for i,b in enumerate(combinations(range(6),3)) if core_mask>>i&1
               for choice in product(*(groups[j] for j in b)))


def subset(left,right):return left&right==left


@lru_cache(None)
def shape(mask):
    bs=[b for i,b in enumerate(BASES) if mask>>i&1]
    nonloop=sorted(set().union(*(set(b) for b in bs)))
    parallel=[]
    for a in nonloop:
        if any(a in block for block in parallel):continue
        parallel.append(tuple(b for b in nonloop if b==a or
                              not mask&engine.PAIR_CONTAINER[tuple(sorted((a,b)))]))
    n=len(parallel)
    simple_bases={t for t in combinations(range(n),3)
                  if mask>>INDEX[tuple(sorted(parallel[j][0] for j in t))]&1}
    flats=set()
    for a,b in combinations(range(n),2):
        line=tuple(c for c in range(n) if c in (a,b) or
                   tuple(sorted((a,b,c))) not in simple_bases)
        if len(line)>=3:flats.add(line)
    parent=list(range(n))
    def find(i):
        while parent[i]!=i:i=parent[i]
        return i
    def join(block):
        root=find(block[0])
        for i in block[1:]:parent[find(i)]=root
    for t in combinations(range(n),3):
        if t not in simple_bases:join(t)
    for t in combinations(range(n),4):
        if all(s in simple_bases for s in combinations(t,3)):join(t)
    comp=defaultdict(list)
    for j in range(n):comp[find(j)].append(j)
    components=[tuple(c) for c in comp.values()]
    rank=lambda c:max(len(set(b)&set(c)) for b in simple_bases)
    components.sort(key=lambda c:(rank(c),c))
    component_ranks=[rank(c) for c in components]
    graph=nx.Graph()
    for j,block in enumerate(parallel):graph.add_node(("p",j),color=f"p{len(block)}")
    for j,line in enumerate(sorted(flats)):
        node=("l",j);graph.add_node(node,color=f"l{len(line)}")
        for p in line:graph.add_edge(node,("p",p))
    digest=nx.weisfeiler_lehman_graph_hash(graph,node_attr="color",iterations=4)
    return {"parallel":parallel,"simple_bases":simple_bases,"flats":sorted(flats),
            "components":components,"component_ranks":component_ranks,
            "graph":graph,"hash":digest,"loop":sorted(set(range(8))-set(nonloop))}


def iso(left,right):
    a,b=shape(left),shape(right)
    if a["hash"]!=b["hash"]:return None
    matcher=nx.algorithms.isomorphism.GraphMatcher(
        a["graph"],b["graph"],node_match=lambda x,y:x["color"]==y["color"])
    if not matcher.is_isomorphic():return None
    permutation=[None]*8
    for j,block in enumerate(a["parallel"]):
        target=b["parallel"][matcher.mapping[("p",j)][1]]
        for x,y in zip(block,target):permutation[x]=y
    for x,y in zip(a["loop"],b["loop"]):permutation[x]=y
    transformed=sum(1<<INDEX[tuple(sorted(permutation[j] for j in base))]
                    for i,base in enumerate(BASES) if left>>i&1)
    assert transformed==right
    return [j+1 for j in permutation]


def known_family(mask):
    s=shape(mask)
    if s["loop"]:return ("invertible seven-row positroid image","rank-three-u-closure.md")
    if s["component_ranks"]==[1,1,1]:
        return ("three rank-one block image theorem","rank-three-block-image.md")
    if s["component_ranks"]==[1,2]:
        line=s["components"][0]
        size=sum(len(s["parallel"][j]) for j in line)
        if size>=2:return ("disjoint rank-two/rank-one product theorem","disjoint-product-theorem.md")
        return ("fixed-coloop rank-two three-class, hypersurface, or smooth image theorem","rank-three-closure-catalog.md")
    if len(s["parallel"])==4:
        return ("uniform four-direction concurrency theorem","rank-three-four-block.md")
    return None


def completed_cm_certificate():
    path=WORK/"endpoint-height-cm.json"
    if not path.exists():return {}
    completed={}
    for key,record in json.loads(path.read_text())["case"].items():
        if not (record.get("complete_standard_chart_cover") and record.get("all_charts_cm_certified")):
            continue
        charts=record["chart"]
        assert len(charts)==35
        assert {tuple(c["pivot"]) for c in charts}==set(combinations(range(1,8),3))
        assert all(c.get("cm_certified") for c in charts)
        dimension=record["expected_dimension"]
        assert all(c["empty"] or (c["dimension"]==dimension and c["resolution_length"]==12-dimension)
                   for c in charts)
        completed[int(key)]=record
    return completed


def apply_normality_certificate(result):
    """Refresh proof metadata only; never enumerate sources or redo certificates."""
    complete=completed_cm_certificate()
    by_id={r["representative_source_id"]:r for r in result["complex_model"]}
    for source_id,certificate in complete.items():
        record=by_id[source_id]
        assert int(record["basis_mask_hex"],16)==int(certificate["source_basis_mask_hex"],16)
        assert record["source_dimension"]==certificate["expected_dimension"]
        record.update(known_normality=True,normality_reference="endpoint-height-cm.md",
                      known_complex_model={"family":"complete exact affine-chart Cohen-Macaulay certificate and R1",
                                           "reference_id":source_id,
                                           "certificate":"endpoint-height-cm.json",
                                           "standard_chart_count":35,
                                           "nonempty_chart_count":certificate["nonempty_chart_count"],
                                           "empty_chart_count":certificate["empty_chart_count"],
                                           "permutation_source_to_model":list(range(1,9))})
    by_class={r["class_id"]:r for r in result["complex_model"]}
    for record in result["birational_nonloop_record"]:
        record["known_normality"]=by_class[record["complex_model_class"]]["known_normality"]
    for record in result["complex_model"]:
        record["record"]["known_normality"]=record["known_normality"]
    result["needed_normality_target"]=[r for r in result["complex_model"]
                                         if not r["known_normality"] and r["needed_section_member_id"]]
    result["broader_parent_normality_target"]=[r for r in result["complex_model"] if not r["known_normality"]]
    result["initial_normality_target"]=[r for r in result["complex_model"]
                                          if r["representative_source_id"] in INITIAL_TARGET_ID]
    summary=result["summary"]
    summary["known_normality_complex_model_count"]=sum(r["known_normality"] for r in result["complex_model"])
    summary["known_normality_birational_nonloop_cell_count"]=sum(len(r["member_id"]) for r in result["complex_model"] if r["known_normality"])
    summary["needed_normality_target_count"]=len(result["needed_normality_target"])
    summary["needed_normality_target_dimension_count"]=dict(sorted(Counter(r["source_dimension"] for r in result["needed_normality_target"]).items()))
    summary["additional_parent_only_unknown_model_count"]=sum(not r["needed_section_member_id"] for r in result["broader_parent_normality_target"])
    summary["broader_parent_normality_target_count"]=len(result["broader_parent_normality_target"])
    summary["completed_exact_cm_model_count"]=len(complete)
    summary["all_selected_section_image_normality_proved"]=not result["needed_normality_target"]
    summary["all_parent_birational_image_normality_proved"]=not result["broader_parent_normality_target"]
    result["completed_exact_cm_source_id"]=sorted(complete)
    apply_boundary_scope(result)


def apply_boundary_scope(result):
    """Record the proved actual-boundary cover separately from broader normality."""
    assert (WORK/"rank-three-h3.md").is_file()
    assert (WORK/"endpoint-height-gluing.md").is_file()
    by_source={r["id"]:r for r in result["birational_nonloop_record"]}
    parents={p["name"]:p for p in result["parent"]}
    for name in ("H2","H4"):
        assert all(by_source[i]["known_normality"] for i in parents[name]["all_birational_nonloop_descendant_id"])
    assert result["summary"]["all_selected_section_image_normality_proved"]
    h3_coloops=sorted(i for i in parents["H3"]["all_birational_nonloop_descendant_id"]
                     if int(by_source[i]["basis_mask_hex"],16)&~engine.SINGLE_CONTAINER[3]==0)
    assert len(h3_coloops)==84
    assert all(by_source[i]["known_normality"] for i in h3_coloops)
    optional=next(r for r in result["complex_model"] if r["representative_source_id"]==7597)
    assert optional["member_id"]==[7597]
    assert not optional["needed_section_member_id"]
    optional["required_for_boundary"]=False
    optional["boundary_coverage_reference"]="endpoint-height-gluing.md#h3-boundary-coverage-and-theorem"
    optional["record"]["required_for_boundary"]=False
    by_source[7597]["required_for_boundary"]=False
    result["required_boundary_normality"]={
        "complete":True,
        "scope":"Actual recursive H2/H3/H4 boundaries; distinct from all birational parent descendants.",
        "coverage_reference":"endpoint-height-gluing.md",
        "H3_coverage_reference":"rank-three-h3.md#source-form-and-finite-recursion",
        "H3_trichotomy":["original source loop","coloop 4","unique original-parent base and singleton fiber; selected source section"],
        "H3_known_coloop_4_source_count":len(h3_coloops),
        "H3_known_coloop_4_source_id":h3_coloops,
        "optional_parent_only_source_id":[7597],
        "unresolved_required_source_id":[],
    }
    result["H_application"]=[
        {"name":name,"positive_geometry_proved":True,"required_boundary_normality_complete":True,
         "scope":"Every positive 8 by 7 external matrix; entire closed recursive boundary pair.",
         "proof_reference":"endpoint-height-gluing.md#"+("h3-boundary-coverage-and-theorem" if name=="H3" else "h2-and-h4-theorem"),
         "independent_review_pending":True}
        for name in ("H2","H3","H4")]
    result["summary"]["required_boundary_normality_complete"]=True
    result["summary"]["all_H_application_positive_geometry_proved"]=True


def write_result(result):
    path=HERE/"h-catalog.json"
    temporary=path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(result,indent=2)+"\n")
    temporary.replace(path)


def refresh_normality():
    result=json.loads((HERE/"h-catalog.json").read_text())
    apply_normality_certificate(result)
    write_result(result)
    print(json.dumps(result["summary"],indent=2))
    print("Remaining source representatives:",[r["representative_source_id"] for r in result["broader_parent_normality_target"]])


def main():
    start=time.time()
    cells=list(engine.enumerate_cells());cells.sort(key=lambda c:c["affine_permutation"])
    for i,c in enumerate(cells):c["id"]=i
    bymask={c["basis_mask"]:c for c in cells};byid={c["id"]:c for c in cells}
    roots={name:bymask[mask_for(r)] for name,r in PARENT_CONDITION.items()}
    sections={name:[bymask[mask_for(PARENT_CONDITION[name]+[r])] for r in SECTION_CONDITION[name]]
              for name in roots}
    assert all(c["source_dimension"]==11 and c["fiber_dimension"]==1 for c in roots.values())
    assert all(c["source_dimension"]==10 and c["fiber_dimension"]==0
               for ss in sections.values() for c in ss)
    parent_desc={name:{c["id"] for c in cells if subset(c["basis_mask"],root["basis_mask"])}
                 for name,root in roots.items()}
    pool=set().union(*parent_desc.values())
    dimension_pool=defaultdict(list)
    for i in pool:dimension_pool[byid[i]["source_dimension"]].append(byid[i])
    @lru_cache(None)
    def facets(i):
        p=byid[i]
        return tuple(c["id"] for c in dimension_pool[p["source_dimension"]-1]
                     if subset(c["basis_mask"],p["basis_mask"]))
    def nonloop(i):return not shape(byid[i]["basis_mask"])["loop"]
    def closure(root):
        reached={root["id"]};stack=[root["id"]]
        while stack:
            i=stack.pop()
            for j in facets(i):
                if byid[j]["fiber_dimension"]==0 and j not in reached:
                    reached.add(j);stack.append(j)
        return reached
    section_record=[];section_all=set();section_reached=set()
    for name,ss in sections.items():
        for omitted,c in zip((2,4,6),ss):
            desc={i for i in parent_desc[name] if subset(byid[i]["basis_mask"],c["basis_mask"])}
            bir={i for i in desc if byid[i]["fiber_dimension"]==0}
            reach=closure(c);assert reach<=bir
            section_all|=bir;section_reached|=reach
            section_record.append({"parent":name,"omitted_height_ray":omitted,
                "root_id":c["id"],"added_rank_condition":SECTION_CONDITION[name][(omitted-2)//2],
                "all_source_descendant_count":len(desc),"all_birational_descendant_count":len(bir),
                "noncollapsed_reachable_count":len(reach),
                "all_birational_nonloop_count":sum(nonloop(i) for i in bir),
                "noncollapsed_reachable_nonloop_count":sum(nonloop(i) for i in reach),
                "all_birational_descendant_id":sorted(bir),
                "noncollapsed_reachable_id":sorted(reach),
                "birational_outside_noncollapsed_recursion_id":sorted(bir-reach)})
    parent_bir={i for i in pool if byid[i]["fiber_dimension"]==0}
    loopfree={i for i in parent_bir if nonloop(i)}

    known=[]
    u=json.loads((HERE/"closure-catalog.json").read_text())
    for r in u["orbit"]:
        known.append({"mask":expand(r["core_basis_mask"],[(0,),(1,),(2,3),(4,),(5,),(6,7)]),
                      "family":"U","reference":"rank-three-closure-catalog.md","reference_id":r["id"]})
    h=json.loads((HERE/"height-boundary-catalog.json").read_text())
    for r in h["cell"]:
        known.append({"mask":int(r["source_basis_mask_hex"],16),"family":"H1 vertical section descendant",
                      "reference":"rank-three-height-boundary.md","reference_id":r["core_basis_mask"]})
    shared=json.loads((WORK/"shared-endpoint-product-catalog.json").read_text())
    for r in shared["record"]:
        known.append({"mask":int(r["source_basis_mask_hex"],16),"family":"shared endpoint",
                      "reference":"shared-endpoint-product.md","reference_id":r["core_basis_mask"]})
    h1=mask_for([("678",1),("234",2)])
    known.append({"mask":h1,"family":"H1 top height section","reference":"rank-three-height-form.md",
                  "reference_id":bymask[h1]["id"]})
    class_certificate=HERE/"endpoint-height-class.json"
    if class_certificate.exists():
        scan=json.loads(class_certificate.read_text())
        for r in scan["record"]:
            if r["multiplicity_free"]:
                known.append({"mask":int(r["source_basis_mask_hex"],16),
                              "family":"Lam class and Brion multiplicity-free normality",
                              "reference":"endpoint-height-class.md",
                              "reference_id":r["representative_source_id"]})
    buckets=defaultdict(list)
    for r in known:buckets[shape(r["mask"])["hash"]].append(r)

    classes=[];class_buckets=defaultdict(list);cell_class={}
    for i in sorted(loopfree,key=lambda i:(-byid[i]["source_dimension"],i)):
        c=byid[i];mask=c["basis_mask"];s=shape(mask);found=None
        for j in class_buckets[s["hash"]]:
            p=iso(mask,classes[j]["basis_mask"])
            if p is not None:found=(j,p);break
        if found is None:
            index=len(classes)
            rec={"class_id":index,"representative_source_id":i,"basis_mask":mask,
                 "basis_mask_hex":hex(mask),"source_dimension":c["source_dimension"],
                 "image_dimension":c["image_dimension"],"member_id":[],
                 "known_normality":False,"normality_reference":None,
                 "known_complex_model":None}
            family=known_family(mask)
            if c["source_dimension"]==10:
                parent_name=next(name for name in roots if i in parent_desc[name])
                rec.update(known_normality=True,normality_reference="two-divisor-geometry.md",
                           known_complex_model={"family":"full-dimensional image in normal H parent ambient",
                                                "parent":parent_name,"parent_source_id":roots[parent_name]["id"],
                                                "permutation_source_to_model":list(range(1,9))})
            elif family:
                rec.update(known_normality=True,normality_reference=family[1],
                           known_complex_model={"family":family[0],"permutation_source_to_model":list(range(1,9))})
            else:
                for target in buckets[s["hash"]]:
                    p=iso(mask,target["mask"])
                    if p is not None:
                        rec.update(known_normality=True,normality_reference=target["reference"],
                            known_complex_model={"family":target["family"],"reference_id":target["reference_id"],
                                                 "basis_mask_hex":hex(target["mask"]),
                                                 "permutation_source_to_model":p});break
            classes.append(rec);class_buckets[s["hash"]].append(index)
            found=(index,list(range(1,9)))
        index,p=found;classes[index]["member_id"].append(i)
        cell_class[i]=(index,p)
    records=[]
    for i in sorted(loopfree,key=lambda i:(-byid[i]["source_dimension"],i)):
        c=byid[i];record=engine.public(c);record.pop("basis")
        j,p=cell_class[i];s=shape(c["basis_mask"])
        record.update(basis_mask_hex=hex(c["basis_mask"]),complex_model_class=j,
                      permutation_source_to_class=p,known_normality=classes[j]["known_normality"],
                      section_birational_descendant=i in section_all,
                      section_noncollapsed_reachable=i in section_reached,
                      all_nonloop_parallel_class=[[x+1 for x in b] for b in s["parallel"]],
                      simple_direction_count=len(s["parallel"]),component_rank=s["component_ranks"],
                      simple_line_size=[len(f) for f in s["flats"]],
                      noncollapsed_nonloop_child_id=[t for t in facets(i)
                                                    if t in loopfree and byid[t]["fiber_dimension"]==0],
                      contracting_nonloop_source_facet_id=[t for t in facets(i)
                                                          if nonloop(t) and byid[t]["fiber_dimension"]>0])
        records.append(record)
    for r in classes:
        r["needed_section_member_id"]=sorted(set(r["member_id"])&section_all)
        r["needed_section_reachable_member_id"]=sorted(set(r["member_id"])&section_reached)
        r["parent_only_member_id"]=sorted(set(r["member_id"])-section_all)
        r["record"]=next(v for v in records if v["id"]==r["representative_source_id"])
        r.pop("basis_mask")
    parent_record=[]
    for name,root in roots.items():
        desc=parent_desc[name];bir=desc&parent_bir
        own_section=set().union(*(set(s["all_birational_descendant_id"])
                                  for s in section_record if s["parent"]==name))
        parent_record.append({"name":name,"rank_condition":PARENT_CONDITION[name],
            "source":engine.public(root),"basis_mask_hex":hex(root["basis_mask"]),
            "source_facet":[engine.brief(byid[t]) for t in facets(root["id"])],
            "all_source_descendant_count":len(desc),"all_birational_descendant_count":len(bir),
            "all_birational_nonloop_count":sum(nonloop(i) for i in bir),
            "positive_fiber_source_descendant_id":sorted(desc-bir),
            "all_birational_nonloop_descendant_id":sorted(i for i in bir if nonloop(i)),
            "selected_own_section_birational_nonloop_count":sum(nonloop(i) for i in own_section),
            "birational_nonloop_outside_own_selected_sections_id":sorted(i for i in bir-own_section if nonloop(i)),
            "birational_nonloop_outside_all_selected_sections_id":sorted(i for i in bir-section_all if nonloop(i))})
    targets=[r for r in classes if not r["known_normality"] and r["needed_section_member_id"]]
    summary={"source_cell_count":len(cells),"parent_union_source_cell_count":len(pool),
        "parent_union_birational_cell_count":len(parent_bir),
        "parent_union_birational_nonloop_count":len(loopfree),
        "selected_section_union_birational_cell_count":len(section_all),
        "selected_section_union_birational_nonloop_count":len(section_all&loopfree),
        "selected_section_union_noncollapsed_cell_count":len(section_reached),
        "selected_section_union_noncollapsed_nonloop_count":len(section_reached&loopfree),
        "arbitrary_label_complex_model_count":len(classes),
        "known_normality_complex_model_count":sum(r["known_normality"] for r in classes),
        "needed_normality_target_count":len(targets),
        "needed_normality_target_dimension_count":dict(sorted(Counter(r["source_dimension"] for r in targets).items())),
        "additional_parent_only_unknown_model_count":sum(not r["known_normality"] and not r["needed_section_member_id"] for r in classes),
        "seconds":round(time.time()-start,3)}
    result={"summary":summary,"scope":"Complex normality transfers under arbitrary S8; positive pairs remain individually labeled.",
            "parent":parent_record,"section":section_record,"complex_model":classes,
            "needed_normality_target":targets,
            "broader_parent_normality_target":[r for r in classes if not r["known_normality"]],
            "initial_normality_target":[r for r in classes if r["representative_source_id"] in INITIAL_TARGET_ID],
            "birational_nonloop_record":records}
    apply_normality_certificate(result)
    write_result(result)
    print(json.dumps(summary,indent=2))
    print("Needed target representatives:",[(r["representative_source_id"],r["source_dimension"],len(r["member_id"]))
                                           for r in result["needed_normality_target"]])


if __name__=="__main__":
    if sys.argv[1:]==["--refresh-normality"]:refresh_normality()
    elif not sys.argv[1:]:main()
    else:raise SystemExit("Usage: h-catalog.py [--refresh-normality]")
