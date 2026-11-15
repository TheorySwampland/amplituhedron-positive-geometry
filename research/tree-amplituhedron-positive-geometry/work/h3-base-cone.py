"""Exact H3 base height-cone certificate; run with uv run sage -python FILE."""
from collections import Counter
from itertools import combinations, permutations
import json
from pathlib import Path
from sage.all import QQ, ZZ, matrix, vector, Polyhedron

HERE=Path(__file__).resolve().parent
A=(0,1,2); B=(4,5,6)

def subset(block):
    return [tuple(x for j,x in enumerate(block) if mask>>j&1) for mask in range(1,1<<len(block))]

def cells():
    for left in subset(A):
      for right in subset(B):
        for kind in ('three','left_merge','right_merge','wrap_merge','middle_loop'):
          c=[(0,0)]*7
          if kind=='three': dirs=((1,0),(1,1),(0,1))
          elif kind=='left_merge': dirs=((1,0),(1,0),(0,1))
          elif kind=='right_merge': dirs=((1,0),(0,1),(0,1))
          elif kind=='wrap_merge': dirs=((1,0),(0,1),(-1,0))
          else: dirs=((1,0),(0,0),(0,1))
          for i in left:c[i]=dirs[0]
          c[3]=dirs[1]
          for i in right:c[i]=dirs[2]
          yield kind,left,right,matrix(QQ,c).transpose()
    for side in (0,1):
      for active in subset(A if side==0 else B):
        c=[(0,0)]*7
        for i in active:c[i]=(1,0) if side==0 else (0,1)
        c[3]=(0,1) if side==0 else (1,0)
        yield 'right_absent' if side==0 else 'left_absent',active if side==0 else (),active if side else (),matrix(QQ,c).transpose()

def certify(base,height):
    h=len(height); m=h+1
    rays=[list(v)+[0] for v in height]+[[0]*7+[1]]
    baserows=[list(base.row(j))+[0] for j in range(2)]
    selections=list(combinations(range(m),5)) if m>=5 else [tuple(range(m))]
    signatures=[]; counts=[]
    for selected in selections:
      M=matrix(QQ,baserows+[rays[i] for i in selected])
      vals=[M.matrix_from_columns(cc).det() for cc in combinations(range(8),M.nrows())]
      signs={int(v.sign()) for v in vals if v}
      counts.append(sum(bool(v) for v in vals))
      signatures.append(next(iter(signs)) if len(signs)==1 else 0)
    if not all(signatures):return None,signatures,counts
    if m<=5:return list(range(h)),signatures,counts
    for order in permutations(range(h)):
      full=order+(h,); ss=[]
      for positions in combinations(range(m),5):
        chosen=tuple(full[i] for i in positions)
        natural=tuple(sorted(chosen))
        inversions=sum(chosen[i]>chosen[j] for i in range(5) for j in range(i+1,5))
        ss.append(signatures[selections.index(natural)]*((-1)**inversions))
      if len(set(ss))==1:return list(order),ss,counts
    return None,signatures,counts

def generic_source(base,height):
    # Every nonzero height inequality is strict on the sum of all extreme rays.
    b=sum((vector(QQ,r) for r in height),vector(QQ,[0]*7))
    C=matrix(QQ,[list(base.row(0))+[0],list(base.row(1))+[0],list(b)+[1]])
    kernel=(-1,1,-1,1,-1,1,-1,1)
    equations=[]; nonbasis=[]
    for triple in combinations(range(8),3):
      M=C.matrix_from_columns(triple)
      if M.det():continue
      nonbasis.append([i+1 for i in triple]); row=[]
      for j in range(3):
        N=matrix(M); N.set_row(j,[kernel[i] for i in triple]); row.append(N.det())
      equations.append(row)
    fiber=3-matrix(QQ,equations).rank() if equations else 3
    return nonbasis,int(fiber)

records=[]
for kind,left,right,T in cells():
    basis=[(i,j) for i,j in combinations(range(7),2) if T.matrix_from_columns([i,j]).det()]
    pivot=basis[0]; free=[i for i in range(7) if i not in pivot]
    normals=[]
    for trip in combinations(range(7),3):
      row=[]
      for i in free:
        other=[j for j in trip if j!=i]
        row.append((-1)**trip.index(i)*T.matrix_from_columns(other).det() if i in trip else QQ(0))
      if any(row):normals.append(row)
    cone=Polyhedron(ieqs=[[0]+row for row in normals],base_ring=QQ)
    rr=cone.rays_list(); ll=cone.lines_list()
    heights=[]
    for ray in rr:
      full=[QQ(0)]*7
      for i,v in zip(free,ray):full[i]=v
      heights.append(full)
    order,signatures,counts=certify(T,heights)
    nonbasis,fiber=generic_source(T,heights)
    base_dimension=len([i for i in range(7) if any(T.column(i))])+(3 if kind=='three' else 2)-4
    records.append(dict(kind=kind,left=[i+1 for i in left],right=[i+1 for i in right],
      basis=[[i+1,j+1] for i,j in basis],base_dimension=base_dimension,
      base=[[str(T[i,j]) for j in range(7)] for i in range(2)],height_dimension=int(cone.dim()),ray_count=len(rr),lineality_dimension=len(ll),
      height_ray=[[str(x) for x in v] for v in heights],quotient_order=order,coefficient_sign=signatures,nonzero_minor_count=counts,
      generic_source_nonbasis=nonbasis,generic_source_dimension=base_dimension+int(cone.dim()),source_fiber_dimension=fiber,
      image_dimension=base_dimension+int(cone.dim())-fiber))
summary=dict(base_cell_count=len(records),height_dimension_count=dict(sorted(Counter(r['height_dimension'] for r in records).items())),
 simplicial_count=sum(r['height_dimension']==r['ray_count'] and not r['lineality_dimension'] for r in records),
 quotient_certificate_count=sum(r['quotient_order'] is not None for r in records),
 source_fiber_count=[dict(height_dimension=h,fiber_dimension=f,count=n) for (h,f),n in sorted(Counter((r['height_dimension'],r['source_fiber_dimension']) for r in records).items())],
 by_kind={k:dict(sorted(Counter(r['height_dimension'] for r in records if r['kind']==k).items())) for k in sorted({r['kind'] for r in records})})
assert len(records)==259
assert summary['simplicial_count']==259 and summary['quotient_certificate_count']==259
(HERE/'h3-base-cone.json').write_text(json.dumps(dict(summary=summary,cell=records),indent=2)+'\n')
print(json.dumps(summary,indent=2))
print('failed',[(r['kind'],r['left'],r['right'],r['height_dimension'],r['coefficient_sign']) for r in records if r['quotient_order'] is None])
