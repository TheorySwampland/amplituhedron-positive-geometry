# Third boundary of the rank-four separated source

Date: 2026-11-15. Status: exact new local cover extension and structural normality matching; independent review pending. Ambient normality is complete through depth two. Depth three is explored but not complete. No claim of full separated-facet positive geometry follows from the completed shallower layers.

## New source count

Starting from the retained depth-two records for

\[
\Pi_0=\{r_{34}\leq1,\ r_{789}\leq2\}\subset\operatorname{Gr}(4,9),
\]

the local affine-reflection algorithm computes only the next covers of nonloop sources. The previous 75 source records and their existing cover lists are loaded unchanged apart from the new theorem references. No earlier source enumeration, image-class calculation, or exact elimination is rerun.

The extension adds 244 distinct source cells of dimension twelve, bringing the retained total to 319:

| Depth below the fifteen-dimensional source | Source count | Source dimension | Image dimension |
| ---: | ---: | ---: | ---: |
| 0 | 1 | 15 | 15 |
| 1 | 11 | 14 | 14 |
| 2 | 63 | 13 | 13 |
| 3 | 244 | 12 | 12 |

All newly encountered fibers have dimension zero, using the exact retained-parallel-line criterion. There are no contracted cover edges through this depth. Loop branches are closed by their invertible eight-row models and are not expanded further; the table is not a count of every source cell in the entire positroid closure.

The eleven first images and all 63 second images are normal. The previously unmatched sixteen second-level sources are covered by the six irreducible triple intersections and two Schubert-linkage models in [rank-four-triple-image.md](rank-four-triple-image.md). The strengthened [three-divisor theorem](three-divisor-irreducibility.md) proves intrinsic normality for those six intersections, without needing a corank-one source presentation. Their frozen model list remains in the earlier data, even though they no longer occur in the unresolved list.

## Current third-level matching

The new layer has the following distribution:

| Image normality input | Source count |
| --- | ---: |
| Invertible loop image | 105 |
| Disjoint-block theorem | 6 |
| Two-chain theorem | 35 |
| Branched laminar theorem | 14 |
| Fixed four-plane and two-plane incidence | 8 |
| Common-core component contact | 2 |
| Auxiliary flag-Schubert section | 8 |
| Intrinsic four-divisor complete intersection | 1 |
| Unmatched crossing source | 65 |
| Total | 244 |

Thus 179 of the new source images have normal ambient closures. The 65 remaining sources form 19 complex matroid models under exact arbitrary-label isomorphism. The original 76-source, 23-model target list is preserved with updated theorem metadata. Every remaining source and its dual matroid is nonlaminar; the data retain explicit circuit-closure witnesses. The normality of a parent image is not used as a substitute for normality of its new crossing divisor.

The completed-depth field in [separated-boundary.json](rank-four/separated-boundary.json) remains **2**, although its explored-depth field is **3**. This distinction is intentional.

## Eight fixed-subspace matches

Suppose a twelve-dimensional source image is contained in

\[
X(A,B)=\{Y\in\operatorname{Gr}(4,8):Y\cap A\ne0,
\quad Y\cap B\ne0\},
\]

where \(\dim A=4\), \(\dim B=2\), and \(\dim(A\cap B)\leq1\). Choosing independent witness lines gives dimension

\[
3+1+\dim\operatorname{Gr}(2,6)=12.
\]

If the two witnesses coincide, their intersection is a fixed line and the four-planes containing it form \(\operatorname{Gr}(3,7)\), also of dimension twelve. For zero-dimensional \(A\cap B\), this latter case is absent. Consequently every irreducible component has dimension twelve; the two components in the one-dimensional-overlap case are the independent-witness component and the fixed-line Schubert component.

An auxiliary basis makes A and B coordinate intervals. Their incidence intersection is then a union of positroid varieties, and each irreducible component is normal and Cohen–Macaulay. A twelve-dimensional irreducible source image contained in this intersection equals one such component. This argument applies for any of the physical four-planes on which the source image vanishes, not only the original \(L_{1256}\).

The source rank condition \(r_J\leq3\) on seven labels gives a supported source line on the complementary pair, hence the target incidence with its two-plane B. Eight third-level sources have such a condition and a physical four-plane A with \(\dim(A\cap B)\leq1\). Their complementary pairs and affine windows are:

| Complementary pair B | Source affine window |
| --- | --- |
| 89 | \([5,6,4,7,10,11,9,12,17]\) |
| 78 | \([5,6,4,8,10,11,9,16,12]\) |
| 12 | \([5,10,4,7,8,11,9,12,15]\) |
| 56 | \([6,7,4,10,8,14,9,11,12]\) |
| 56 | \([6,8,4,7,10,14,9,11,12]\) |
| 12 | \([6,10,4,7,8,11,9,14,12]\) |
| 12 | \([6,10,4,7,8,12,9,11,14]\) |
| 56 | \([7,6,4,8,10,14,9,11,12]\) |

This supplies an actual image-normality proof, rather than classifying these sources by the shape of their rank equations alone.

## First new crossing families

The original 23-model list is frozen in [separated-third-model.json](rank-four/separated-third-model.json), with four models now marked normal and 19 still pending. Its [generator](rank-four/separated-third-model.py) uses the preserved initial masks, constructs circuit-incidence graphs, and verifies each isomorphism on all 126 basis bits. These are equivalences of complex images under full-support kernel transport; positive pairs and orientations remain separately labeled. The theorem updates use the retained exact masks and permutation records and do not repeat that isomorphism calculation.

