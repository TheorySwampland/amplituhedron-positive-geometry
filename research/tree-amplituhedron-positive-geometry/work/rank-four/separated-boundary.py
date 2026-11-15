"""Local affine-Bruhat covers below the balanced (4,9) separated source.

Run: uv run python separated-boundary.py [--depth 2]
No full Grassmannian enumeration. All source masks have 126 lexicographic bits.
"""
from collections import Counter,defaultdict
from functools import lru_cache,reduce
from itertools import combinations
from pathlib import Path
import argparse,json

N,K=9,4
BASES=list(combinations(range(N),K))
BASE_MASK=[sum(1<<x for x in b) for b in BASES]
ALL=(1<<len(BASES))-1
SUBSET_ALL=(1<<N)-1
SINGLE=[sum(1<<i for i,b in enumerate(BASES) if j in b) for j in range(N)]
INTERVAL=[(start,size,sum(1<<((start+j)%N) for j in range(size)))
          for start in range(N) for size in range(1,N)]
GALE=[]
for start in range(N):
    order=[tuple(sorted((a-start)%N for a in b)) for b in BASES]
    GALE.append({BASE_MASK[i]:sum(1<<j for j,other in enumerate(order)
                               if all(x<=y for x,y in zip(minimum,other)))
                 for i,minimum in enumerate(order)})


