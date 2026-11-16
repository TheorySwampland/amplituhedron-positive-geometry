# /// script
# dependencies = ["networkx==3.5"]
# ///
"""Exact arbitrary-label grouping of new third-level normality targets."""
import importlib.util,json
from itertools import combinations
from pathlib import Path
import networkx as nx
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('retained_model',HERE/'separated-model.py')
engine=importlib.util.module_from_spec(spec);spec.loader.exec_module(engine)
FLAG_PROOF={
    '3-7-4-8-10-11-9-15-14':('0xeffbfe003fffbfee07fff7fdc1fb800','rank-four-third-flag.md'),
    '5-7-4-8-11-12-9-10-15':('0xeffbfe003ffffffe001c7f1fc03ffbc','rank-four-third-normality.md')}

def main():
    data=json.loads((HERE/'separated-boundary.json').read_text())
    targets=data.get('initial_third_crossing_target') or [r for r in data['unsupported'] if r['source_depth']==3]
    groups=[];graphs=[]
    for r in targets:
        g=engine.graph(r);found=False
        for i,h in enumerate(graphs):
            m=nx.algorithms.isomorphism.GraphMatcher(g,h,node_match=lambda a,b:a['color']==b['color'])
            if not m.is_isomorphic():continue
            p=[m.mapping[('p',j)][1] for j in range(9)]
            mask=int(r['basis_mask_hex'],16)
            moved=sum(1<<engine.INDEX[tuple(sorted(p[j] for j in b))]
                      for ix,b in enumerate(engine.BASES) if mask>>ix&1)
            assert moved==int(groups[i]['representative']['basis_mask_hex'],16)
            groups[i]['member'].append({'key':r['key'],'permutation_to_representative':[j+1 for j in p]})
            found=True;break
        if not found:
            graphs.append(g);groups.append({'representative':r,'member':[{'key':r['key'],'permutation_to_representative':list(range(1,10))}]})
    result={'scope':'Third-level complex full-support-kernel models; positive sourcepairs remain distinct.',
            'source_count':len(targets),'model_count':len(groups),'model':groups}
    for g in groups:
        proved=(g['representative']['key']=='6-7-4-8-10-14-9-12-11'
                and (HERE.parent/'common-core-contact.md').exists())
        g.update(initially_unresolved=True,image_normality_proved=proved)
        if proved:
            g.update(image_cohen_macaulay_proved=True,normality_reference='common-core-contact.md')
            g['representative']['normality_reason']='common-core component-contact normality'
            g['representative']['normality_reference']='common-core-contact.md'
        flag=FLAG_PROOF.get(g['representative']['key'])
        if flag and (HERE.parent/flag[1]).exists():
            assert g['representative']['basis_mask_hex']==flag[0]
            assert len(g['member'])==4
            g.update(image_normality_proved=True,image_cohen_macaulay_proved=True,
                     image_rational_singularities_proved=True,normality_reference=flag[1])
            g['representative']['normality_reason']='auxiliary flag-Schubert section normality'
            g['representative']['normality_reference']=flag[1]
        if g['representative']['key']=='6-8-4-7-11-10-9-14-12' and (HERE.parent/'four-divisor-geometry.md').exists():
            assert g['representative']['basis_mask_hex']=='0xeff3fc003ffffffe00ffffffc1ffbde'
            assert len(g['member'])==1
            g.update(image_normality_proved=True,image_cohen_macaulay_proved=True,
                     image_local_complete_intersection_proved=True,
                     normality_reference='four-divisor-geometry.md')
            g['representative']['normality_reason']='intrinsic four-divisor normality'
            g['representative']['normality_reference']='four-divisor-geometry.md'
    result.update(initial_source_count=len(targets),initial_model_count=len(groups),
                  proved_normality_model_count=sum(g['image_normality_proved'] for g in groups),
                  remaining_source_count=sum(len(g['member']) for g in groups if not g['image_normality_proved']),
                  remaining_model_count=sum(not g['image_normality_proved'] for g in groups))
    (HERE/'separated-third-model.json').write_text(json.dumps(result,indent=2)+'\n')
    print('SOURCE',len(targets),'MODEL',len(groups))
    for i,g in enumerate(groups,1):
        r=g['representative'];print(i,r['key'],len(g['member']),r['exact_rank_presentation'])

if __name__=='__main__':main()
