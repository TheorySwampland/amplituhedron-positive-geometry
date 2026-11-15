# Rank-three U closure catalog

Date: 2026-11-15. Scope: the complete loop-free source recursion of the six balanced core-minor boundary regions U in \((3,8,4)\). Status: all 87 image orbits, representing 290 source cells, have normal ambient closures and complete positive-geometry recursion for every positive external matrix; independent review pending.

## Result

Starting with the six ten-dimensional U source cells, follow only source positroid facets whose dimension is preserved by projection. This reaches all 290 proper loop-free birational descendants of the balanced source phase, comprising 87 orbits under the marked-pair cyclic/reflection group.

The [birational frontier theorem](rank-three-u-closure.md) identifies these arrows with actual regularized boundary recursion. A child with a source loop is an established positive geometry under an invertible seven-row map and needs no further image-normality argument. A contracted source facet contributes no codimension-one image boundary.

The full U problem reduces to normality of the image closures represented by this finite list. Every such image satisfies \(R_1\); the image models and final exact chart certificates below now supply \(S_2\) in every case. Pole support, residue matching, uniqueness for a normal image, and the actual positive boundary regions are supplied by the established source-to-image theorem.

The completed theorem mapping proves normality and full positive geometry for all 87 orbits representing 290 source cells. The final two seven-dimensional cases, IDs 19073 and 23094, are normal by exact Cohen–Macaulay certificates on all 35 standard target charts. This closes both marked-symmetry U root orbits, and hence all six U regions.

Normality and full-positive-geometry status remain separate fields in [the machine-readable catalog](rank-three/closure-catalog.json); both are now true for every orbit. The original 21 normality targets and their theorem references are retained in “original_normality_target”, while “remaining_normality_target” is empty. The “orbit” field retains all basis masks, source conditions, physical zeros, child relations, and relative-fiber data.

## Artifact

* [Closure and relative-fiber script](rank-three/closure-catalog.py).
* [Complete closure data](rank-three/closure-catalog.json).
* [Earlier core convention and basis masks](rank-three-core-catalog.md).

Reproduce from the repository root:

~~~sh
uv run python research/tree-amplituhedron-positive-geometry/work/rank-three/closure-catalog.py
~~~

The script reuses the retained 302 loop-free core states. Its additional enumeration expands the 883 six-label positroids, including loops, with the two marked-column splitting choices. This produces 6,435 source cells in the balanced closure and is used to compute new relative complex-fiber information at loop strata. It does not repeat a numerical rank experiment.

Each of the 87 records contains its basis mask, source model, dimension-preserving child-orbit IDs, any contracted source facet, and the maximal positive source strata where its *closed-parent* complex fiber jumps.

## Exact recursive closure

The six roots have source dimension ten and fiber dimension zero. A source-cell containment is tested by basis inclusion. A codimension-one source child of a birational parent either has fiber dimension zero and becomes a boundary arrow, or has positive fiber dimension and is omitted from the first-boundary recursion.

All 290 proper loop-free birational cells are reached. The only birational loop-free balanced cell not reached is the eleven-dimensional balanced top cell itself.

| Source and image dimension | Reached cells | Marked-symmetry orbits |
| ---: | ---: | ---: |
| 5 | 44 | 14 |
| 6 | 86 | 24 |
| 7 | 83 | 25 |
| 8 | 50 | 14 |
| 9 | 21 | 8 |
| 10 | 6 | 2 |
| Total | 290 | 87 |

These are counts of source models for recursively prescribed pairs. They are not asserted to count pairwise distinct complex varieties: different source models can share an ambient image while defining different positive regions.

Exactly 48 cells, in 12 orbits, have at least one contracting source positroid facet. The distribution is four cells in one eight-dimensional orbit, sixteen cells in four seven-dimensional orbits, and twenty-eight cells in seven six-dimensional orbits. The other 242 cells have no contracted positroid facet.

The contracting-parent orbit IDs are:

* Dimension eight: 19055.
* Dimension seven: 25695, 26347, 19065, 12515.
* Dimension six: 26381, 26628, 25670, 25703, 26357, 26521, 26515.

This flag identifies contractions in the positive source boundary. It is not used as a substitute for normality, and does not by itself classify every exceptional complex valuation.

