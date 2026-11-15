# Recursive boundary of the vertical height family

Research date: 2026-11-15. Status: **complete derivation of all five vertical H₁ boundary pairs and, with the established horizontal pairs, full H₁ positive geometry; independent review pending.** This note supplies the concrete inputs to the completed base-face induction in [fiber-one-gluing.md](fiber-one-gluing.md). Positivity of a union of three tiles alone is not used as a theorem.

## Three vertical types

The five vertical first boundaries of H₁ are the images over the cyclic base facets of \(\operatorname{Gr}_{\geq0}(2,5)\). Reflection exchanges 12 with 45 and 23 with 34, leaving 15 fixed. The three representatives are:

| Base condition | Source condition in \(\operatorname{Gr}(3,8)\) | Generic source/image dimension |
| --- | --- | --- |
| \(p_{12}=0\) | \(r(C_{678})\leq1,\ r(C_{12678})\leq2\) | 10 / 9 |
| \(p_{34}=0\) | \(r(C_{34})\leq1,\ r(C_{678})\leq1\) | 9 / 9 |
| \(p_{15}=0\) | \(r(C_{678})\leq1,\ r(C_{15678})\leq2\) | 10 / 9 |

Their ambient varieties are the normal flag Schubert varieties

\[
\{Y:\dim(Y\cap L_{12345})\geq2,\quad Y\cap L_K\ne0\},
\]

for K=345, 125, and 234, respectively. The closed positive pairs are the compact images of the displayed source positroid closures. The [height-closure note](rank-three-height-closure.md) identifies these actual regularized regions and their unit rational residues.

## Interior-repeat pair

The source \(r(C_{34})\leq1,r(C_{678})\leq1\) is representative 18409 of the balanced U closure catalog. Its five nonloop eight-dimensional children are 11349,18413,18427,19061,21008. Their image closures are normal by [rank-three-eight-image.md](rank-three-eight-image.md): they are flag Schubert or common-basis positroid varieties, or irreducible reduced Cartier sections of the nine-dimensional flag variety.

Its only previously unresolved seven-dimensional children are 11373,12515,19065,21012,21026. The two-line shadow argument in [rank-three-two-line.md](rank-three-two-line.md) proves their normality. Every lower noncollapsed descendant belongs to the already established block or disjoint-product families. Therefore every required image closure in this recursion is normal.

