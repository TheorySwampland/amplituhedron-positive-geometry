# Rank-two form and first residue

Research date: 2026-11-15. Status: complete top-level pole calculation and one complete class of facet pairs for $(n,k,m)=(7,2,4)$; independent review pending. This note identifies the consecutive-four residue on its dense incidence chart. The separate [closure proof](consecutive-facet-closure.md) supplies its full recursive compactification; the [assembled theorem](../output/seven-point-theorem.md) combines the results.

## Result

For the explicit six-term candidate defined below:

* Every nonphysical divisorial pole cancels. The resulting rational eight-form has exactly the fourteen physical divisors as simple poles, including the divisor outside the chosen affine chart.
* The form is cyclically invariant. An exact fiber-residue identity proves this without expanding its full numerator.
* Each of the seven facets whose support is two separated adjacent pairs, but not four consecutive labels, is isomorphic as a real pair to a positroid boundary with one loop column. Its residue is its canonical form, including the full recursive meaning on that facet.
* On a dense incidence chart of each of the seven consecutive-four facets, the residue factors as the canonical three-simplex form times the relative canonical form of an explicit six-vertex cyclic four-polytope. This establishes the dense formula, not its complete recursive extension through all degenerations.

All positive $7\times6$ external data are equivalent to the normalized model used here, by the [corank-one normalization](corank-one-route.md). Thus these results are not restricted to a special choice of positive data.

## Candidate and convention

Use

$$
Z=\begin{pmatrix}I_6\\-1&1&-1&1&-1&1\end{pmatrix},\qquad
Y=\begin{pmatrix}1&0&a&b&c&d\\0&1&e&f&g&h\end{pmatrix},
$$

and orient the chart by

$$
\mu=da\wedge db\wedge dc\wedge dd\wedge de\wedge df\wedge dg\wedge dh.
$$

The seven affine source-minor functions on the two-dimensional fiber are

$$
\begin{aligned}
L_1&=1-s-t,&L_2&=-a+(e+1)s+at,\\
L_3&=af-be-(e+f)s-(a+b)t,&L_4&=bg-cf+(f+g)s+(b+c)t,\\
L_5&=ch-dg-(g+h)s-(c+d)t,&L_6&=hs+dt,\qquad L_7=t.
\end{aligned}
$$

Write $\ell_i$ for the affine coefficient row of $L_i$, with constant coefficient first, and put

$$
D_{ij}=\det\begin{pmatrix}\ell_{i,1}&\ell_{i,2}\\\ell_{j,1}&\ell_{j,2}\end{pmatrix},
\quad D_{ijr}=\det(\ell_i,\ell_j,\ell_r),
\quad R_{ij}=\frac{D_{ij}^4}{\prod_{r\ne i,j}D_{ijr}}.
$$

The indices $1,2$ in $D_{ij}$ refer to the two nonconstant columns. The ordering is significant: $R_{ji}=-R_{ij}$. The six-term coefficient and form are

$$
S=R_{67}+R_{47}+R_{45}+R_{27}+R_{25}+R_{23},\qquad \omega=S\mu.
$$

These are the parity-triangulation residues from the preceding corank-one calculation. The relative signs are fixed by the positive source orientation; a common reversal changes the final form's sign.

## Pole support

The fourteen physical polynomials, up to a nonzero constant for each, are as follows. The constant entry means that its divisor is outside this chart.

| Support | Affine equation |
| --- | --- |
| $1234$ | $ch-dg$ |
| $1245$ | $ah-de$ |
| $1256$ | $af-be$ |
| $1267$ | $af+ag-be+bg-ce-cf$ |
| $2345$ | $h$ |
| $2356$ | $f$ |
| $2367$ | $bg-cf+f+g$ |
| $1237$ | $bg+bh-cf+ch-df-dg$ |
| $3456$ | $1$ |
| $3467$ | $c-g-1$ |
| $1347$ | $ch-c-dg-d$ |
| $4567$ | $a-e-1$ |
| $1457$ | $ah-a-de-d$ |
| $1567$ | $af-a-be-b$ |

After cancellation within each $R_{ij}$, every denominator factor has exponent one. Across all six terms there are thirteen physical factors and the following eight additional irreducible factors. Each additional factor occurs in exactly two terms.

| Additional factor $q$ | Terms containing $q$ |
| --- | --- |
| $a$ | $67,27$ |
| $bg-cf$ | $67,47$ |
| $g$ | $47,45$ |
| $af+ag+beg+bg-cef-cf$ | $47,27$ |
| $ag+a-ce-c$ | $45,25$ |
| $e$ | $27,23$ |
| $ag+ah-ceh-ch+deg+dg$ | $27,25$ |
| $ag+ah-ce-ch-de+dg$ | $25,23$ |

For each row, form $q(R_{ij}+R_{uv})$, combine its rational terms, and reduce its numerator modulo $q$. The exact remainder is zero in all eight cases. Since multiplying by $q$ removes the only possible simple pole, this proves cancellation along that divisor. These are polynomial identities, not tests at sampled positive points.

