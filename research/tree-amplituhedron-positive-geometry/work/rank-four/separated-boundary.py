"""Local affine-Bruhat covers below the balanced (4,9) separated source.

Run: uv run python separated-boundary.py [--depth 2]
No full Grassmannian enumeration. All source masks have 126 lexicographic bits.
"""
from collections import Counter,defaultdict
from functools import lru_cache,reduce
from itertools import combinations
from pathlib import Path
import argparse,json
HERE=Path(__file__).resolve().parent
FROZEN_CELL={}
FROZEN_COVER={}
CONTACT_REPRESENTATIVE='6-7-4-8-10-14-9-12-11'
CONTACT_MASK='0xeffbfe003fe3f8fe07fc7f1fc01b8c6'
CONTACT_MEMBER={'6-7-4-8-10-14-9-12-11','6-10-4-8-7-11-9-12-14'}
FOUR_REPRESENTATIVE='6-8-4-7-11-10-9-14-12'
FOUR_MASK='0xeff3fc003ffffffe00ffffffc1ffbde'
FLAG_PROOF={
    '3-7-4-8-10-11-9-15-14':{
        'mask':'0xeffbfe003fffbfee07fff7fdc1fb800',
        'reference':'rank-four-third-flag.md',
        'members':{'3-7-4-8-10-11-9-15-14','7-5-4-8-10-11-9-15-12',
                   '8-5-4-7-10-11-9-12-15','8-7-4-6-10-11-9-12-14'}},
    '5-7-4-8-11-12-9-10-15':{
        'mask':'0xeffbfe003ffffffe001c7f1fc03ffbc',
        'reference':'rank-four-third-normality.md',
        'members':{'5-7-4-8-11-12-9-10-15','6-7-4-10-11-8-9-14-12',
                   '6-8-4-7-11-12-9-10-14','7-6-4-10-11-8-9-12-14'}}}

def flag_proof(key):
    return next((p for p in FLAG_PROOF.values()
                 if key in p['members'] and (HERE.parent/p['reference']).exists()),None)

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
    if f in FROZEN_CELL:return dict(FROZEN_CELL[f])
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
    elif dimension-fiber==13 and triple_normality(zeros):reason="triple-intersection or Schubert-linkage normality"
    elif dimension-fiber==12 and any(s.bit_count()==7 and r==3 and
            any(len(set(labels(SUBSET_ALL^s))&set(z))<=1 for z in zeros) for s,r in family):
        reason="four-plane and two-plane incidence"
    elif '-'.join(str(x+1) for x in f) in CONTACT_MEMBER and (HERE.parent/'common-core-contact.md').exists():
        reason="common-core component-contact normality"
    elif flag_proof('-'.join(str(x+1) for x in f)):
        reason="auxiliary flag-Schubert section normality"
    elif '-'.join(str(x+1) for x in f)==FOUR_REPRESENTATIVE and (HERE.parent/'four-divisor-geometry.md').exists():
        reason="intrinsic four-divisor normality"
    elif dual_witness is None:reason="dual-laminar normality theorem"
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
            "physical_zero":zeros,"normality_reason":reason,
            "normality_reference":('common-core-contact.md' if reason=='common-core component-contact normality'
                                    else flag_proof('-'.join(str(x+1) for x in f))['reference'] if reason=='auxiliary flag-Schubert section normality'
                                    else 'four-divisor-geometry.md' if reason=='intrinsic four-divisor normality'
                                    else 'rank-four-triple-image.md' if reason=='triple-intersection or Schubert-linkage normality'
                                    else None)}


@lru_cache(None)
def covers(f):
    if f in FROZEN_COVER:return FROZEN_COVER[f]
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


def triple_normality(zeros):
    for triple in combinations(zeros,3):
        sets=[set(s) for s in triple]
        pair=[len(a&b) for a,b in combinations(sets,2)]
        common=len(set.intersection(*sets));span=min(8,len(set.union(*sets)))
        if max(pair)<=2 and common<=1 and span>=7:return True
        if pair==[2,2,2] and ((common==2 and span==8) or (common==0 and span==6)):return True
    return False


def theorem_summary(result):
    records=result['record']
    result['unsupported']=[r for r in records if r['source_depth']>0 and r['fiber_dimension']==0 and not r['normality_reason']]
    result['summary']['normality_reason_count']=dict(Counter(r['normality_reason'] or 'unsupported' for r in records))
    result['summary']['unsupported_count']=len(result['unsupported'])
    complete=-1
    for d in range(result['depth']+1):
        if all(r['normality_reason'] for r in records if r['source_depth']==d and r['fiber_dimension']==0):complete=d
        else:break
    result['summary']['completed_noncollapsed_depth']=complete
    result['summary']['contracted_source_count']=sum(r['fiber_dimension']>0 for r in records)
    result['summary']['noncollapsed_source_count_by_depth']=dict(sorted(Counter(r['source_depth'] for r in records if r['fiber_dimension']==0).items()))