Four representatives illustrate the completed mechanisms within that frozen target set.

### Enlarged rank-two block crossing a rank-three block

The source

\[
r_{34}\leq1,\qquad r_{1789}\leq2,\qquad
r_{12345}\leq3
\tag{1}
\]

has window \([5,7,4,8,11,12,9,10,15]\), 82 bases, and source/image dimension twelve. Its rank-two four-label block and rank-three five-label block meet in label 1; the parallel pair 34 lies in the latter. The [flag-section theorem](rank-four-third-normality.md#enlarged-rank-two-crossing-model) identifies its image with

\[
\{Y:\dim(Y\cap L_{23456})\geq2,\quad
Y\cap L_{256}\ne0,\quad Y\cap L_{6789}\ne0\}.
\]

This is an irreducible reduced Cartier section of a thirteen-dimensional flag Schubert variety. An auxiliary target basis identifies the section itself as a positroid variety, proving normality, Cohen–Macaulayness, and rational singularities for every full-support kernel. The exact representative mask `0xeffbfe003ffffffe001c7f1fc03ffbc` fixes the four-source class; its retained permutations transport these complex properties.

### Nested source rank-two block

The [second flag model](rank-four-third-flag.md) has conditions

\[
r_{34}\leq1,\qquad r_{789}\leq2,\qquad
r_{1234}\leq2,\qquad r_{123459}\leq3.
\]

Its window is \([3,7,4,8,10,11,9,15,14]\), with 84 bases and mask `0xeffbfe003fffbfee07fff7fdc1fb800`. Its image is the same type of flag section, now for \(S=L_{678}\subset B=L_{56789}\) and \(F=L_{1256}\), with \(\dim(B\cap F)=2\) and \(\dim(S\cap F)=1\). The explicit auxiliary target positroid proves normality, Cohen–Macaulayness, and rational singularities for this second four-source class, for every full-support kernel. These two new classes account for exactly eight source cells.

### Contact of the two components of a triple intersection

The source

\[
r_{34}\leq1,\quad r_{129}\leq2,\quad r_{789}\leq2,
\quad r_{1234789}\leq3
\tag{2}
\]

has window \([6,7,4,8,10,14,9,12,11]\), 76 bases, and source/image dimension twelve. It lies in the thirteen-dimensional residual source of the common-two-plane triple and acquires a supported line on 56. Therefore its image lies in the intersection of the known Schubert component \(R=\{Y:Y\cap L_{56}\ne0\}\) and the normal residual component M of that triple.

The [common-core contact theorem](common-core-contact.md) now proves that the entire scheme \(R\cap M\) is integral and Cohen–Macaulay of dimension twelve. Its exact union sequence gives the contact depth bound; the good contact locus is irreducible, the excluded strata have smaller dimension, and an explicit determinant deformation proves generic reducedness. The source image equals this contact by containment and dimension, and the existing image \(R_1\) theorem proves normality. No Gorenstein or rational-singularity conclusion is asserted.

The exact representative basis mask is `0xeffbfe003fe3f8fe07fc7f1fc01b8c6`. The retained nine-label permutation \([5,6,4,3,1,2,9,8,7]\) identifies the other source, window \([6,10,4,8,7,11,9,12,14]\) and mask `0x3fdffffe07fbffffc1ffffe`, with that representative. Both have 76 bases. Thus precisely this two-source complex class is removed from the pending list. All original source records remain available.

### Four physical divisors

The source

\[
r_{34}\leq1,\quad r_{789}\leq2,\quad
r_{34567},r_{12349},r_{16789}\leq3
\tag{3}
\]

has window \([6,8,4,7,11,10,9,14,12]\), 92 bases, and source/image dimension twelve. Its physical zeros are exactly

\[
D_{1256},\quad D_{1289},\quad D_{2345},\quad D_{5678}.
\]

The [four-divisor geometry theorem](four-divisor-geometry.md) proves that this entire intersection is reduced, irreducible, and normal of dimension twelve. Its witness analysis supplies the missing four-divisor argument: the independent-witness locus gives the sole full-dimensional component, the two-plane witness locus has an explicit three-component description, and exact transverse points control the possible divisorial degenerations. The intersection is a local complete intersection, hence Cohen–Macaulay. Containment and the retained image dimension identify the source image with that whole intersection.

The exact mask `0xeff3fc003ffffffe00ffffffc1ffbde` identifies this one-source model. Its proof and [exact rank-four witnesses](four-divisor-witness.json) are linked without rerunning that certificate. No rational-singularity claim is attached to this class. Normality of its lower recursive boundaries remains a separate requirement.

## Artifact and scope

The exact current scope is **319 visited source cells, normality complete through depth two, 244 third-level cells with 179 matched and 65 unmatched**. None of the unmatched images has been proved nonnormal. The frozen target set has 23 complex model classes, of which four are now normal and 19 remain pending; these are not counts of actual real positive boundary pairs.

The normality metadata can be refreshed without recomputing covers:

    uv run research/tree-amplituhedron-positive-geometry/work/rank-four/separated-boundary.py --refresh-theorems

The new depth-three extension is reproduced by:

    uv run research/tree-amplituhedron-positive-geometry/work/rank-four/separated-boundary.py --depth 3
    uv run research/tree-amplituhedron-positive-geometry/work/rank-four/separated-third-model.py

No full \(\operatorname{Gr}(4,9)\) positroid enumeration or earlier-rank certificate is part of this work. Deeper source recursion remains outside the completed scope.
