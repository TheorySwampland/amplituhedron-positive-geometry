# Generic normality classification of the middle tile

Date: 2026-11-15. Status: complete exact classification against the stated sufficient classes and the additional incidence models below; independent review pending. The new shadow matches apply on one common nonempty real Zariski-open external-data set. They are not promoted to all-positive statements. The retained all-positive models are recorded separately.

## Result

The [middle-tile recursion](nine-mixed-middle-recursion.md) has 166 loop-free birational source cells in 90 reflection orbits. The classification proves normality and absence of regular reflexive top forms for **all 166 image closures**, using generic shadow theorems, coloop reduction, and retained or intrinsic incidence models. There are **no unmatched cases**. Together with uniform positive-interior admissibility and the retained facet graph, this proves full positive geometry of all 166 pairs and of the middle tile, for generic positive external data.

The code reads retained basis data only. It neither re-enumerates positroids nor reruns an old normality certificate. The exact source and dual basis masks, rank presentations, reconstruction checks, Dynkin certificates and negative circuit witnesses are in [nine-middle-generic-normality.json](nine-middle-generic-normality.json), reproduced by

~~~sh
uv run python research/tree-amplituhedron-positive-geometry/work/nine-middle-generic-normality.py
~~~

## Exact presentation certificate

For a rank-r matroid on nine labels, the script derives the rank of every subset from its bases, enumerates every circuit, and computes each circuit closure. Loops are removed from the positive-rank closures and retained separately as one rank-zero block. Every rank cap equal to r is discarded because it is automatic on $\operatorname{Gr}(r,9)$.