def refresh_theorems():
    path=HERE/'separated-boundary.json';result=json.loads(path.read_text())
    result.setdefault('initial_crossing_target',list(result['unsupported']))
    result.setdefault('initial_third_crossing_target',[dict(r) for r in result['unsupported'] if r['source_depth']==3])
    proof=json.loads((HERE/'triple-image.json').read_text())
    closed={m['key'] for r in proof['model'] for m in r['source_member']}
    for r in result['record']:
        if r['key'] in closed:
            r['normality_reason']='triple-intersection or Schubert-linkage normality'
            r['normality_reference']='rank-four-triple-image.md'
        if not r['normality_reason'] and r['image_dimension']==12:
            for bound in r['exact_rank_presentation']:
                complement=set(range(1,10))-set(bound['support'])
                if bound['rank']==3 and len(complement)==2 and any(len(complement&set(z))<=1 for z in r['physical_zero']):
                    r['normality_reason']='four-plane and two-plane incidence'
                    r['normality_reference']='rank-four-separated-boundary.md'
                    break
    model_path=HERE/'separated-third-model.json'
    if model_path.exists() and (HERE.parent/'common-core-contact.md').exists():
        models=json.loads(model_path.read_text())
        target=next(g for g in models['model'] if g['representative']['key']==CONTACT_REPRESENTATIVE)
        assert target['representative']['basis_mask_hex']==CONTACT_MASK
        members={m['key'] for m in target['member']}
        assert members==CONTACT_MEMBER
        for g in models['model']:
            g.setdefault('initially_unresolved',True)
            g.setdefault('image_normality_proved',False)
        target.update(image_normality_proved=True,image_cohen_macaulay_proved=True,
                      normality_reference='common-core-contact.md')
        target['representative']['normality_reason']='common-core component-contact normality'
        target['representative']['normality_reference']='common-core-contact.md'
        for r in result['record']:
            if r['key'] in members:
                if r['key']==CONTACT_REPRESENTATIVE:assert r['basis_mask_hex']==CONTACT_MASK
                r['normality_reason']='common-core component-contact normality'
                r['normality_reference']='common-core-contact.md'
        for representative,p in FLAG_PROOF.items():
            if not (HERE.parent/p['reference']).exists():continue
            target=next(g for g in models['model'] if g['representative']['key']==representative)
            assert target['representative']['basis_mask_hex']==p['mask']
            assert {m['key'] for m in target['member']}==p['members']
            target.update(image_normality_proved=True,image_cohen_macaulay_proved=True,
                          image_rational_singularities_proved=True,normality_reference=p['reference'])
            for r in [target['representative']]+result['record']:
                if r['key'] in p['members']:
                    if r['key']==representative:assert r['basis_mask_hex']==p['mask']
                    r['normality_reason']='auxiliary flag-Schubert section normality'
                    r['normality_reference']=p['reference']
        if (HERE.parent/'four-divisor-geometry.md').exists():
            target=next(g for g in models['model'] if g['representative']['key']==FOUR_REPRESENTATIVE)
            assert target['representative']['basis_mask_hex']==FOUR_MASK
            assert {m['key'] for m in target['member']}=={FOUR_REPRESENTATIVE}
            target.update(image_normality_proved=True,image_cohen_macaulay_proved=True,
                          image_local_complete_intersection_proved=True,
                          normality_reference='four-divisor-geometry.md')
            for r in [target['representative']]+result['record']:
                if r['key']==FOUR_REPRESENTATIVE:
                    assert r['basis_mask_hex']==FOUR_MASK
                    r['normality_reason']='intrinsic four-divisor normality'
                    r['normality_reference']='four-divisor-geometry.md'
        models['initial_source_count']=models['source_count']
        models['initial_model_count']=models['model_count']
        models['proved_normality_model_count']=sum(g['image_normality_proved'] for g in models['model'])
        models['remaining_source_count']=sum(len(g['member']) for g in models['model'] if not g['image_normality_proved'])
        models['remaining_model_count']=sum(not g['image_normality_proved'] for g in models['model'])
        model_path.write_text(json.dumps(models,indent=2)+'\n')
    for r in result['initial_crossing_target']:
        if r['key'] in closed:
            r['normality_reason']='triple-intersection or Schubert-linkage normality'
            r['normality_reference']='rank-four-triple-image.md'
    theorem_summary(result)
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result['summary'],indent=2))


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--depth",type=int,default=2)
    parser.add_argument('--refresh-theorems',action='store_true')
    args=parser.parse_args()
    if args.refresh_theorems:return refresh_theorems()
    previous_path=HERE/'separated-boundary.json'
    previous=json.loads(previous_path.read_text()) if previous_path.exists() else None
    if previous and previous['depth']<args.depth:
        for r in previous['record']:
            FROZEN_CELL[tuple(x-1 for x in r['affine_permutation'])]=r
        keys={r['key']:tuple(x-1 for x in r['affine_permutation']) for r in previous['record']}
        for e in previous['edge']:
            FROZEN_COVER.setdefault(keys[e['parent']],{})[keys[e['child']]]=e['reflection']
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
    result['initial_crossing_target']=previous.get('initial_crossing_target',[]) if previous else []
    result['initial_third_crossing_target']=previous.get('initial_third_crossing_target',[]) if previous else []
    theorem_summary(result)
    out=Path(__file__).with_suffix('.json');out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result['summary'],indent=2));print('ROOT',result['root']['key'])
    for r in records:
        if r['source_depth']==1:
            print(r['source_depth'],r['key'],r['source_dimension'],r['fiber_dimension'],r['normality_reason'],r['exact_rank_presentation'],r['physical_zero'])

if __name__=='__main__':main()
