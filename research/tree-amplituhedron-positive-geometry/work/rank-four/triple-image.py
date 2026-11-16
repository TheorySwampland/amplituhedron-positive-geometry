"""Geometric type table for the eight retained thirteen-dimensional images.

Reads their frozen support data only; no source enumeration or decomposition.
Run: uv run python triple-image.py
"""
from itertools import combinations
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent

def main():
    source=json.loads((HERE/'separated-model.json').read_text())
    rows=[]
    for i,model in enumerate(source['model'],1):
        r=model['representative'];sets=[set(s) for s in r['physical_zero']]
        assert len(sets)==3 and all(len(s)==4 for s in sets)
        pair=[len(a&b) for a,b in combinations(sets,2)]
        common=len(set.intersection(*sets))
        span=min(8,len(set.union(*sets)))
        if max(pair)<=2 and common<=1 and span>=7:
            kind='irreducible triple complete intersection'
            count=1;residual=None;proof='three-divisor-irreducibility.md'
        elif common==2 and span==8:
            kind='residual to common-two-plane Schubert component'
            count=2;residual={'condition':'Y meets fixed two-plane','support':sorted(set.intersection(*sets))}
            proof='rank-four-crossing-linkage.md'
        elif span==6 and common==0 and pair==[2,2,2]:
            kind='residual to six-plane Schubert component'
            count=2;residual={'condition':'dim(Y intersect fixed six-plane) >= 3','support':sorted(set.union(*sets))}
            proof='rank-four-triple-support.md'
        else:raise AssertionError((i,pair,common,span))
        rows.append({'model':i,'source_key':r['key'],'source_dimension':13,'image_dimension':13,
            'physical_support':r['physical_zero'],'pair_intersection_dimension':pair,
            'triple_intersection_dimension':common,'total_span_dimension':span,
            'complete_triple_component_count':count,'image_type':kind,
            'other_component':residual,'image_normality_proved':True,'image_cohen_macaulay_proved':True,
            'complete_triple_reduced_complete_intersection':True,'proof_reference':proof,
            'normality_input':('intrinsic three-divisor normality theorem' if count==1
                               else 'Schubert linkage and corank-one image R1'),
            'source_member_count':len(model['member']),'source_member':model['member']})
    answer={'scope':'All positive9x8 external matrices; entire compleximage closures; independentreview pending.',
            'model_count':len(rows),'source_count':sum(r['source_member_count'] for r in rows),
            'irreducible_triple_count':sum(r['complete_triple_component_count']==1 for r in rows),
            'two_component_triple_count':sum(r['complete_triple_component_count']==2 for r in rows),
            'all_image_normality_proved':all(r['image_normality_proved'] for r in rows),'model':rows}
    (HERE/'triple-image.json').write_text(json.dumps(answer,indent=2)+'\n')
    print(json.dumps({k:v for k,v in answer.items() if k!='model'},indent=2))
    for r in rows:print(r['model'],r['physical_support'],r['pair_intersection_dimension'],r['triple_intersection_dimension'],r['total_span_dimension'],r['complete_triple_component_count'])

if __name__=='__main__':main()