## Source model table

A “direction” means a projective parallel class of the compressed six-label rank-three configuration. A line-size pattern lists the numbers of distinct directions in its nontrivial rank-two flats. The two marked positions remain part of the orbit data.

| Source dimension | Simple source configuration | Orbit count | Cell count |
| ---: | --- | ---: | ---: |
| 5 | Three rank-one components | 14 | 44 |
| 6 | A rank-one component times a rank-two configuration on three directions | 24 | 86 |
| 7 | A rank-one component times rank two on four directions | 10 | 36 |
| 7 | Uniform rank three on four directions | 6 | 15 |
| 7 | Five directions, line pattern \(3,3\) | 9 | 32 |
| 8 | A rank-one component times rank two on five directions | 2 | 6 |
| 8 | Five directions, line pattern \(3\) | 8 | 30 |
| 8 | Six directions, line pattern \(3,4\) | 3 | 12 |
| 8 | Six directions, line pattern \(3,3,3\) | 1 | 2 |
| 9 | Six directions, one four-point line | 2 | 6 |
| 9 | Uniform rank three on five directions | 2 | 6 |
| 9 | Six directions, line pattern \(3,3\) | 4 | 9 |
| 10 | Six directions, one three-point line | 2 | 6 |

This is a finite source-incidence model classification. Equal entries in the table do not imply that all their marked image varieties are isomorphic.

The three-rank-one family is completely proved positive in [the block-image theorem](rank-three-block-image.md), including nonconsecutive noncrossing blocks. The uniform four-direction family has normal images with rational singularities by [the four-block theorem](rank-three-four-block.md). The two ten-dimensional U ambients are normal two-physical-divisor intersections. Further normal models are proved below.

## A six-dimensional auxiliary-flag family

Suppose the source matroid is a rank-one block \(A\), of size \(a\geq2\), times a rank-two configuration on three parallel classes \(B,C,D\), with \(B,C\) singleton and \(|D|=6-a\). The relevant balanced-catalog cases have \(a=2,3,4\).

Put

\[
L=\operatorname{span}Z_A,\qquad
R=\operatorname{span}Z_{A^c},\qquad
S=\operatorname{span}(Z_B,Z_C).
\]

Then \(\dim L=a\), \(\dim R=8-a\), \(L\cap R=K\) is a line, and \(K\cap S=0\). These follow from independence of any seven external rows and the full support of the unique external relation.

The source variety is the product of a line in the \(A\)-coordinate block and a two-plane in the other block meeting the two-coordinate space \(B\cup C\). Its image closure is exactly

\[
W=\{Y:
\dim(Y\cap L)\geq1,\quad
\dim(Y\cap R)\geq2,\quad
\dim(Y\cap S)\geq1\}.
\tag{1}
\]

To prove equality, the source conditions give inclusion. A dense point of the displayed locus is \(Y=\ell\oplus T\), with \(\ell\subset L\), \(T\subset R\), \(\dim T=2\), and \(T\cap S\ne0\). Its parameter count is

\[
(a-1)+\dim\{T\in\operatorname{Gr}(2,R):T\cap S\ne0\}
=(a-1)+(7-a)=6.
\]

If \(Y\subset R\), it contains \(K\); choose a two-plane \(T\subset Y\) complementary to \(K\) and meeting \(S\), then approach \(K\) by lines in \(L\setminus R\). This shows that the remaining locus is in the closure of the dense description. Hence (1) is irreducible and equals the six-dimensional source image.

Choose a basis ordered as

\[
(\text{\(a-1\) directions in }L/K,\ K,\
\text{remaining directions in }R/(K+S),\ S_1,S_2).
\]

In this basis, \(L\), \(R\), and \(S\) are cyclic-interval coordinate subspaces. Equation (1) is an irreducible interval-rank positroid variety, so it is normal and has rational singularities.

This proves normality for the following seven orbits:

\[
19097,\ 12563,\ 21522,\ 12534,\ 18449,\ 20066,\ 21030.
\]

They contain 22 source cells. All their dimension-preserving source facets are loop images or the already proved three-rank-one block pairs. The conditional source-to-image theorem therefore proves their full positive geometry.

