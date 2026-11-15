# Gluing the five-label height family

Status: complete derivation using the finite height-cone and birational-descendant inputs stated below, 2026-11-15; independent review pending. The argument proves the endpoint-repeat and cyclic-repeat vertical pairs and, together with the other established first boundaries, the full H1 positive geometry. It does not use a general assertion that a union of positive geometries is a positive geometry.

## Setting and finite input

Let $Z\in\mathbb R^{8\times7}$ have positive ordered seven-minors, and put $L=\operatorname{span}(Z_1,\ldots,Z_5)$. For a nonnegative rank-two plane $T\subset\mathbb R^5$, define its height cone

$$
K(T)=\{b\in\mathbb R^5/\operatorname{rowspan}(T):
\Delta_{ijk}([T;b])\geq0\text{ for }1\leq i<j<k\leq5\}.
\tag{1}
$$

The three exterior coefficients $b_6,b_7,b_8$ are independently nonnegative. A lift to the rank-three source has its first two rows equal to T on the first five labels and zero on the last three, and its third row equal to $(b,b_6,b_7,b_8)$. The exterior block has rank one when at least one exterior coefficient is nonzero.

The proof uses the following finite inputs, established together in [rank-three-height-boundary.md](rank-three-height-boundary.md).

* The exact [height-cone certificate](rank-three-height-cone.json), produced by [rank-three-height-cone.py](rank-three-height-cone.py), treats every one of the 131 rank-two positroid cells on five labels. The cone (1) is simplicial and pointed, with dimension $h=3,2,$ or $1$. The counts are respectively 65, 50, and 16. Its height rays, followed by the three exterior rays, project to a strictly positive $C_{6,4}$ configuration when $h=3$, a nondegenerate four-simplex when $h=2$, and a nondegenerate three-simplex when $h=1$. The coefficient signs are certified symbolically throughout each positive base cell.
* The generic relative-interior lifts over each base cell form one positroid cell. If $h=3$, the height cone is full dimensional in $\mathbb R^5/T$. Consequently an internal three-minor vanishes identically on these lifts only when its three T-columns have rank at most one. Such equations, the base-pair equations, and exterior parallelism persist under taking the base closure and impose no further height equation. Thus over a point of the closed base with nonzero exterior block, the closed parent source has exactly the full height cone (1).
* For the endpoint base $B_E=\{p_{12}=0\}\subset\operatorname{Gr}(2,5)$ and the cyclic base $B_C=\{p_{15}=0\}$, the selected three source sections are the middle-height section and the two loop sections $C_6=0,C_8=0$. The middle sections have core nonbases $126,234$ and $156,234$, respectively, on core labels $(1,2,3,4,5,D=678)$. The [height-boundary catalog](rank-three/height-boundary-catalog.json) contains **all** their nonloop birational positroid descendants: 93 and 96, with union 135. The facet-reachable lists equal these full lists; there is no omitted birational descendant behind a contracted facet.
* Every image in that birational-descendant list is normal. Twenty-four of its thirty-one connected normality targets are handled by the [height class calculation](height-boundary-class.md), and the seven remaining weighted two-line models by [rank-three-two-line.md](rank-three-two-line.md). The other source models have the previously established block or direct-sum image normality. Loop images use an invertible seven-row external map. Therefore the source-to-image induction gives full positive geometry for every birational descendant needed below.

The second bullet is stronger than a count of cone dimensions. It excludes adding arbitrary height points to a smaller closed source when its generic height cone has dimension less than three. Such lower-height strata will be handled by their actual positroid closures, not by a raw incidence intersection.

## Full-height base family

Let $B\subset\operatorname{Gr}(2,5)$ be a positroid base of dimension r whose positive cell has $h=3$. Let $\Sigma_B\subset\operatorname{Gr}(3,8)$ be the positroid closure of the generic lifts in (1), with all three exterior coefficients positive. Its dimension is $r+5$. Let $P_B$ be its closed positive image and $X_B$ its complex image closure.

On the locus $Y\not\subset L$, the supported two-plane is recovered uniquely as

$$
TZ=Y\cap L.
$$

