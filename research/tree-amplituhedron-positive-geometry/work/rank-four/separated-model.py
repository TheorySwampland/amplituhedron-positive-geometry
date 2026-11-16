# /// script
# dependencies = ["networkx==3.5"]
# ///
"""Exact arbitrary-label grouping of the new second-boundary targets."""
import json
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import networkx as nx
HERE=Path(__file__).resolve().parent
BASES=list(combinations(range(9),4));INDEX={b:i for i,b in enumerate(BASES)}
BM=[sum(1<<j for j in b) for b in BASES]

def graph(rec):
    mask=int(rec['basis_mask_hex'],16);bs=[b for i,b in enumerate(BM) if mask>>i&1]
    @lru_cache(None)
    def rank(s):return max((b&s).bit_count() for b in bs)
    g=nx.Graph()
    for i in range(9):g.add_node(('p',i),color='point')
    for size in range(1,5):
        for t in combinations(range(9),size):
            s=sum(1<<i for i in t)
            if rank(s)<size and all(rank(s^(1<<i))==size-1 for i in t):
                node=('c',t);g.add_node(node,color=f'circuit{size}')
                for i in t:g.add_edge(node,('p',i))
    return g

def main():
    data=json.loads((HERE/'separated-boundary.json').read_text());groups=[];graphs=[]
    targets=data.get('initial_crossing_target',data['unsupported'])
    for r in targets:
        g=graph(r);found=False
        for i,h in enumerate(graphs):
            m=nx.algorithms.isomorphism.GraphMatcher(g,h,node_match=lambda a,b:a['color']==b['color'])
            if not m.is_isomorphic():continue
            p=[m.mapping[('p',j)][1] for j in range(9)]
            mask=int(r['basis_mask_hex'],16)
            moved=sum(1<<INDEX[tuple(sorted(p[j] for j in b))] for ix,b in enumerate(BASES) if mask>>ix&1)
            assert moved==int(groups[i]['representative']['basis_mask_hex'],16)
            groups[i]['member'].append({'key':r['key'],'permutation_to_representative':[j+1 for j in p]})
            found=True;break
        if not found:
            graphs.append(g);groups.append({'representative':r,'member':[{'key':r['key'],'permutation_to_representative':list(range(1,10))}]})
    result={'scope':'Complex full-support-kernel image equivalence only; positive pairs remain separate.',
            'source_count':len(targets),'model_count':len(groups),'model':groups}
    proof_path=HERE/'triple-image.json'
    if proof_path.exists():
        proof=json.loads(proof_path.read_text())
        proved={r['source_key'] for r in proof['model'] if r['image_normality_proved']}
        for g in groups:
            g['image_normality_proved']=g['representative']['key'] in proved
            if g['image_normality_proved']:g['normality_reference']='rank-four-triple-image.md'
        result['all_image_normality_proved']=all(g['image_normality_proved'] for g in groups)
    (HERE/'separated-model.json').write_text(json.dumps(result,indent=2)+'\n')
    print('SOURCE',result['source_count'],'MODEL',len(groups))
    for g in groups:print(g['representative']['key'],len(g['member']),g['representative']['exact_rank_presentation'])
if __name__=='__main__':main()