The [birational frontier and normality theorem](rank-three-u-closure.md#conditional-positive-geometry-theorem) now proves the **full positive geometry** of this closed nine-dimensional image, including all recursively regularized boundaries and unit residues. Reflection gives the same result over \(p_{23}=0\). This conclusion uses the entire descendant induction, not just normality of the top flag variety or the dense simplex fiber.

## Endpoint and cyclic source sections

Compress the exterior parallel triple to D. The marked six-label core is

\[
(1,2,3,4,5,D=678).
\]

The endpoint source has core equation \(\Delta_{126}=0\); the cyclic source has \(\Delta_{156}=0\). Their height fibers have six ordered rays, three internal and then the three exterior rows. Use the cyclic-polytope triangulation omitting positions 2,4,6. The two exterior omissions are source loops 6 and 8 and hence known positive geometries under invertible seven-row maps. The nonloop section adds \(\Delta_{234}=0\), giving the two birational nine-dimensional positroid sources

\[
\Pi_E:\quad r(C_{678})\leq1,\quad
r(C_{12678})\leq2,\quad\Delta_{234}=0,
\tag{1}
\]

\[
\Pi_C:\quad r(C_{678})\leq1,\quad
r(C_{15678})\leq2,\quad\Delta_{234}=0.
\tag{2}
\]

Their ambient images are the corresponding nine-dimensional flag Schubert varieties. On a dense base point, the five retained quotient rays are independent, so these source maps are birational. The same source equations remain valid for the cyclic bounded-slope chart; its middle gap is the minor \(\Delta_{234}\).

The finite union of these three **closed** image regions equals the corresponding closed parent region. Indeed the ordinary polytope triangulation covers the dense height family, every source region is compact, and the parent is its regular closure. This establishes coverage, but does not by itself assert strict positive-geometry gluing.

## Exact descendant catalog and normality

The new catalog is [height-boundary-catalog.json](rank-three/height-boundary-catalog.json), produced by [height-boundary-catalog.py](rank-three/height-boundary-catalog.py). It uses the established six-label positroid enumeration and exact rank-three fiber theorem; it does not sample external data or rerun the old balanced recursion.

The endpoint core basis mask is 1047543, and the cyclic mask is 1047039, in the marking above. Their noncollapsed loop-free recursions contain 93 and 96 cells respectively, with union 135. The source-dimension distributions are

\[
\begin{array}{c|rrrrr}
&5&6&7&8&9\\
E&25&37&23&7&1\\
C&25&38&24&8&1.
\end{array}
\]

The catalog also compares these sets with **all** loop-free birational positroid descendants of the two sources. The counts are again 93 and 96; no additional birational descendant lies behind a contracted-facet branch. This stronger coverage is needed when a height-family boundary is selected by its unique positive lift, instead of by an already chosen noncollapsed facet chain. Original-loop descendants are all known invertible images.

After the established low-direction and disconnected families and the two normal top flag varieties, there are thirty-one connected normality targets. The exact [height image-class computation](height-boundary-class.md) proves twenty-four multiplicity-free by Lam's class formula and Brion's theorem, including all thirteen eight-dimensional cases. It applies to every positive external matrix because all full-support kernels are related by diagonal source changes preserving positroid varieties.

The seven remaining masks

\[
447351,\ 523232,\ 840175,\ 840679,\ 850412,\ 967166,\ 1040876
\]

have the same unlabeled weighted matroid: two three-direction lines meet at a central singleton; the arm sizes are \((1,3)\mid(1,2)\). The position-independent shadow theorem in [rank-three-two-line.md](rank-three-two-line.md) proves normality for this entire weighted class. Its auxiliary coordinate order is used for complex normality only. Arbitrary label permutations and nonzero diagonal changes identify the fixed full-support kernel fibers; no claim that these permutations preserve the original positive region is needed.

Thus every birational descendant image needed from (1)–(2) is normal. The frontier and normality theorem proves that the two new section images, **and every one of their birational positroid descendant images**, are full positive geometries. Together with the loop sections this supplies all birational geometries used below.

## Height cone on every rank-two base cell

For a rank-two nonnegative plane T on five labels, define the pointed cone

\[
K(T)=\{b\in\mathbb R^5/T:
\det(T_i,T_j,T_k;b_i,b_j,b_k)\geq0
\text{ for all }i<j<k\}.
\tag{3}
\]

The determinant notation means the three-minor of the matrix obtained by adjoining b as a third row. There are ten linear inequalities in a three-dimensional quotient. The cone is pointed, because simultaneous vanishing of every three-minor means \(b\in T\).

**Finite symbolic theorem.** On every one of the 131 positroid cells of \(\operatorname{Gr}_{\geq0}(2,5)\), K(T) is a simplicial cone with dimension h and exactly h extreme rays. The distribution is

\[
\begin{array}{c|rrr}
h&1&2&3\\
\text{number of base cells}&16&50&65.
\end{array}
\tag{4}
\]

Moreover, after a suitable ordering of the height rays, their images together with \(Z_6,Z_7,Z_8\) give respectively a three-simplex, a four-simplex, or a strictly positive cyclic four-polytope \(C_{6,4}\), for every positive parent Z.

The proof is an exhaustive symbolic certificate in [rank-three-height-cone.py](rank-three-height-cone.py), with all cell data and rational ray formulas in [rank-three-height-cone.json](rank-three-height-cone.json). Run it with `uv run --with sympy==1.14.0 work/rank-three-height-cone.py` from the research unit. The successful certificate treats the entire continuous positive cell, as follows.

1. A rank-two positroid cell is specified by its loops and cyclic parallel classes. Representatives use positive column weights, strictly positive gaps between the distinct slopes, and the usual negative terminal columns when the first class wraps. These parameters cover the cell. Column weights factor positively from the determinant inequalities and from the later coefficient minors, so the calculation retains symbolic positive gaps and suppresses the weights.
2. A nonzero two-minor fixes a quotient chart by setting two entries of b to zero. The ten determinant inequalities become three-dimensional normal vectors. Every candidate extreme ray is a cross product of two active independent normals. The code certifies the sign of every scalar product with every inequality as a polynomial, or a product of constant-sign polynomials, in the positive gaps. All signs are therefore fixed throughout the cell. Active-set signatures remove duplicate rays without a numerical genericity assumption.
3. Every nonzero candidate remains nonzero, and one maximal minor of the retained ray matrix has a strict constant sign. Thus the retained rays are independent, their number equals h, and no exceptional positive gap value changes the classification. Since the cone is pointed in three dimensions, the cross-product enumeration exhausts its extreme rays, including lower-dimensional cones.
4. Prepend the two T rows to selected height rays and exterior coordinate rows. For h=3 the script checks all ordered seven-minors for every five-ray selection; for h=2 it checks the unique five-ray selection. All nonzero coefficients have one common sign, and at least one is nonzero in every selection. Cauchy–Binet gives strict quotient five-minors for h=3, and independence for h=2. For h=1 the corresponding six-row coefficient matrix is totally nonnegative up to orientation. Its row space has variation at most five and cannot contain the alternating kernel of the positive \(8\times7\) map, so the four quotient rays are independent. This proves the three stated fiber geometries.

Each of the two closed base facets \(p_{12}=0\) and \(p_{15}=0\) contains 85 cells: 49 with h=3, 29 with h=2, and seven with h=1. The h=3 cells occur in base dimensions 0 through 5 with counts \(9,13,13,9,4,1\). In particular, their zero-dimensional h=3 fibers are ordinary cyclic four-polytopes, and the root base has four h=3 and two h=2 first base faces.

## Full closed fiber for an h=3 base family

Let B be any positroid base closure contained in \(p_{12}=0\) or \(p_{15}=0\), and suppose its open cell has h=3. Let \(\Pi_B\) be the positroid closure obtained from a generic T in that cell, a height in the interior of K(T), and three positive exterior coefficients.

The exact nonbasis conditions of \(\Pi_B\) are the exterior rank-one conditions, the two-internal/one-exterior minors forced by nonbases of B, and internal triples whose three T-columns have rank at most one. There is **no additional height restriction** in the last case: because K(T) spans the entire quotient \(\mathbb R^5/T\), an internal triple minor that vanishes on its interior must vanish as a linear functional on that entire quotient. This happens precisely when all three relevant base two-minors vanish. Those base nonbases persist on the whole closure of B.

Consequently, over every \(T_0\in B_{\geq0}\) with a nonzero exterior coefficient, the full positive source fiber of \(\Pi_B\) is exactly

\[
\mathbb P\bigl(K(T_0)\times\mathbb R_{\geq0}^3\bigr).
\tag{5}
\]

Every point of (5) satisfies the source nonbasis equations and is nonnegative, hence belongs to \((\Pi_B)_{\geq0}\). Conversely, the exterior rank-one condition recovers T and the base nonbasis equations; the remaining inequalities are exactly (3). The positroid closure theorem gives the required approximation by the open cell. When all exterior coefficients vanish, first add an arbitrarily small exterior row in the height direction; the same inequalities are preserved. This identifies the closure in the incidence model as well.

The qualification about forced internal zeros is necessary. For instance, a base parallel triple may make an internal source triple vanish identically even though h=3. The incorrect stronger phrase “h=3 means no internal triple vanishes” is not used.

These h=3 complex image ambients are normal without a new normality theorem. Set one exterior coefficient to zero, for example source column 8. The five remaining quotient rays are independent on the open base, so this loop section maps birationally onto the same complex image. Since the seven surviving external rows give an ambient isomorphism, that image is an isomorphic positroid variety. This supplies normality and top-form uniqueness for every h=3 parent in the base-face induction.

## Which first faces require a birational theorem

Let d be the dimension of B. The h=3 image family has dimension \(d+4\). Away from \(Y\subset L_{12345}\), T is recovered uniquely. Its first boundaries are:

* vertical families over base positroid facets \(B'\) of dimension \(d-1\) with h=3 or h=2;
* the nine tetrahedral facets of the cyclic four-polytope over the open base.

An h=1 base facet has fiber dimension three, so its total dimension is at most \(d+2\), not a first boundary. The same bound holds over base codimension at least two. When \(Y\subset L_{12345}\), all exterior coefficients vanish and the projectivized height cone has dimension at most two; this positive locus likewise has dimension at most \(d+2\). Thus it cannot supply a missing first boundary.

An h=3 vertical child is another, lower-dimensional-base family of the same kind, with full closed fiber (5). An h=2 child is a birational positroid image: its five coefficient rays are independent, and its source and image dimensions are both \(d+3\). A horizontal first face is also a birational positroid image, since its four tetrahedron rays are independent and its source has dimension \(d+3\). The correct closed pair in each case is the compact image of that source positroid closure; no raw incidence appendage is added.

All these birational cases are covered by the section normality theorem above. To see this carefully, their generic positive point has a **singleton fiber in the entire closed endpoint or cyclic parent**, not merely within its own cell. At h=2 the five-ray map is injective. On a cyclic-polytope facet the two omitted coefficient positions have opposite signs in the unique circuit, so any shift of a positive coefficient representative along the circuit is forced to be zero. T is already uniquely recovered outside \(L_{12345}\), so there is no other positive parent lift.

The closed three-section cover therefore places this unique lift in one of the three source sections. A finite union of their algebraic closed sets covers the open positive cell of the boundary source. Its irreducible closure must consequently lie in one section. If that section has a source loop, the image is an established invertible positroid geometry. Otherwise it is a birational descendant of (1) or (2), and the exact all-descendant catalog, not just a selected facet chain, supplies its normality and full positive geometry.

This proves that no unclassified birational first-boundary pair is required in the h=3 base induction. The recursive step is only the same h=3 construction over a strictly smaller base positroid cell. The completed companion gluing proof uses this finite descent and the unit fiber limits to conclude the endpoint and cyclic parent theorems, rather than invoking an unrestricted union-of-positive-geometries rule.

## Full H₁ consequence

All hypotheses of [the fiber-one gluing proof](fiber-one-gluing.md) have now been established in the durable records above. That argument proves the endpoint and cyclic parents by induction on the base dimension. It uses the full closed fiber (5), the classified first boundaries, and the unit source factorization inherited along h=3 base facets. A uniform adjugate valuation argument makes every simplex fiber form regular along a base divisor; surviving simplices give the canonical limiting polytope with coefficient one. At an h=2 vertical face, the positive parent fiber is a singleton, and its generic point belongs only to the middle section, so the residue has weight one. This addresses the strict-gluing issue explicitly.

The endpoint and cyclic nine-dimensional vertical pairs are therefore positive geometries. Reflection gives the other endpoint pair; the two interior-repeat pairs were proved above. The two nonloop horizontal regions \(R_1,R_5\), including every needed shared-endpoint recursive image, are proved in [shared-endpoint-product.md](shared-endpoint-product.md). The other seven horizontal pairs are invertible loop images.

Consequently, for every positive \(8\times7\) matrix Z,

\[
\left(B_{L_{12345}},\,
\mathcal A_{8,3,4}(Z)\cap B_{L_{12345}}(\mathbb R)\right),
\qquad B_{L_{12345}}=\{Y:\dim(Y\cap L_{12345})\geq2\},
\]

is a positive geometry. Its canonical form on the dense incidence chart is

\[
\Omega_{\operatorname{Gr}_{\geq0}(2,5)}(T)
\wedge\Omega_{C_{6,4}(Q(T))}.
\]

The [height-closure note](rank-three-height-closure.md) already identifies exactly fourteen simple first-boundary poles and their unit generic residues. The theorems just assembled now identify those residues with the canonical forms of the **full closed** boundary pairs. Their recursion ends at oriented residues \(\pm1\). Normality and absence of regular top forms on the Schubert ambient give uniqueness, and the nonzero boundary residues give nonvanishing. Compactness, regular closure, and the actual smooth oriented interior were established in the same closure note.

This proves H₁, not the complete consecutive facet or the full \((3,8)\) amplituhedron. The next unresolved families are H₂, H₃, H₄ with supported two-plane bases on six, seven, and eight labels, and the mixed or wrapping shorter-interval boundary families generated by their closures. Their dense height cones and positive quotient rays are known, but the five-label 131-cell argument is not automatically a certificate for those larger bases.