There the image is a four-dimensional cyclic-polytope family over $B_{>0}$. It has dimension $r+4$ and a smooth oriented interior. More precisely, the full-positive-cell image is exactly the interior by the [corank-one interior theorem](twist-fiber-rigidity.md). The strictly positive six coefficients fill exactly the interior of the fiber polytope. Compactness and regular closure follow from the closed positroid source.

The ambient $X_B$ is normal with rational singularities for a particularly simple reason. Set $C_8=0$. The resulting source positroid facet has dimension $r+4$ and is mapped isomorphically through the seven independent rows $Z_1,\ldots,Z_7$. Over a generic T, its three height directions and the two exterior directions $Z_6,Z_7$ span the five-dimensional quotient by TZ. Thus its complex image already equals $X_B$. Hence $X_B$ is linearly isomorphic to a positroid variety. This argument concerns the complex variety; the loop section's positive simplex is only one part of the parent cyclic polytope.

The incidence model

$$
E_B=\{(T,Y):T\in B,\ TZ\subset Y\}\longrightarrow X_B
\tag{2}
$$

is a $\mathbb P^4$-bundle over B and is birational. Its only possible exceptional locus lies over $Y\subset L$. In $E_B$ that locus is a $\mathbb P^2$-bundle over B and has codimension two. Thus (2) is small: every prime divisor and divisorial pole on the normal target is visible on $E_B$.

This dimension bound also holds for the positive closure, without choosing an arbitrary supported T at a singular image point. Take the closure of the actual positive lift in (2). Its part over $Y\subset L$ is contained in the same $\mathbb P^2$-bundle, of dimension at most $r+2$. It cannot supply a first boundary of the $(r+4)$-dimensional parent. Base strata of codimension at least two likewise have image dimension at most $r+2$, because the incidence fiber has dimension at most four.

## A vertical regularity lemma

Consider a family of projective four-simplices with rationally varying vertex matrix A over the fraction field of a discrete valuation ring. Rescale each column separately so that all entries are integral and every column has nonzero reduction. Write

$$
s=\operatorname{val}(\det A),\qquad
b_i=\min_j\operatorname{val}((\operatorname{adj}A)_{ij}).
$$

At the generic point of the fiber projective space, its simplex form has valuation

$$
4s-\sum_i b_i\geq0.
\tag{3}
$$

Indeed, its numerator is $(\det A)^4$ and its five denominator factors are the row forms of $\operatorname{adj}A$ evaluated on the fiber coordinate. The inequality follows from $\det(\operatorname{adj}A)=(\det A)^4$: factoring the row valuations out of that determinant gives $4s\geq\sum b_i$.

If the reduced vertex matrix is degenerate, the inequality is strict. Otherwise equality would make the matrix obtained by dividing row i of $\operatorname{adj}A$ by a uniformizer to power $b_i$ invertible modulo the maximal ideal. The identity $(\operatorname{adj}A)A=(\det A)I$ would then make the minimum valuation in column i of A equal to $s-b_i$. Our normalization makes each such valuation zero, so $b_i=s$ for all five rows. Equality would give $4s=5s$, hence $s=0$, contradicting degeneration.

Consequently a simplex form has no vertical pole; a simplex with a degenerate nonzero vertex limit contributes zero. This conclusion holds over a complex base prime divisor and does not need positivity.

For a positive polytope family, apply the lemma to a fixed triangulation. If the limiting polytope remains four dimensional, the surviving nondegenerate simplices triangulate it with their inherited orientations. Their interiors cannot overlap, since an interior overlap would persist for small positive parameter. Compactness gives coverage. Hence the limiting sum is the canonical form of the limiting polytope with coefficient one. If the limiting polytope has dimension at most three, every summand vanishes to positive order.

In the present height family, at a generic base boundary point, the rescaled ray limits generate the entire closed height cone. To see the needed compactness explicitly, these limiting rays lie in the pointed cone $K(T_0)$. A linear functional strictly positive on that cone normalizes them in one affine section and bounds all positive coefficients. Every closed-source height point is approached from the dense parent source, so it lies in the cone of the limiting rays. Conversely every ray limit lies in $K(T_0)$ by the closed inequalities. Thus no extra full-dimensional limiting fiber is missing.

## Candidate and first boundary

Choose the source-compatible orientation and define on the dense incidence chart