For orbit 12534, \(A=56\), \(B=1\), \(C=2\), and \(D=3478\). The \(R\)-rank condition is automatic, reducing (1) to the especially simple normal model

\[
W=\{Y:Y\cap L_{12}\ne0,\quad Y\cap L_{56}\ne0\}.
\tag{2}
\]

This is one of the two nonloop birational charts needed to cover the six-dimensional antiparallel contraction image.

## Seven further six-dimensional coloop models

Suppose the rank-one component is an original singleton label \(i\). Every source plane then contains \(e_i\), and every target plane contains \(Z_i\). Quotient by these fixed lines. With the usual column signs for contracting a positive coloop, the residual external matrix is positive of size \(7\times6\), and the residual source is rank two with three parallel classes.

Two size patterns suffice for seven additional orbits:

* For class sizes \((4,2,1)\), the source has a line supported on the complement of the four-column class. Its image closure is the six-dimensional Schubert locus of two-planes meeting the corresponding three-plane in the six-dimensional quotient.
* For class sizes \((3,3,1)\), each three-column class gives a physical divisor equation. The two complementary four-planes intersect in dimension two, so their intersection is an irreducible normal six-dimensional two-divisor variety.

In both cases the catalog gives image dimension six, so the inclusions into these irreducible six-dimensional varieties are equalities. These statements identify the ambient varieties; the positive region is the specified source image, not automatically the whole positive region of a larger amplituhedron face.

The \((4,2,1)\) orbit IDs are

\[
26381,\ 26357,\ 26628,\ 25670,
\]

and the \((3,3,1)\) IDs are

\[
26521,\ 25703,\ 26515.
\]

Each has orbit size four. Every dimension-preserving child is a loop pair or a proved bottom three-block pair. Contracted bottom facets do not contribute a first boundary. Thus all seven source image pairs are positive geometries by the same induction.

Together with the preceding auxiliary-flag family, these explicit arguments cover fourteen of the twenty-four six-dimensional orbits. The uniform extension below covers the rest.

## All singleton-coloop models

The two further six-dimensional singleton-coloop orbits 25720 and 26365 have residual rank-two parallel-class sizes \((3,2,2)\). Their image normality follows from a rank-two specialization of the universal-incidence proof in [the four-block note](rank-three-four-block.md).

For a rank-two source on three blocks of seven labels, form the universal three-plane \(H\) containing the source two-plane. In a frame of \(H\), the block matrices are \(M_i:\mathbb C^{a_i}\to\mathbb C^3\). A hyperplane \(V=\ker\lambda\subset H\) has rank at most one on each block precisely when

\[
\operatorname{rank}(M_i\bmod\lambda)\leq1.
\]

For each nonsingleton block, this is the one-step quiver incidence with central subspace dimension one and leaf subspace dimension \(a_i-1\). There are at most three nontrivial leaves. The resulting quiver is Dynkin \(A_2,A_3\), or \(D_4\). A generic tuple has rank-two block images with a common line; its quotient directions in \(\mathbb C^2\) form at most three distinct projective points, on which the residual projective linear group acts transitively. Thus the incidence image is a one-step orbit closure. Lőrincz–Weyman Theorem 3.6, as used in the four-block proof, gives normality and rational singularities.

Passing from full-rank frames to the Grassmannian preserves these properties. Adjoin a kernel line in the universal three-plane and restrict to lines with all coordinates nonzero. The diagonal-torus product trivialization from the same proof identifies every fixed-kernel fiber with a factor of this normal rational-singularity space. Its fiber is the reduced corank-one image closure. Hence the residual \((3,2,2)\) image is normal. Its six-dimensional image is birational by the existing fiber count. The source-to-image induction now proves positive geometry for both orbits.

The same coloop quotient settles all five seven-dimensional singleton-coloop orbits

\[
26353,\ 26363,\ 26513,\ 26347,\ 25695.
\]

Their residual rank-two images have dimension seven inside the smooth eight-fold \(\operatorname{Gr}(2,6)\). An irreducible codimension-one subvariety of a smooth variety is locally Cartier, hence Cohen–Macaulay. The completed-graph theorem supplies \(R_1\), so these images are normal. Their required nonloop children are precisely the now proved six-dimensional coloop models.

