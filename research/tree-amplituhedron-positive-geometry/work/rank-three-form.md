# Canonical twelve-form at eight points

Date: 2026-11-15. Status: complete current derivation, independent review pending. The ten-term parity residue candidate is the canonical form of the already proved all-positive $(k,n,m)=(3,8,4)$ pair. Its physical residues are identified directly; the conclusion is not inferred solely from a tiling theorem. Consequently the adjacent-row collision calculation now applies to the actual canonical form.

## Formula

Normalize the positive external data to

$$
Z_0=\begin{pmatrix}I_7\\1&-1&1&-1&1&-1&1\end{pmatrix},
\qquad a=(-1,1,-1,1,-1,1,-1,1).
$$

For $Y=[I_3\mid A]$, put $C=[Y\mid0]+ua$, where $u\in\mathbb C^3$. Let $L_i(C)$ be the cyclic three-minor starting at i, and let $\ell_i$ be its four affine coefficients, with constant first. For an increasing triple J write $N_J$ for the three nonconstant columns of its coefficient matrix and set

$$
R_J(Y)=\frac{\det(N_J)^4}{\prod_{i\notin J}\det(\ell_{j_1},\ell_{j_2},\ell_{j_3},\ell_i)}.
\tag{1}
$$

Choose the common top-form orientation so that the loop-8 term is the canonical form of $\operatorname{Gr}_{\geq0}(3,7)$. Then

$$
\boxed{\Omega_{\mathcal A_{8,3,4}(Z_0)}
=\left(R_{678}+R_{478}+R_{458}+R_{456}+R_{278}
+R_{258}+R_{256}+R_{238}+R_{236}+R_{234}\right)\mu.}
\tag{2}
$$

Here $\mu$ is the coordinate twelve-form with that orientation. Positive external row rescaling and a target linear isomorphism transport (2) to every positive Z. The [coefficient implementation](rank-three-form.py) and [factored determinant data](rank-three-form.json) specify the formula without expanding its common numerator.