For a loopless laminar matroid, the distinct circuit closures with their ranks form the unique canonical laminar presentation. Intrinsic failure is certified by two **intersecting circuits** whose closures are incomparable. These are the criteria of [Fife–Oxley, Theorems 1.1 and 2.7](https://www.math.lsu.edu/~oxley/LaminarMatroids_revised.pdf). Merely displaying two crossing constraints would not rule out another presentation.

Every retained family, including a nonlaminar one, is checked by reconstructing the allowed bases from its rank caps. The result agrees with every one of the 84 possible rank-three subsets. The same computation is performed for the rank-six dual matroid, whose bases are the complements of the original bases, again checking all 84 possibilities. For a positroid source, equality of these basis sets makes the rank-cap locus exactly the original reduced source variety: both impose the same nonbasis Plücker vanishing conditions.

For a direct laminar presentation, the quiver has one vertex per retained rank cap and a central vertex. A set points to its minimal containing set, or to the center if maximal. Here the original central dimensions are $(\alpha_0,\beta_0)=(5,2)$, since the source rank is three and external corank is two; a set A has dimensions $(|A|,|A|-r_A)$. The script stores this entire graph and checks positive definiteness of $2I-\operatorname{Adj}$ by exact rational LDL pivots. It also records the A, D or E label and branch-arm lengths.

The canonical rank tree is already defect-normalized. Removing a redundant laminar vertex contracts its parent edge, and dropping the implicit full-rank cap contracts its central edge. Finite ADE trees remain ADE under edge contraction. Consequently a non-Dynkin canonical augmented tree cannot be repaired by inserting redundant laminar constraints.

For a dual-laminar match, the recorded dual cap $r_A^*$ is equivalently the source supported-intersection condition

$$
\dim(V\cap E_A)\geq |A|-r_A^*.
$$

Both forms of the certificate are retained. Dual loops, corresponding to original coloops, are handled before laminar testing.

## Raw shadow match

The sufficient normality inputs are the direct Dynkin-shadow and unrestricted dual-laminar theorems in [generic-shadow-normality.md](generic-shadow-normality.md). The additional direct total-defect bound $\sum_{A\text{ maximal}}(|A|-r_A)\leq c+1=3$ was checked as well; it contributes no match in this list.

| Test | All 187 loop-free source cells | The 166 birational recursion cells |
| --- | ---: | ---: |
| Direct laminar | 158 | 137 |
| Direct Dynkin | 151 | 130 |
| Dual laminar | 64 | 53 |
| Union of the raw sufficient classes | 151 | 130 |

Every dual-laminar match here is already a direct Dynkin match. This is an exact feature of this finite family, not a general relationship between the two classes. Among the 130 direct Dynkin recursion cells, the types are $A_3:27$, $A_4:35$, $A_5:1$, $D_4:41$, and $D_5:26$.

Each generic normality theorem supplies rational singularities as well. Its open kernel condition pulls back to a nonempty open condition on full-rank external matrices. The finite intersection over the matched list is still a nonempty real Zariski-open set; it meets the Euclidean-open locus of positive external data. Thus all these matches hold simultaneously for generic positive Z.

## Coloop reduction

Six further recursion cells become direct Dynkin sources after a fixed coloop is removed. This is an actual image reduction, rather than an alternative rank presentation of the original rank-three matroid.

If a fixed coordinate q-plane is contained in every source V, quotient the source by it and the target by its injective external image. The quotient-image variety is unchanged up to this Grassmannian identification. The source rank becomes $3-q$, the number of labels becomes $9-q$, and the kernel dimension remains two. Projection of a generic kernel to the remaining coordinates is dominant onto the corresponding kernel Grassmannian, so a generic normality theorem for the reduced source applies on a nonempty open set for the original data.

The formerly degree-four vertex was a full rank-two block complementary to a coloop. After quotienting that coloop, this block becomes the implicit full-ground rank bound and disappears. Its three nontrivial parallel-class children then give a $D_4$ shadow. The JSON preserves the original source and dual masks, the exact remaining labels, the reduced basis set, and its new Dynkin certificate.

This raises the generic-shadow coverage from 130 to 136 of the 166 recursion cells. Separately, every eight-dimensional cell with one coloop has image equal to the whole $\operatorname{Gr}(2,6)$ after that quotient, by its already established image dimension. These eight cells therefore have smooth image closures for **all** positive data, independently of the generic theorem. Two of them were outside the raw Dynkin list.

## Seven remaining nine-dimensional images

All seven nine-dimensional cells outside the raw shadow classes have intrinsic all-positive normal models. The source-mask checks in the script verify each asserted supported-line or physical-divisor inclusion. Source image dimension nine is inherited from [the exact image classification](nine-middle-image-class.json).

| Core basis mask | Image closure | Normality proof |
| ---: | --- | --- |
| 1047020 | $D_{1256}\cap D_{2345}\cap D_{6789}$ | Irreducible triple complete intersection |
| 523244 | $D_{1234}\cap D_{1256}\cap D_{6789}$ | Irreducible triple complete intersection |
| 971767 | $D_{1256}\cap D_{1789}\cap D_{3456}$ | Irreducible triple complete intersection |
| 971263 | $D_{1256}\cap D_{1789}\cap D_{2345}$ | Irreducible triple complete intersection |
| 1014259 | $\{Y:Y\cap L_{345}\ne0\}\cap D_{1256}$ | Two-subspace incidence positroid |
| 522367 | $\{Y:Y\cap L_{234}\ne0\}\cap D_{1256}$ | Two-subspace incidence positroid |
| 523255 | Residual component of $D_{1234}\cap D_{1256}\cap D_{3456}$ other than $\operatorname{Gr}(3,L_{123456})$ | Known normal residual component |

For each of the first four rows, every pair of four-spaces meets in dimension at most two, the common intersection is zero, and the total span is seven-dimensional. These facts follow from independence of every seven external rows. The [intrinsic three-divisor theorem](three-divisor-irreducibility.md) therefore proves that the entire triple intersection is reduced, irreducible, normal and Cohen–Macaulay of dimension nine. The source image equals it. Rational singularities are not inferred from that theorem, but adjunction gives its negative canonical line bundle and hence top-form vanishing.

For mask 1014259, the source has $r(C_{126789})\leq2$, which supplies the line in $L_{345}$. For mask 522367 it has $r(C_{156789})\leq2$, supplying the line in $L_{234}$. In either case the fixed three-plane and $L_{1256}$ meet in one line. Choosing two distinct intersection lines gives an irreducible nine-dimensional incidence variety; a common basis makes the two supports cyclic intervals. It is therefore a normal positroid variety with rational singularities. This identifies the appropriate component without confusing it with a larger component of a triple intersection whose supports overlap in three labels.

For mask 523255, all three four-spaces lie in $L_{123456}$. Their reduced intersection has the Grassmannian component and the residual component identified in [the nine-dimensional residual proof](rank-three-u-closure.md#residual-component-linked-to-a-grassmannian). The positive source has a nonzero parallel H789 block. A covector annihilating $L_{123456}$ has one common strict sign on $Z_7,Z_8,Z_9$, so this block prevents its target from lying in that six-space. Its image is consequently the residual component, which is normal and Cohen–Macaulay. Top-form vanishing follows from [component-dualizing-vanishing.md](component-dualizing-vanishing.md), or its retained corank-one model. Again no rational-singularity claim is added.

Together with the root and first-facet normality from the preceding batch, these additions give 145 matched normal recursion images. The all-positive scope of these intrinsic models remains separate from the generic scope of the shadow matches.

## Center weight three

The twenty eight-dimensional two-line cells outside the raw shadow classes have the following exact weights. A notation $c;(a,b)\mid(d,e)$ gives the size c of the common parallel class and the sizes of the two remaining classes on each rank-two flat.

| Center and arm weights | Representative core masks | Reflection orbits |
| --- | --- | ---: |
| $3;(1,1)\mid(1,3)$ | 64487, 64492 | 2 |
| $2;(1,2)\mid(1,3)$ | 446591, 522348 | 2 |
| $1;(1,2)\mid(1,4)$ | 227455, 227827 | 2 |
| $1;(2,2)\mid(1,3)$ | 447351 | 1 |
| $1;(1,3)\mid(1,3)$ | 517100, 840175, 850412 | 3 |

The center-three cases have a direct all-positive normality proof. Let A and B be the two disjoint arm-union supports, complementary to the two rank-two flats. The source contains a line supported on A and a line supported on B. Their cardinalities sum to six. Therefore their external spans are disjoint and their sum has dimension six for every positive Z. The image is contained in

$$
X_{A,B}=\{Y\in\operatorname{Gr}(3,7):Y\cap L_A\ne0,\ Y\cap L_B\ne0\}.
$$

Choosing the two independent lines and then the extension to Y gives an irreducible incidence variety of dimension

$$
(|A|-1)+(|B|-1)+4=8.
$$

Since the source image also has dimension eight, it equals $X_{A,B}$. A common coordinate basis makes the disjoint subspaces cyclic intervals, so this is a normal positroid variety with rational singularities. For representative 64487 the supports are $A=12,B=3456$; for 64492 they are $A=12,B=6789$. Reflection gives the other two cells.

This proves four additional all-positive normality cases and raises the total matched recursion images to 149. The exact center and arm supports, not just their numerical sizes, are retained in every JSON record of the two-line type.

## Center weight two

The four center-two cells, represented by core masks 446591 and 522348, are settled in [nine-middle-center-two.md](nine-middle-center-two.md). Their image is

$$
\{Y:Y\cap A\ne0,\ Y\cap B\ne0,\ Y\cap C\ne0\},
$$

where $A\oplus B=\mathbb C^7$, $\dim A=3$, $\dim B=\dim C=4$, and $\dim(A\cap C)=\dim(B\cap C)=1$. For the representatives, A is $L_{234}$, B is respectively $L_{1789}$ or $L_{6789}$, and C is $L_{1256}$. The intrinsic theorem proves that this is an irreducible normal Cohen–Macaulay eightfold for every such configuration. A separate dualizing Koszul calculation on the Schubert variety $\{Y:Y\cap A\ne0\}$ proves top-form vanishing. No rational-singularity conclusion for the final eightfold is used.

## Center weight one with a four-label arm

Core masks 227455 and 227827, and their reflections, have weights $1;(1,2)\mid(1,4)$. Their four-label parallel class gives a supported source two-plane on its five-label complement E. The complementary three-label arm union A gives a supported source line. The resulting target is contained in

$$
\{Y:\dim(Y\cap E)\geq2,\ Y\cap A\ne0\}\cap D_C,
\qquad C=L_{1256}.
$$

For the two representatives, $E=L_{12345}$ and A is respectively $L_{234}$ or $L_{345}$. Thus $A\subset E$, $\dim A=3$, $\dim E=5$, $\dim(E\cap C)=3$, and $\dim(A\cap C)=1$. A common basis gives the coordinate intervals $A=123$, $E=12345$, $C=3456$.

The first two conditions define the nine-dimensional flag Schubert variety of index $(3,5,7)$. The divisor $D_C$ is nonzero on it: choose a two-plane P in E meeting A but disjoint from $E\cap C$, and extend P by a vector outside the six-space $E+C$. The resulting Y avoids C. Its Cartier cut is consequently pure of dimension eight, and all its components are positroid varieties in this common interval basis. The eight-dimensional source image is one such component. This proves normality with rational singularities and top-form vanishing for all four cells, for every positive external matrix.

## The seven-dimensional product section

The direct-laminar source with core mask 447296 has constraints $r_{12},r_{34},r_{56},r_{789}\leq1$ and $r_{123456}\leq2$. Its canonical augmented tree has a degree-four vertex; exact Cartan pivots include $-1/6$, and its total root defect is six. Its dual circuits $1234$ and $1256$ have incomparable closures, so the raw shadow criteria do not settle it.

Nevertheless [nine-middle-product-section.md](nine-middle-product-section.md) proves its image normal and Cohen–Macaulay for generic positive external data. Let $A=L_{123456}$, $B=L_{789}$, and let W be the known normal residual ninefold of $D_{1234}\cap D_{1256}\cap D_{3456}$ other than $\operatorname{Gr}(3,A)$. The desired image is the proper intersection $W\cap\{Y:Y\cap B\ne0\}$. A generic-incidence dimension argument proves irreducibility, proper Cohen–Macaulay intersection gives depth, and generic transversality gives $R_1$.

The full three-divisor cut on the ten-dimensional Schubert variety $\{Y:Y\cap B\ne0\}$ has exactly this seven-dimensional component and the seven-dimensional Schubert component inside A. The dualizing Koszul complex and component duality give top-form vanishing without a rational-singularity assertion. Its three proper loop-free facets have block sizes $(4,2,3)$ and Dynkin $D_4$ models; all remaining children have loops. Thus this entire closed seven-dimensional pair is also a positive geometry on a common generic positive external set.

## Final center-one model

The final eight cells have the following four reflection representatives. A listed parallel block has rank at most one; each listed flat has rank at most two. Together these conditions reconstruct the representative's exact rank-three bases. Every row has orbit size two.

| Dimension | Core mask | Parallel block | Rank-two flat |
| ---: | ---: | --- | --- |
| 8 | 447351 | $34,56,789$ | $23456,12789$ |
| 8 | 517100 | $234,789$ | $12345,56789$ |
| 8 | 840175 | $345,789$ | $23456,16789$ |
| 8 | 850412 | $345,789$ | $12345,16789$ |

Every representative is intrinsically nonlaminar, and so is its dual. For example, core mask 447351 has intersecting circuits $235$ and $127$ with incomparable closures $23456$ and $12789$. Its dual has intersecting circuits $1234$ and $1256$, with those same incomparable closures. Thus relabeling or choosing another laminar presentation cannot remove the obstruction. The exact source mask is `0x7e1f803f7381fbff0f`, and its dual mask is `0xf0ffdf81cefc01f87e000`; every other representative has the same level of retained evidence in the JSON.

These failures concern only the laminar sufficient classes. All four rows are settled by intrinsic image geometry:

* Core 447351 and its reflection have weights $1;(2,2)\mid(1,3)$. The [center-one theorem](nine-middle-center-one.md) identifies the image as a general Cartier section of the normal nine-dimensional six-span main component. It proves normality, Cohen–Macaulayness and $H^i(\mathcal O)=0$ for every $i>0$, hence top-form vanishing. Its scope is generic positive external data; no rational-singularity claim is needed.
* Cores 517100, 840175, 850412 and their reflections have weights $1;(1,3)\mid(1,3)$. The [two-triple theorem](nine-middle-two-triples.md) identifies each image as a three-plane/four-plane/four-plane incidence eightfold. It proves normality, rationality and top-form vanishing whenever all seven-row minors of Z are nonzero, in particular for every positive Z. Rational singularities are supplied separately by the generic five-shadow positroid argument, and are recorded only in that generic scope.

The classification script matches the exact center and arm supports and keeps the original and dual masks unchanged. The nonlaminar witnesses remain useful method obstructions even though the image normality problems are solved.

## Recursive consequence and scope

The [parallel-block fiber admissibility theorem](nine-middle-fiber-admissibility.md) applies to every birational descendant here because all retain the consecutive rank-one block 789, whose size is corank plus one. Once its image is normal, its actual positive interior is smooth and orientable. The generic shadow matches have rational singularities and hence no regular top forms; the additional complete-intersection components have the separate vanishing stated above.

The retained noncollapsed facet graph therefore closes **all 166 loop-free positive geometries for generic positive data**: 31 six-dimensional sources, 58 seven-dimensional sources, 47 eight-dimensional sources, 22 nine-dimensional sources, seven ten-dimensional sources, and the eleven-dimensional middle root. This follows by finite upward induction after seeding the 10,271 established loop-containing branches. Thus all 10,437 birational descendants are complete. The full statement and its unit residue induction appear in [the middle-tile theorem](nine-mixed-middle-recursion.md#complete-generic-middle-tile-theorem).

The finite-intersection generic statement is the common scope. No generic match is upgraded to every positive external matrix, and no normal ambient is marked a complete positive geometry before its required children are complete. All derivations remain pending independent review. The full mixed-phase strict gluing theorem is not a consequence of this classification alone.