Consequently the candidate has only physical simple poles on this affine chart. The cyclic identity below transports the same conclusion across the missing divisor $D_{3456}$; no additional divisor can be hidden outside the chart, whose complement is precisely that irreducible divisor. Nonvanishing of the two residue types below proves, by cyclicity, that all fourteen poles are present.

## Cyclic identity

For any fixed $i$, the ordered fiber residues satisfy

$$
\sum_{j\ne i}R_{ij}=0.
\tag{1}
$$

To prove this, first take the residue of $ds\wedge dt/\prod_r L_r$ on $L_i=0$. On the resulting projective line it is a constant times $d\tau/\prod_{j\ne i}(\tau-r_j)$ for generic coefficients. There are six finite poles and no pole at infinity, so their residues sum to zero. Equivalently, the coefficient of degree five in the Lagrange interpolation formula for the constant polynomial is zero. The identity extends to all target points as an identity of rational functions.

Let

$$
S'=R_{71}+R_{51}+R_{56}+R_{31}+R_{36}+R_{34}
$$

be the coefficient with every label advanced by one. Antisymmetry gives the explicit combinatorial identity

$$
S-S'=\sum_{i\in\{1,2,4,6\}}\sum_{j\in\{3,5,7\}}R_{ij}
=\sum_{i\in\{1,2,4,6\}}\sum_{j\ne i}R_{ij}=0.
\tag{2}
$$

The second equality cancels all edges internal to $\{1,2,4,6\}$. Thus this is a sum of the four identities (1).

For clarity, this label shift is an actual target automorphism. The positive cyclic source operation is $C'=(C_2,\ldots,C_7,-C_1)$. It descends to $Y\mapsto YG$, where

$$
G=\begin{pmatrix}
1&-1&1&-1&1&-1\\
1&0&0&0&0&0\\
0&1&0&0&0&0\\
0&0&1&0&0&0\\
0&0&0&1&0&0\\
0&0&0&0&1&0
\end{pmatrix},\qquad\det G=1.
$$

The first two columns of $YG$ have determinant $m=1-a+e$. Renormalizing them to $I_2$ changes the affine eight-volume by $m^{-6}$, the usual Grassmannian fractional-linear Jacobian $\det(G)^2/\det((YG)_{12})^6$. The cyclic source operation preserves its canonical form and sends $L_i$ to $L_{i+1}$. Therefore its induced target pullback sends $R_{ij}\mu$ to $R_{i+1,j+1}\mu$. Equation (2) proves $\sigma^*\omega=\omega$, including the correct top-form Jacobian. It is not merely invariance of an unweighted rational coefficient.

## Separated-pair facet

Consider $P=ah-de$, the physical divisor $D_{1245}$. It occurs only in $R_{23}$, which is

$$
R_{23}=-\frac{1}
{eP(a-e-1)(af-a-be-b)(af+ag-be+bg-ce-cf)(ag+ah-ce-ch-de+dg)}.
$$

On the chart $a\ne0$, put $h=de/a$. With the normal differential last, the residue is

$$
\operatorname{Res}_{P=0}\omega
=-\frac{da\wedge db\wedge dc\wedge dd\wedge de\wedge df\wedge dg}
{e(a+d)(ag-ce)(a-e-1)(af-a-be-b)(af+ag-be+bg-ce-cf)}.
\tag{3}
$$

This rational expression is the canonical form of the entire actual facet pair, for the following geometric reason.

Let $T$ be the closed positroid region in $\operatorname{Gr}_{\geq0}(2,7)$ defined by the loop $C_3=0$ and $\Delta_{67}=0$. Deleting row $3$ from $Z$ gives an invertible $6\times6$ matrix, so projection is an algebraic isomorphism from the full Grassmannian on the remaining six labels to the target Grassmannian. The cyclic boundary $\Delta_{67}=0$ of that source positive Grassmannian maps to $D_{1245}$. Thus $(D_{1245},\Phi_Z(T))$ is a positive geometry with its full recursive boundary structure.

It remains to identify its region with the actual facet, rather than only a subset. Take a point on $D_{1245}$ at which no other physical bracket vanishes, and choose a nonnegative lift $C$. Positivity forces $\operatorname{rank}(C_3,C_6,C_7)\leq1$. Suppose $C_3\ne0$.

* If $C_6$ is a positive multiple of $C_3$, positivity sandwiches $C_4,C_5$ onto the same line; then the complementary triple $345$ has rank one and $D_{1267}$ also vanishes.
* If $C_6$ is a negative multiple, all columns outside the interval $[3,6]$ are on that line or zero. In particular, $127$ has rank one and $D_{3456}$ also vanishes.
* If $C_6=0$ but $C_7\ne0$, the same argument applied to $3,7$ gives either rank one on $345$, or rank one on $123$. Hence $D_{1267}$ or $D_{4567}$ vanishes.
* If $C_6=C_7=0$, the triple $567$ has rank at most one and $D_{1234}$ vanishes.

Each conclusion contradicts the choice of the target point. The sandwich argument follows immediately from the two nonnegative determinants with a column between equal-ray endpoints; for opposite-ray endpoints, apply it to columns outside the interval. Therefore $C_3=0$, and the lift belongs to $T$.