The complementary five-subsets of the ten triples in (2) are the simplices $\{1,i,i+1,j,j+1\}$ in the pulling triangulation of a cyclic four-polytope. This is the standard parity indexing; the correspondence of triangulations and their source differential forms is established by [Galashin–Lam, *Parity duality for the amplituhedron*](https://www.math.ucla.edu/~galashin/papers/duality.pdf). The verification below only needs the specified source cells, universal residue identities, and the already proved physical facet forms.

## Source residue and orientation

The source disintegration in [corank-one-route.md](corank-one-route.md#relative-form-and-vertex-residue) is

$$
\Omega_{\operatorname{Gr}_{\geq0}(3,8)}
=\frac{\mu\wedge du_1\wedge du_2\wedge du_3}{L_1\cdots L_8},
$$

up to the common orientation. The three fiber residues at $L_j=0$, $j\in J$, give (1). Their birational source components are the following twelve-dimensional positroids. A displayed three-label rank bound means its three-minor is zero.

| J | Source condition |
| --- | --- |
| 678 | Loop 8 |
| 478 | $r(C_{81})\leq1$, $r(C_{456})\leq2$ |
| 458 | $r(C_{56})\leq1$, $r(C_{812})\leq2$ |
| 456 | Loop 6 |
| 278 | $r(C_{81})\leq1$, $r(C_{234})\leq2$ |
| 258 | $r(C_{234}),r(C_{567}),r(C_{812})\leq2$ |
| 256 | $r(C_{67})\leq1$, $r(C_{234})\leq2$ |
| 238 | $r(C_{34})\leq1$, $r(C_{812})\leq2$ |
| 236 | $r(C_{34})\leq1$, $r(C_{678})\leq2$ |
| 234 | Loop 4 |

These are the noncollapsed components; imposing the cyclic equations alone can also produce collapsed components. For two consecutive zero cyclic minors, the birational component makes their shared pair parallel. The alternative rank-two four-block component has dependent fiber normals and is not the source of (1).

The [source certificate](rank-three-form-source.py) checks the ten exact rank matroids by cyclic Gale inequalities, their dimension twelve, their zero-dimensional generic fiber, and their cyclic-zero triples. No full positroid enumeration is performed. The [retained source record](rank-three-form-source.json) contains their affine permutations and basis masks. Independent fiber equations are normal coordinates at their generic points, so the source residue has coefficient one.

Their relative orientations are common in (1). To see the signs directly, start with a strictly positive source C and set $P_i=C_i+C_{i+1}$ with the cyclic convention. Every ordered three-minor of P is a sum of nonnegative ordered minors of C, including a strictly positive term, so P is positive. The normal of $L_i$ is

$$
N_i=a_i\,\Delta_{i,i+1,i+2}(P)\,\tau_{i+2}(P),
\tag{3}
$$

where $\tau$ is the positive left twist: the right side annihilates $P_i,P_{i+1}$ and has the prescribed value on $P_{i+2}$. Expanding $(C_i+C_{i+1})\wedge(C_{i+1}+C_{i+2})$ proves (3). Positivity of the twist gives

$$
\operatorname{sgn}\det N_J=(-1)^{24-\sum J}.
$$

All ten sums are odd, so these signs agree. The coordinate change $u=(\lambda_1,-\lambda_2,\lambda_3)$ makes them all positive. One overall orientation is then fixed by the loop-8 source residue. There is no separate adjustable sign for an individual summand.

## Universal cancellation and cyclic covariance

First regard the eight rows $\ell_i$ as independent affine-hyperplane coefficients. Every possible denominator is a four-row determinant $D_K$. A four-subset K occurs once when its complement is a cyclic-polytope boundary tetrahedron, and twice when its complement is an internal tetrahedron of the pulling triangulation. There are twenty of the first kind and fifteen of the second kind.

At a generic point of $D_K=0$, the four affine hyperplanes have a common point $u_*$. If $J=K\setminus\{a\}$, the coefficient of its simple pole is

$$
\left.D_K R_J\right|_{D_K=0}
=\frac{(-1)^{\#\{j\in J:j>a\}}}{\prod_{r\notin K}L_r(u_*)}.
\tag{4}
$$

This follows directly from Cramer's rule: the other four affine determinants each equal $-\det N_J$ times $L_r(u_*)$, and their product cancels the fourth power in the numerator. The two insertion signs are opposite at every internal tetrahedron in the displayed triangulation, so all fifteen internal poles cancel.

The identity also proves independence of the pulling vertex. For an arbitrary oriented triangulation use the coefficient $(-1)^{\sum J}$ on $R_J$, up to one common sign. For fixed K, this coefficient times the insertion sign in (4) is, up to a factor depending only on K, the oriented simplex-boundary sign of the tetrahedron complementary to K. Thus internal contributions cancel, and boundary contributions depend only on the oriented boundary of the cyclic polytope. Two triangulations have the same simple residues on every possible four-row determinant. Their difference is consequently a polynomial in the independent coefficients. It has degree minus one under rescaling any one coefficient row, so that polynomial is zero.

This proves cyclic covariance of the residue sum after transporting the source and target orientations. It is a rational identity before the coefficient rows are specialized to their Grassmannian expressions. It does not use positive geometry of projected tiles.

## Only physical poles

After the universal internal cancellation, every pole is contained in the pullback of one of the twenty boundary determinants. The [exact pole certificate](rank-three-form-pole.py) factors those determinants and checks that every irreducible factor is one of the physical brackets

$$
\langle Y\,i\,i+1\,j\,j+1\rangle.
$$

The target chart contains nineteen nonconstant such polynomials; the twentieth, supported on 4567, is its nonzero pivot constant. The [certificate](rank-three-form-pole.json) records all twenty boundary determinant factorizations and the fifteen universal opposite-sign pairs. No numerical specialization is used in this factor identification.

Each individual term is the birational transport of a positroid source form. By the [pole-center theorem](positroid-pole-center.md), its target divisorial poles are simple. Therefore the sum also has at most simple poles. The only divisor missed by the chosen affine target chart is the physical pivot divisor itself, so there is no unexamined nonphysical divisor at infinity. Cyclic covariance gives its same pole and residue control.

It remains to identify the physical residues, rather than merely their support. Cyclic covariance reduces the task to the representatives 1245, 1256, and 1234.

## Separated physical residue

The physical facets 1245 and 1256 have the unique full source phases

$$
\Pi_{1245}=\{C_3=0,\ r(C_{678})\leq2\},\qquad
\Pi_{1256}=\{r(C_{34})\leq1,\ r(C_{78})\leq1\}.
$$

Both have source dimension eleven and project birationally onto their physical divisors, with the entire regularized positive pair already proved. A pole of any term on one of these divisors must, by the pole-center theorem, have a dimension-eleven source facet whose image is dense there. The [unique full-phase theorem](corank-one-separated-facet.md) forces that source facet to be the corresponding $\Pi$.

The cyclic-zero sets of these two source phases are respectively $\{1,2,3,6\}$ and $\{2,3,6,7\}$. In either case the only triple in (2) contained in that set is 236. The source certificate also verifies the actual matroid containment in the 236 source. Consequently only $R_{236}$ contributes, and its residue is the unit birational transport of $\Omega_{\Pi}$.

The source projection is defined on its positive closure, and its interior lies on the same inward side of the physical facet as the full amplituhedron. Thus the induced orientation is the required boundary orientation. These residues are exactly the established short-gap and balanced facet canonical forms.

## Consecutive physical residue

On $D_{1234}$ use the dense supported-line chart

$$
C_i=(u_i,B_i)\ (i\leq4),\qquad C_b=(0,B_b)\ (b\geq5),\qquad B_1=0,
$$

where $u_i>0$ and the bottom block has rank two. Put

$$
d_2=B_2/u_2,\quad d_3=B_3/u_3-B_2/u_2,\quad
d_4=B_4/u_4-B_3/u_3,
$$

and let $W=(d_2,d_3,d_4,B_5,B_6,B_7,B_8)$ be the lower rank-two source. Write $l_1,\ldots,l_7$ for its positive cyclic two-minors. Direct expansion gives

$$
\begin{array}{lll}
L_1=u_1u_2u_3l_1,&L_2=u_2u_3u_4l_2,&L_3=u_3u_4l_3,\\
L_4=u_4l_4,&L_5=L_6=0,&L_7=u_1l_6,\quad L_8=u_1u_2l_7.
\end{array}
\tag{5}
$$

The six source facets mapping dominantly to this physical divisor are exactly the following bridge extensions of lower seven-point residue cells:

| Upper term | Lower term | Extra description when cyclic equations alone are ambiguous |
| --- | --- | --- |
| 678 | 67 | Original loop 8 is lower loop 7 |
| 458 | 47 | Parallel original 56 gives $l_4=0$ |
| 456 | 45 | Original loop 6 is lower loop 5 |
| 258 | 27 | $l_2=l_7=0$ |
| 256 | 25 | Parallel original 67 gives $l_5=0$ |
| 236 | 23 | Parallel original 34 gives lower loop 3 |

The other four terms have no dominant source facet on this divisor. For 478 and 278, parallel 81 forces loop 8 on the positive supported-line chart, and the remaining source equation imposes one further lower constraint. For 238, parallel 34 forces lower loop 3, and its remaining cyclic condition imposes one further constraint. Their image dimensions are at most ten. The loop-4 source 234 cannot meet this chart with $u_4>0$.

Equations (5), the source table, and positivity identify the six displayed eleven-dimensional source facets. The source certificate independently records their exact rank-three positroid masks, their containment in the indicated twelve-dimensional source, their dimension eleven, and their birational image dimension. The lower residue cells are the six already used in the proved seven-point canonical form.

The canonical source form of the thirteen-dimensional consecutive parent factors with coefficient one as

$$
\Omega_{\Sigma_4}=\Omega_{\Delta^3}(u)\wedge
\Omega_{\operatorname{Gr}_{\geq0}(2,7)}(W),
\tag{6}
$$

by the positive adjacent-bridge calculation in [the unit source comparison](interval-endpoint-inheritance.md#unit-comparison-for-the-q4-height-residue). Taking the two lower positroid residues gives the canonical form of each displayed eleven-dimensional source facet, again with coefficient one. The birational pole theorem therefore identifies the residue of each upper term with the base form wedged with the corresponding lower residue term. Their induced orientations agree because the bridge coordinates are positive and every retained branch approaches the physical divisor from the amplituhedron side.

Summing these six residues and using the proved seven-point formula yields

$$
\operatorname{Res}_{D_{1234}}\left(\sum_JR_J\mu\right)
=\Omega_{\Delta^3}(u)\wedge
\Omega_{\mathcal A_{7,2,4}(Q(u))}.
\tag{7}
$$

This is precisely the consecutive-facet canonical form established in [rank-three-interval.md](rank-three-interval.md). Equality on its dense incidence chart is equality of rational forms on the entire irreducible divisor.

## Identification and collision consequence

All twenty physical residues of (2) are now the proved canonical facet forms, and there are no other poles. The [all-positive eight-point theorem](../output/eight-point-rank-three-theorem.md) supplies its canonical form independently. The difference has no divisorial poles on the smooth projective Grassmannian and is a regular top form. Since $H^0(\operatorname{Gr}(3,7),K)=0$, the difference vanishes. This proves (2), including its unit normalization.

The [adjacent collision certificate](rank-three-collision-candidate.md) is consequently a theorem about this canonical form: when two adjacent external rows coalesce transversely and the remaining seven rows stay independent,

$$
\lim_{\varepsilon\to0}\Omega_{\mathcal A_{8,3,4}(Z_\varepsilon)}
=\Omega_{\operatorname{Gr}_{\geq0}(3,7)}
$$

after the regular target normalization. The loop-8 term survives with coefficient one and the other nine terms vanish to first order after the coordinate Jacobian. The finite sum is also a fixed birational positroid expression, so the relative logarithmic pole lemma in [rank-four-consecutive.md](rank-four-consecutive.md) excludes noncoordinate vertical poles in that next interval family.

These results remove the rank-three collision and fixed-form identification obligations from the $(4,9)$ interval argument. They do not prove the remaining recursive positive geometry of its new horizontal and endpoint height pairs.