Finally, orbit 26345 has a singleton coloop and an eight-dimensional residual image. That image is the whole smooth \(\operatorname{Gr}(2,6)\); its seven-dimensional coloop children are already covered. This orbit is therefore a positive geometry as well.

## Completion of every rank-one times rank-two model

The [disjoint product theorem](disjoint-product-theorem.md) now proves the closed positive geometry for every complementary cyclic split \(p|(8-p)\), with \(3\leq p\leq6\), and every rank-two positroid factor on the first block. Its scope includes all positroid boundary faces of that factor.

For a source matroid with connected-component ranks \(1,2\), the two component supports are complementary cyclic intervals. This follows from the noncrossing partition property of positroid connected components: two complementary blocks cannot each meet both arcs cut out by the other. Rotate the rank-three ordering to put the rank-two block first; its source product is then the standard nonnegative direct sum, with no additional cyclic sign.

If the rank-one block has size \(a\geq2\), the rank-two block has size \(p=8-a\), and every catalog case lies in \(3\leq p\leq6\). It is therefore exactly covered by the disjoint theorem, including its full image closure and boundary recursion. When \(a=1\), the preceding coloop arguments cover the three-, four-, and five-direction residual cases.

Thus all thirty-six rank-one-times-rank-two orbits are now proved positive geometries: twenty-four in dimension six, ten in dimension seven, and two in dimension eight. This is a theorem-to-source-model identification, not an inference from dimension counts.

## Completion of every uniform-four-direction model

All six uniform-four-direction image orbits are normal by the four-block theorem. Every required nonloop source facet has a rank-one component and a rank-two three-direction factor, and is now covered by the preceding section; loop facets are established seven-row images. Consequently all six are full positive geometries:

\[
19089,\quad21518,\quad20042,\quad18431,\quad7498,\quad8099.
\]

Their original block sizes are of types \((4,2,1,1)\), \((3,3,1,1)\), \((3,2,2,1)\), and \((2,2,2,2)\). Together with the fourteen bottom three-block orbits and thirty-six direct-sum orbits, they give the fifty-six completed positive-geometry orbits.

## Direct nine-dimensional normal models

Three image identifications follow immediately from supported source subspaces and the catalog dimension:

| Orbit ID | Normal image model |
| ---: | --- |
| 19053 | \(\{Y:Y\cap L_{12}\ne0\}\) |
| 18409 | \(\{Y:\dim(Y\cap L_{125})\geq1,\ \dim(Y\cap L_{12345})\geq2\}\) |
| 18419 | \(\{Y:Y\cap L_{234}\ne0,\ Y\cap L_{1256}\ne0\}\) |

The first two are Schubert varieties, of dimension nine. For the third, the fixed three-plane and four-plane meet in one line. Choosing distinct intersection lines and a three-plane containing them gives dimension nine. Points containing the common line are limits of this locus: every such three-plane meets the six-dimensional sum in at least two dimensions, supplying the limiting two-plane. The incidence locus is therefore irreducible. A common basis makes both fixed subspaces cyclic intervals, so it is a normal positroid variety.

Two further orbits, 11341 and 20970, have common-basis triple-intersection models. Their physical triples are respectively

\[
(1234,1256,5678),\qquad
(2345,1256,1678).
\]

In each case the two outer four-planes \(A,C\) intersect in a line \(K\), while the middle four-plane is \(B=U\oplus V\), where \(U=A\cap B\) and \(V=C\cap B\) are two-planes and \(K\not\subset B\). Choose a basis in the cyclic order

\[
(e_A,U_1,U_2,V_1,V_2,e_C,K).
\]

Then \(A,B,C\) are the cyclic four-intervals \(7123\), \(2345\), and \(4567\). The intersection of their divisor equations has positroid irreducible components. The outer two-divisor intersection is irreducible of dimension ten; the third equation is nonzero there, as witnessed by the plane \(\operatorname{span}(K,e_A,e_C)\), which avoids \(B\). Thus every component has dimension nine. The catalog image has dimension nine and is one such component, proving normality.

Normality of these nine-dimensional ambients does not by itself complete their positive-geometry induction; recursive completion requires normality of every lower image encountered.

