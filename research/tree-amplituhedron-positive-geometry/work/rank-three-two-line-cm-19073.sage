from itertools import combinations
from time import time
import json
classes=[{1},{2},{3,4},{5,6},{7,8}]
flats=[{1,2,3,4},{3,4,5,6,7,8}]
nonbases=[J for J in combinations(range(1,9),3) if any(len(set(J)&B)>=2 for B in classes) or any(set(J)<=F for F in flats)]
records=[]
for piv in combinations(range(1,8),3):
    start=time(); nonpiv=[j for j in range(1,8) if j not in piv]
    names=[f'y{i}{j}' for j in nonpiv for i in range(1,4)]
    R=PolynomialRing(QQ,names=['u1','u2','u3']+names,order='lex');v=R.gens();u=vector(R,v[:3]);ys={j:vector(R,v[3+3*k:6+3*k]) for k,j in enumerate(nonpiv)}
    cols={j:vector(R,[int(r==k) for r in range(3)])+u for k,j in enumerate(piv)}
    cols.update({j:ys[j]+u for j in nonpiv});cols[8]=u
    C=matrix(R,3,8,lambda i,j:cols[j+1][i])
    I=R.ideal([C[:,[i-1 for i in J]].det() for J in nonbases])
    G=I.groebner_basis(algorithm='singular:slimgb')
    E=[g for g in G if not any(g.degree(x) for x in v[:3])]
    S=PolynomialRing(QQ,names=names,order='degrevlex');J=S.ideal([S(str(f)) for f in E])
    if J.is_one():
        rec={'pivot':list(piv),'empty':True,'seconds':time()-start}
        print(piv,'EMPTY',flush=True)
    else:
        dim=J.dimension();F=J.free_resolution();ranks=[F[i].rank() for i in range(len(F)+1)]
        rec={'pivot':list(piv),'empty':False,'dimension':int(dim),'resolution_length':len(F),'resolution_ranks':[int(z) for z in ranks],'generator_count':len(E),'generators':[str(f) for f in E],'seconds':time()-start}
        print(piv,'dim',dim,'pd',len(F),'ranks',ranks,'time',round(time()-start,3),flush=True)
        assert dim==7 and len(F)==5,rec
    records.append(rec)
    with open('/tmp/two_line_19073_all.json','w') as out:json.dump(records,out,indent=2)
print('ALL COMPLETE',len(records),sum(not r['empty'] for r in records),flush=True)