$$
\eta_B=\Omega_{B_{\geq0}}(T)\wedge
\Omega_{C_{6,4}(Q(T))}.
\tag{4}
$$

This is a rational top form on $E_B$ and hence on $X_B$. Changing a rational frame of the quotient bundle only adds base differentials to the fiber expression; those disappear after wedging the full base form. A triangulation of $C_{6,4}$ into three four-simplices therefore defines (4) globally as a rational form.

Its horizontal poles over the base function field are exactly the nine tetrahedral fiber facets; spurious triangulation poles cancel as a rational identity. The lemma (3) excludes every nonboundary vertical pole. At a base positroid facet $B'$, the generic height dimension determines the behavior:

* If $h(B')=3$, the six-ray limit remains $C_{6,4}$ and the vertical residue is $\eta_{B'}$.
* If $h(B')=2$, the fiber limit is the canonical four-simplex form. The vertical residue is nonzero.
* If $h(B')=1$, the fiber limit has dimension three, so the vanishing in (3) cancels the simple pole of the base form. There is no vertical pole.

These are also exactly the first positive boundary possibilities. A vertical region over a base facet has dimension $r-1+(h+2)$, with the four-dimensional cap when $h=3$. It has dimension $r+3$ precisely for $h=3$ or $h=2$. All smaller-base strata and the exceptional locus have dimension at most $r+2$ by (2). Over $B_{>0}$, the actual boundary is the ordinary convex-polytope boundary. Thus no first divisor has been omitted.

Different horizontal components remain different on a generic fiber. A horizontal component dominates B, whereas a vertical component dominates a proper base facet. Different vertical components have different recovered base varieties. There is therefore no identification of two first-boundary components that would itself double a residue.

## Unit source factor and its inheritance

For the endpoint and cyclic starting bases, the source form is

$$
\Omega_{\Sigma_B}
=\Omega_{B_{\geq0}}\wedge\Omega_{\Delta^5},
\tag{5}
$$

in the six height/exterior coefficient coordinates, with coefficient one. This follows from the exact core Jacobian in [rank-three-height-form.md](rank-three-height-form.md), followed by the endpoint or bounded-slope cyclic limit in [rank-three-height-closure.md](rank-three-height-closure.md).

The same factorization is inherited whenever $B'$ is a base facet with $h(B')=3$. The source $\Sigma_{B'}$ then has codimension one in $\Sigma_B$ and is its unique full-dimensional positive source over that base facet. The limiting six source rays remain an independent simplex configuration after rescaling. Taking the source positroid residue in (5) gives exactly $\Omega_{B'}\wedge\Omega_{\Delta^5}$. Positive rescalings depend only on the base and do not affect this wedge. This proves (5) inductively for every full-height family used in the base-face recursion.

Each tetrahedral horizontal fiber face uses four coefficient rays. Its source closure is a positroid face of codimension two in $\Sigma_B$, and its image is birational: the supported T is recovered, and the four remaining rays are independent. The horizontal residue of (4) is the unit iterated coefficient residue of (5), transported to that source-face image. Thus it is the canonical form of the entire closed boundary pair whenever that birational image and its required descendants are normal.

## Why a collapsed interval has weight one

Let $B'$ be a base facet with $h(B')=2$. Its generic positive height lifts form a single source positroid cell of dimension

$$
(r-1)+4=r+3.
$$

They form a codimension-two face of the $(r+5)$-dimensional $\Sigma_B$. The corresponding image has the same dimension and is the regularized vertical boundary pair. Its positive source fiber in the closed parent is a singleton: the two height rays and three exterior rays form an independent five-ray configuration.

A dense point of that boundary has all three exterior coefficients strictly positive. It therefore lies in neither of the two selected loop sections $C_6=0$ and $C_8=0$. The positive closed images of the three selected sections cover the parent, by the dense cyclic-polytope triangulation followed by compactness. Hence this boundary is supplied by the middle section alone at its generic positive points.

The middle section is a positroid facet of the parent source, and the codimension-two face just described is a facet of that section. Its projection is birational onto the boundary variety. The positroid pole-center theorem identifies the residue of the transported middle-section form with the canonical source-face form, with coefficient one. The loop-section forms have no pole on this divisor: their positive intersections over $B'_{>0}$ have only a three-dimensional fiber, while lower base strata and exceptional points also have smaller dimension. A pole supplied by a source facet would instead have a full-dimensional positive image on that divisor.