The other three nine-dimensional orbits 18681, 18403, and 21000 are normal by the [nine-dimensional theorem in the U closure note](rank-three-u-closure.md#nine-dimensional-normality-theorem): the first two use linkage in reduced triple complete intersections to a Cohen–Macaulay Schubert or Grassmannian residual component; the third is an irreducible reduced complete intersection. Together with the models above, this settles normality of all eight nine-dimensional orbits. Completion of the lower image models now proves their full positive geometries as well.

## Relative complex fiber at a boundary cell

The cell fiber dimension and the fiber of its *closed parent variety* are different. The latter can be positive at a loop stratum even when positivity leaves one lift.

Let \(\Lambda\subseteq\Pi_\Gamma\) be source positroids and let \(C\) lie in the positive cell of \(\Lambda\). For every cyclic interval \(J\), write \(r_\Lambda(J)\leq r_\Gamma(J)\). Under the rank-one fiber update \(C+ua^{\mathsf T}\),

\[
U_\Gamma(C)=
\bigcap_{\substack{J\text{ cyclic interval}\\
r_\Lambda(J)=r_\Gamma(J)<\min(3,|J|)}}
\operatorname{colspan}(C_J).
\tag{3}
\]

If the current interval rank is strictly below the parent's bound, a rank-one update cannot violate that bound, so it imposes no condition. If the ranks agree below the maximum, the alternating kernel restriction is outside the row space and the rank-one update lemma gives precisely the displayed span condition.

For rank three, the dimension of (3) is again combinatorial on the positive cell. An active zero span forces zero dimension. An active line gives a line or zero according to matroid containment. Otherwise the active rank-two interval planes are polygon-edge planes, or belong to the two-plane antiparallel configuration. Any three distinct polygon-edge planes have zero common intersection; the antiparallel case has at most two planes. Hence \(p\) distinct active planes give dimension \(\max(3-p,0)\).

This extends the minimal-cell fiber rule to every closed-parent/child pair, including entire marked columns becoming zero. It computes the complex affine fiber at every positive point of a child cell, and therefore its generic complex rank; additional jumps at purely nonpositive complex points are not excluded.

For either ten-dimensional U representative, the largest positive image dimensions carrying relative complex fibers of dimensions one, two, and three are:

| Relative complex fiber dimension | Maximum image dimension |
| ---: | ---: |
| 1 | 6 |
| 2 | 3 |
| 3 | 1 |

For example, at the root with core equation \(\Delta_{456}=0\), vanishing of the whole marked pair \(A=34\) leaves a generic one-dimensional complex parent fiber on a six-dimensional source image. These points still have zero-dimensional positive cell fibers because they have source loops. When both marked pairs vanish, the generic remaining core constraint leaves a two-dimensional complex fiber. A further rank-one degeneration of its two unmarked columns makes the relative complex fiber three-dimensional.

The JSON records the complete maximal rank-jump source strata for every one of the 87 parent orbits. Pointwise positive singleton fibers must not be substituted for a complex local isomorphism at these strata.

## Birational covers of contracted image regions

There are eleven loop-free cells with positive-dimensional fibers, forming five marked-symmetry orbits. For each such cell, the compact positive image is covered by six full-dimensional birational images of source facets:

| Contracting parent orbit | Source/image dimension | Loop cover | Loop-free cover |
| ---: | --- | ---: | ---: |
| 12509 | \(7/6\) | 4 | 2 |
| 25697 | \(6/5\) | 5 | 1 |
| 26767 | \(5/4\) | 6 | 0 |
| 25707 | \(5/4\) | 6 | 0 |
| 25672 | \(5/4\) | 6 | 0 |

For a generic target, the positive fiber is a compact interval. Its vertices lie in source strata of the same dimension as the image, with zero-dimensional fiber. The catalog gives the six possibilities. Density and compactness extend their union to the whole closed positive image. This is a cover; disjoint interiors or a canonical signed triangulation are not asserted.

The two nonloop six-dimensional covers in the first row belong to orbit 12534, now proved positive using (2). The nonloop five-dimensional cover in the second row is a proved bottom three-block pair. Thus every piece of all five covers is an established positive geometry.

The loop covers alone do not suffice in the first row. For the antiparallel matrix in the separated-facet note, the feasible fiber is \(q\in[-1/2,1/2]\). At its two endpoints the new equalities are parallelism of columns \(12\) and \(56\), respectively; none of the eight columns is zero. These targets lie in the two nonloop covers and in none of the four loop-descendant covers of that parent.

## Six-direction eight-dimensional model

All four six-direction eight-dimensional image orbits are now normal and Cohen–Macaulay by the [six-direction theorem](rank-three-six-direction.md): 19055 is a two-subspace incidence positroid, 10780 and 21018 are irreducible reduced Cartier sections of nine-dimensional incidence positroids, and 21002 is an irreducible reduced Cartier section of the known Cohen–Macaulay ninefold 18403. The proof includes dimension bounds for every exceptional incidence fiber and excludes a potential component inside the six-row Grassmannian.

These four normal image models represent fourteen source cells. Their lower image models are now normal as well, so all four have complete positive-geometry recursion.

## Completed normality target

The eight five-direction eight-dimensional image orbits are also now normal: the [eight-dimensional model theorem](rank-three-eight-image.md) supplies five adapted-basis positroid models and one residual complete-intersection linkage model; its [companion proof](five-direction-model.md) handles 19071 by geometric linkage and 23092 by a flag collapse. These eight orbits represent thirty source cells. Thus every image ambient of dimension at least eight in the U recursion is now normal.

The [weighted two-line theorem](rank-three-two-line.md) proves normality with rational singularities for seven of the nine seven-dimensional targets: 10806, 11373, 12515, 19065, 21012, 21026, and 23104. Their lower boundary models were already proved, so they are now full positive geometries. The theorem includes the corresponding weighted-matroid models independently of the marked cyclic representative.

The original 21 targets are retained here with their completed proof families:

| Dimension | Connected simple-core configuration | Orbits | Cells | Representative IDs |
| ---: | --- | ---: | ---: | --- |
| 7 | Five directions, two three-point lines; interval-incidence proof | 7 | 24 | 10806, 11373, 12515, 19065, 21012, 21026, 23104 |
| 7 | Five directions, two three-point lines; complete chart certificate | 2 | 8 | 19073, 23094 |
| 8 | Five directions, one three-point line | 8 | 30 | 11349, 18413, 18427, 18683, 19061, 19071, 21008, 23092 |
| 8 | Six directions, a three-point and a four-point line | 3 | 12 | 10780, 19055, 21018 |
| 8 | Six directions, three three-point lines | 1 | 2 | 21002 |
| Total | | 21 | 76 | |

The final seven-dimensional cases have two projective lines sharing a central direction P. Write the weighted parallel classes as \(p;(a,b)\mid(c,d)\), with lines PAB and PCD. Their patterns are \(2;(1,1)\mid(2,2)\) for 19073 and \(1;(1,2)\mid(2,2)\) for 23094. Their universal four-plane images have an additional concurrence condition beyond the interval-rank conditions used for the other seven models.

The [complete chart proof](rank-three-two-line-cm.md), [reproduction script](rank-three-two-line-cm.py), and [combined certificate](rank-three-two-line-cm.json) settle both cases. Each image is covered by all 35 standard charts of \(\operatorname{Gr}(3,7)\). There are 25 nonempty charts for 19073 and 32 for 23094. In every nonempty chart, exact elimination gives the prime image ideal in a polynomial ring of dimension twelve, and an exact free resolution has length five for the seven-dimensional quotient. Thus every chart is Cohen–Macaulay. Together with the established global \(R_1\), this proves normality. Rational singularities are not inferred for these last two models.

Neither last model has a contracting positroid source facet. The chart certificates supply \(S_2\) directly; absence of a contracted positive facet is not used as a substitute.

Induction on dimension now closes every catalog node. The starting lower models and all loop-source facets are established positive geometries. For each higher node, normality, the birational frontier theorem, unit residues on the dimension-preserving source facets, absence of additional poles, and uniqueness give its canonical form with precisely the required recursive boundary pairs. Consequently all six U regions and their actual image-boundary recursions are positive geometries.

This completes the finite U problem for every positive \(8\times7\) external matrix. The result is a completed local family in the broader tree-amplituhedron research problem, not a proof of the universal proposition. The entire new proof chain, including the exact computational certificates, remains subject to independent review.