def labels(mask):return [i+1 for i in range(N) if mask>>i&1]
def subset(a,b):return a&b==a
def length(f):return sum(f[i]>f[j%N]+N*(j//N) for i in range(N) for j in range(i+1,i+N+1))

def necklace(f):
    result=[]
    for s in range(N):
        m=0
        for j in range(s-N,s):
            t=f[j%N]+N*(j//N)
            if t>=s:m|=1<<(t%N)
        assert m.bit_count()==K
        result.append(m)
    return tuple(result)


def mask_from_neck(neck):
    mask=ALL
    for s in range(N):mask&=GALE[s][neck[s]]
    return mask


def affine_from_mask(mask):
    neck=[]
    for start in range(N):
        ix=min((i for i in range(len(BASES)) if mask>>i&1),
               key=lambda i:tuple(sorted((j-start)%N for j in BASES[i])))
        neck.append(BASE_MASK[ix])
    assert mask_from_neck(neck)==mask
    f=[]
    for i in range(N):
        if not neck[i]>>i&1:f.append(i);continue
        rest=neck[i]&~(1<<i)
        added=neck[(i+1)%N]&~rest
        assert added.bit_count()==1
        j=added.bit_length()-1
        f.append(j if j>i else j+N)
    assert necklace(tuple(f))==tuple(neck)
    return tuple(f)


@lru_cache(None)
def cell(f):
    neck=necklace(f);mask=mask_from_neck(neck)
    available=[b for i,b in enumerate(BASE_MASK) if mask>>i&1]
    @lru_cache(None)
    def rank(s):return max((b&s).bit_count() for b in available)
    loops=[i+1 for i in range(N) if not mask&SINGLE[i]]
    deficient=[(s,m,rank(m)) for s,size,m in INTERVAL if rank(m)<min(K,size)]
    excluding=next(((m,r) for _,m,r in deficient if rank(m|4)>r),None)
    fiber=0 if loops or excluding else 1
    assert rank((1<<2)|(1<<3))<=1
    circuits=[]
    for size in range(1,K+1):
        for members in combinations(range(N),size):
            s=sum(1<<i for i in members)
            if rank(s)<size and all(rank(s^(1<<i))==size-1 for i in members):
                closure=sum(1<<j for j in range(N) if rank(s|(1<<j))==rank(s))
                circuits.append((s,closure,rank(s)))
    family=sorted({(cl,r) for _,cl,r in circuits if r<K},key=lambda x:(x[0].bit_count(),x[0]))
    forbidden={s:sum(1<<i for i,b in enumerate(BASE_MASK) if (b&s).bit_count()>r) for s,r in family}
    assert ALL^mask==reduce(int.__or__,forbidden.values(),0)
    # Remove only demonstrably redundant bounds; every recorded family is checked exactly.
    for bound in list(reversed(family)):
        others=[b for b in family if b!=bound]
        union=reduce(int.__or__,(forbidden[s] for s,_ in others),0)
        if union==ALL^mask:family=others
    witness=None
    if not loops:
        for (a,fa,ra),(b,fb,rb) in combinations(circuits,2):
            if a&b and not subset(fa,fb) and not subset(fb,fa):
                witness={"circuit_left":labels(a),"closure_left":labels(fa),"rank_left":ra,
                         "circuit_right":labels(b),"closure_right":labels(fb),"rank_right":rb}
                break
    laminar=all(not a&b or subset(a,b) or subset(b,a) for (a,_),(b,_) in combinations(family,2))
    if not loops:assert laminar==(witness is None)
    disjoint=all(not a&b for (a,_),(b,_) in combinations(family,2))
    maxima=[s for s,_ in family if not any(s!=t and subset(s,t) for t,_ in family)]
    chain_components=all(all(subset(a,b) or subset(b,a)
                             for (a,_),(b,_) in combinations([x for x in family if subset(x[0],top)],2))
                          for top in maxima)
    two_chain=laminar and len(maxima)<=2 and chain_components
    @lru_cache(None)
    def dual_rank(s):return s.bit_count()-K+rank(SUBSET_ALL^s)
    dual_circuits=[]
    for size in range(1,N-K+1):
        for members in combinations(range(N),size):
            s=sum(1<<i for i in members)
            if dual_rank(s)<size and all(dual_rank(s^(1<<i))==size-1 for i in members):
                closure=sum(1<<j for j in range(N) if dual_rank(s|(1<<j))==dual_rank(s))
                dual_circuits.append((s,closure,dual_rank(s)))
    dual_witness=None
    for (a,fa,ra),(b,fb,rb) in combinations(dual_circuits,2):
        if a&b and not subset(fa,fb) and not subset(fb,fa):
            dual_witness={"circuit_left":labels(a),"closure_left":labels(fa),"rank_left":ra,
                          "circuit_right":labels(b),"closure_right":labels(fb),"rank_right":rb}
            break
    edges=[{i,(i+1)%N} for i in range(N)]
    physical=sorted({tuple(sorted(a|b)) for a,b in combinations(edges,2) if not a&b})
    zeros=[]
    for support in physical:
        outside=SUBSET_ALL^sum(1<<i for i in support)
        if rank(outside)<K:zeros.append([i+1 for i in support])
    dimension=K*(N-K)-length(f)
    if loops:reason="invertible eight-row source image"
    elif disjoint:reason="disjoint-block normality"
    elif two_chain:reason="two-chain normality"
    elif laminar:reason="laminar normality theorem"
    elif dimension-fiber==14 and len(zeros)>=2:reason="component of two physical divisors"
    elif dimension-fiber==13 and any(len(labels(s))==6 and r==3 for s,r in family):
        # In this two-level local catalog the two occurrences have complements
        # 678 and 189, each meeting physical span1256 in one dimension.
        small=[SUBSET_ALL^s for s,r in family if s.bit_count()==6 and r==3]
        assert all((s&sum(1<<i for i in (0,1,4,5))).bit_count()==1 for s in small)
        reason="four-plane and three-plane incidence"
    else:reason=None
    return {"key":"-".join(str(x+1) for x in f),"affine_permutation":[x+1 for x in f],
            "grassmann_necklace":[labels(s) for s in neck],"basis_mask_hex":hex(mask),
            "basis_count":mask.bit_count(),"source_dimension":dimension,
            "fiber_dimension":fiber,"image_dimension":dimension-fiber,"loop":loops,
            "fiber_zero_excluding_interval":None if excluding is None else {"support":labels(excluding[0]),"rank":excluding[1],"closure_excludes_label":3},
            "exact_rank_presentation":[{"support":labels(s),"rank":r} for s,r in family],
            "disjoint_presentation":disjoint,"two_chain_presentation":two_chain,
            "laminar_presentation":laminar,"nonlaminar_circuit_witness":witness,
            "dual_laminar":dual_witness is None,"dual_nonlaminar_circuit_witness":dual_witness,
            "physical_zero":zeros,"normality_reason":reason}


@lru_cache(None)
def covers(f):
    result={}
    oldlength=length(f);oldmask=int(cell(f)["basis_mask_hex"],16)
    for i in range(N):
        for j in range(i+1,i+N):
            q,r=divmod(j,N);g=list(f)
            g[i]=f[r]+q*N;g[r]=f[i]-q*N
            if not all(a<=g[a]<=a+N for a in range(N)):continue
            g=tuple(g)
            if length(g)!=oldlength+1:continue
            newmask=mask_from_neck(necklace(g))
            assert newmask!=oldmask and subset(newmask,oldmask)
            result[g]=(i+1,j+1)
    return result


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--depth",type=int,default=2)
    args=parser.parse_args()
    g=sum(1<<i for i in (2,3));h=sum(1<<i for i in (6,7,8))
    root_mask=sum(1<<i for i,b in enumerate(BASE_MASK) if (b&g).bit_count()<=1 and (b&h).bit_count()<=2)
    root=affine_from_mask(root_mask)
    assert cell(root)["source_dimension"]==15 and cell(root)["fiber_dimension"]==0
    level={root:0};edges=[];frontier=[root]
    for depth in range(args.depth):
        nxt=[]
        for f in frontier:
            parent=cell(f)
            if parent["loop"]:continue
            for ch,reflection in covers(f).items():
                c=cell(ch);retained=c["image_dimension"]==parent["image_dimension"]-1
                edges.append({"parent":parent["key"],"child":c["key"],"reflection":reflection,
                              "noncollapsed":retained})
                if ch not in level:
                    level[ch]=depth+1
                    if retained:nxt.append(ch)
        frontier=nxt
    records=[]
    for f,d in sorted(level.items(),key=lambda x:(x[1],x[0])):
        record=dict(cell(f));record["source_depth"]=d;records.append(record)
    unsupported=[r for r in records if r["source_depth"]>0 and r["fiber_dimension"]==0 and not r["normality_reason"]]
    result={"n":N,"k":K,"depth":args.depth,"root":cell(root),
            "method":"Local bounded-affine reflection covers; no full positroid enumeration.",
            "record":records,"edge":edges,"unsupported":unsupported,
            "summary":{"source_count":len(records),"source_count_by_depth":dict(sorted(Counter(r["source_depth"] for r in records).items())),
                       "first_facet_count":sum(r["source_depth"]==1 for r in records),
                       "contracted_edge_count":sum(not e["noncollapsed"] for e in edges),
                       "normality_reason_count":dict(Counter(r["normality_reason"] or "unsupported" for r in records)),
                       "unsupported_count":len(unsupported)}}
    out=Path(__file__).with_suffix('.json');out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result['summary'],indent=2));print('ROOT',result['root']['key'])
    for r in records:
        if r['source_depth']==1 or r in unsupported:
            print(r['source_depth'],r['key'],r['source_dimension'],r['fiber_dimension'],r['normality_reason'],r['exact_rank_presentation'],r['physical_zero'])

if __name__=='__main__':main()
