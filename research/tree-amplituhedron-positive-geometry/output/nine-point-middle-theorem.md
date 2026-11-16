# Nine-point middle-tile theorem

Date: 2026-11-15. **Current derivation; independent review pending. No novelty or priority claim is made.**

For generic positive $9\times7$ external data Z, let

$$
\Sigma=\{C\in\operatorname{Gr}(3,9):
r(C_{34})\leq1,\quad r(C_{789})\leq1,\quad
r(C_{2345})\leq2\}.
$$

Here $\Sigma$ denotes the positroid closure with the indicated generic ranks. Its compact image

$$
Q_Z=\Phi_Z(\Sigma_{\geq0})
$$

is a positive geometry in the eleven-dimensional physical divisor $D_{1256}\subset\operatorname{Gr}(3,7)$. Its canonical form is the birational transport of the source positroid form, with unit oriented residues. The theorem includes the entire closed boundary recursion, not only the first residue calculation.

The generic qualification means one common nonempty real Zariski-open subset of the external-data space, intersected with the strictly positive locus. Some individual models hold for every positive Z; their combination here is asserted only on that common generic set.

## Proof structure

The [three-section construction](../work/nine-mixed-section.md) proves birationality of the source map and gives an explicit positive inverse on its open cell. The [middle recursion](../work/nine-mixed-middle-recursion.md) identifies all twelve first boundary pairs as the compact images of the twelve noncollapsed source facets, with distinct target prime divisors and unit source residues.

The retained source catalog contains 10,529 cells. Exactly 10,437 have birational image maps and occur in the completed noncollapsed recursion:

| Source class | Birational image count | Required input |
| --- | ---: | --- |
| At least two loops | 9,205 | Invertible external map on at most seven active rows |
| Exactly one loop | 1,066 | Exact match to completed eight-point normality models |
| No loop | 166 | Generic shadow theorem and explicit incidence geometry |

The other 92 source cells are contracted and are not counted as boundary pairs of the same dimension. These counts concern labeled source images and do not assert that all their target regions are distinct.

The [complete normality classification](../work/nine-middle-generic-normality.md) supplies normality and vanishing of regular reflexive top forms for every one of the 166 loop-free image closures. Its final two weighted configurations are proved in the [center-one section](../work/nine-middle-center-one.md) and [two-triple incidence](../work/nine-middle-two-triples.md) notes. The first needs generic data; the second has an intrinsic all-positive normality proof. A failed sufficient Bott shortcut is retained separately and is replaced by a geometric proof.

Every descendant retains the consecutive rank-one block 789. The [parallel-block admissibility theorem](../work/nine-middle-fiber-admissibility.md) therefore proves smoothness of its actual positive interior whenever its map is birational and its image normal. This controls the real interior without a false higher-corank fiber-rigidity assumption.

The [arbitrary-corank birational transfer theorem](../work/higher-corank-birational.md) now applies inductively along every noncollapsed source-facet chain. It identifies the entire regularized boundary regions, transports each residue with coefficient one, and uses the established top-form vanishing for uniqueness. Induction from dimension zero closes all 10,437 birational descendant pairs, including the root Q.

## Remaining scope

The full mixed phase with only $r(C_{34})\leq1$ and $r(C_{789})\leq1$ has a closed three-section cover by Q and the loop-7 and loop-9 tiles. All three tiles are now positive geometries. Their union is now proved positive by the separate [mixed-phase theorem](nine-point-mixed-phase-theorem.md), which establishes its sixteen first pairs and full height recursion. This uses an explicit closed induction; a union of positive geometries is not automatically a positive geometry.

This theorem proves one genuine nine-point birational tile and its descendants. It does not prove the full $(3,9)$ amplituhedron or the universal tree $m=4$ proposition.