Thus the residue of the three-section sum is exactly the single birational boundary form. Its orientation agrees with the parent boundary orientation: near a generic point outside the two closed loop images, the parent region and middle-tile region coincide. There is no opposite-side overlap and no weight two. This is the specific convex-fiber mechanism needed here; an arbitrary union of positive geometries need not have it.

For full-height descendants a fresh middle-height section may replace the original middle-height equation. Factorization (5) and the three-term simplex identity still apply. The preceding argument uses only the two external loop sections and the singleton positive boundary fiber, so it is unchanged by that replacement.

## Birational boundary coverage

All birational boundary faces appearing above are covered by the two finite new-tile catalogs and the established loop tiles. This deserves a source-level explanation.

At a generic horizontal tetrahedral face, or a height-two vertical face, the **closed parent positive height fiber is a singleton**. The initial endpoint or cyclic source has the full cone $K(T)$ over its entire base closure whenever the exterior block is nonzero. Thus this fiber is also a singleton in the original source, not merely in the smaller current base family. The three original selected tile images cover the original endpoint or cyclic parent. Any selected positive lift of such a target must therefore be that same source point. Hence the positive source face is covered by the intersections with the three original closed source tiles. There are only finitely many positroid intersections, and the positive cell is Zariski dense in its irreducible source closure. At least one original tile contains the entire source face.

Every positroid descendant of that face remains a descendant of the same original tile. The catalog covers all birational descendants, including those not assumed in advance to arise through a particular facet chain. A loop tile has an invertible external map and all its descendants are already known. The normality input therefore proves full positive geometry of each birational boundary pair used in the induction, by the source-to-image theorem. This argument does not replace a positive boundary region by the raw intersection of its complex variety with the parent amplituhedron.

## Induction and H1 consequence

Induct on the dimension r of the full-height base. At $r=0$, the image is the ordinary cyclic four-polytope $C_{6,4}$, with its established positive geometry. For $r>0$, every horizontal first boundary is a full birational positive geometry by the preceding section. A height-two vertical boundary is another such pair, with the unit residue proved above. A height-three vertical boundary has smaller base dimension and is covered by induction. The residue (4) has no other poles, and every actual first boundary has a nonzero prescribed residue. Its form is nonzero already from a horizontal residue. The normal positroid ambient $X_B$ has no regular top forms, giving uniqueness. Compactness, regular closure, smooth oriented interior, and the actual closed boundary pairs were established before the form calculation. Thus $(X_B,P_B)$ is a positive geometry.

Applying the induction to $B_E$ and $B_C$ proves the endpoint-repeat and cyclic-repeat nine-dimensional vertical pairs of H1. Reflection gives the other endpoint-repeat pair. The two interior-repeat vertical pairs are the established birational positroid images with parallel blocks $23|678$ and $34|678$; their complete descendant argument is in [rank-three-height-boundary.md](rank-three-height-boundary.md#interior-repeat-pair). The two nonloop horizontal pairs $R_1,R_5$ are proved in [shared-endpoint-product.md](shared-endpoint-product.md), and the other seven horizontal pairs have source loops and invertible seven-row models.

Therefore all fourteen first-boundary pairs in [rank-three-height-closure.md](rank-three-height-closure.md) are full positive geometries. The already constructed H1 form has exactly their simple poles and the unit residues proved there and above. Its Schubert ambient is normal with no regular top forms. Consequently

$$
\left(\{Y:\dim(Y\cap L_{12345})\geq2\},\
\mathcal A_{8,3,4}(Z)\cap\{Y:\dim(Y\cap L_{12345})\geq2\}\right)
$$

is a positive geometry for every positive $8\times7$ matrix Z. Its canonical form is the base $\operatorname{Gr}_{\geq0}(2,5)$ form wedged with the cyclic-four-polytope fiber form on the dense incidence chart. All new deductions remain subject to independent review.

The higher endpoint-block H2, H3, and H4 families are not included in this theorem. Their base compactifications and recursive boundary families require their own arguments.