The open cell of $T$ has exactly the one physical zero $1245$, maps isomorphically to a seven-dimensional open subset of the facet, and its image is dense in $\Phi_Z(T)$. Points avoiding the other thirteen physical divisors are dense in the actual facet region. Finally, $\Phi_Z(T)$ is closed, as the continuous image of a compact region. These facts prove equality with the actual facet region, including its boundary.

The source loop section is explicit: in the affine fiber it is $s=a,t=-e$. It is the vertex defining $R_{23}$, and its source cyclic minor $\Delta_{67}$ becomes exactly $P$. Hence residue compatibility under this ambient isomorphism proves that (3) is the canonical facet form. Cyclicity gives the same conclusion for all seven nonconsecutive physical supports.

## Consecutive-four facet

Set $F=ch-dg$, corresponding to $D_{1234}$. Only $R_{67},R_{45},R_{25}$ have a pole at its generic point. Use the incidence coordinates

$$
a=q-px,\quad b=r-py,\quad c=-pz,\quad d=-pw,
\quad e=x,\quad f=y,\quad g=z,\quad h=w.
\tag{4}
$$

The line $Y\cap\operatorname{span}(Z_1,\ldots,Z_4)$ then has coordinates $(1,p,q,r)$, with $p,q,r>0$ on the positive base chart. In its quotient, choose the five-coordinate basis given by $Z_2,\ldots,Z_6$. The six rays are

$$
Q(p,q,r)=\begin{pmatrix}
p&q&r&0&0\\
0&q&r&0&0\\
0&0&1&0&0\\
0&0&0&1&0\\
0&0&0&0&1\\
p+1&q-1&r+1&-1&1
\end{pmatrix},
\qquad v=(1,x,y,z,w).
\tag{5}
$$

This is the positive six-ray configuration from [the consecutive facet construction](consecutive-facet.md). Its ordered five-minors are

$$
q(1+p),\ p+q,\ p(q+r),\ pq,\ pq,\ pq,
$$

so every interior base point gives a cyclic four-polytope.

For a five-element row set $J$, define its relative simplex-form coefficient by

$$
[J]_Q(v)=\frac{\det(Q_J)^4}
{\prod_{j\in J}\det(v,Q_{J\setminus\{j\}})},
$$

with each $Q$ row list in increasing order. Exact determinant simplification gives the three separate identities

$$
\begin{aligned}
\left.FR_{67}\right|_{(4)}&=\frac{[12345]_Q(v)}{pqr},\\
\left.FR_{45}\right|_{(4)}&=\frac{[12356]_Q(v)}{pqr},\\
\left.FR_{25}\right|_{(4)}&=\frac{[13456]_Q(v)}{pqr}.
\end{aligned}
\tag{6}
$$

Here $F$ is canceled before substitution, and $FR_{ij}$ denotes its ordinary product with the rational coefficient, not an additional residue operation.

The Jacobian is exact: solving for $d$ first gives the residue coefficient $-FR/g$ relative to $da\,db\,dc\,de\,df\,dg\,dh$, and (4) has Jacobian $-z=-g$ from $(p,q,r,x,y,z,w)$ to these seven coordinates. The two factors cancel. Since the three simplices in (6) triangulate the six-vertex cyclic four-polytope, summing (6) yields

$$
\boxed{
\operatorname{Res}_{F=0}\omega
=\frac{dp\wedge dq\wedge dr}{pqr}
\wedge\Omega\bigl(C(Q(p,q,r))\bigr).
}
\tag{7}
$$

The fiber form on the right is relative: $p,q,r$ are held fixed when taking its four differentials. Mixed base differentials do not affect the displayed wedge. This proves nonvanishing and the dense residue formula, with the same normalization as the canonical forms of the base simplex and each fiber polytope.

Equation (7) does not alone establish the canonical form of the *compactified facet pair*. The six rays can coincide as base coordinates vanish, and higher incidence $Y\subset\operatorname{span}(Z_1,\ldots,Z_4)$ introduces exceptional strata in the incidence resolution. The earlier consecutive-facet note describes those issues. No compactification theorem is assumed here.

## Computation record

[rank-two-form.py](rank-two-form.py) retains the exact calculations. From this unit, run

```text
uv run --with sympy==1.14.0 work/rank-two-form.py pole
uv run --with sympy==1.14.0 work/rank-two-form.py facet
uv run --with sympy==1.14.0 work/rank-two-form.py symmetry
```

The retained code combines the computations executed during this batch. The recorded outputs were:

```text
Eight additional-factor residue numerator remainders: 0,0,0,0,0,0,0,0
Distinct denominator factors: 21
Additional factor count: 8
All individual denominator powers: 1
Separated-facet coefficient difference: 0
Consecutive term/simplex ratios: 1,1,1
Universal six-root residue numerator: 0
Cyclic difference equals complete cut: True
Target cyclic matrix determinant: 1
```

The unchanged double-residue calculation from the previous batch was not rerun. The new calculation treats every top-level candidate denominator and both cyclic classes of first facet; it does not enumerate deeper recursive residue flags.
