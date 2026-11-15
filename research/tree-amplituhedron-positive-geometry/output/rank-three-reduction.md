# Rank three eight point boundary reduction

The full $(k,n)=(3,8)$ positive-geometry statement remains unresolved. This batch proves one of its three facet classes, controls the vertical behavior of a rational consecutive-facet form, and reduces the remaining first-boundary problem to explicit finite families. **The new deductions await independent review.** The established rank-two theorem is unchanged.

The subsequent [closure checkpoint](rank-three-closure.md) strengthens this reduction: it proves the birational rank-three frontier theorem, reduces the U recursion to image normality, and corrects a missing cyclic case in the shorter-interval H list. The present report retains the preceding facet construction and should be read with that update.

## Facet classification

For every positive $8\times7$ external matrix, the actual regularized eleven-dimensional facet has one full-dimensional source phase:

| Physical support | Closed source condition | Source / generic fiber / image dimension | Status |
| --- | --- | --- | --- |
| $1234$ | $\operatorname{rank}C_{5678}\leq2$ | $13/2/11$ | Consecutive closure unresolved |
| $1245$ | $C_3=0,\ \operatorname{rank}C_{678}\leq2$ | $11/0/11$ | Full positive geometry proved |
| $1256$ | $\operatorname{rank}C_{34}\leq1,\ \operatorname{rank}C_{78}\leq1$ | $11/0/11$ | Six horizontal boundary pairs remain |

The proof uses supported-line sign allocations and dimension bounds. An independent exact combinatorial enumeration identifies the same maximal source cells among all 26,799 rank-three positroids on eight labels. Source counts do not count target faces. The complete data and method are in [the facet catalog](../work/rank-three-facet-catalog.md); the geometric classification is in [the separated-facet argument](../work/rank-three-separated-facet.md).

For $D_{1245}$, deleting the loop label 3 leaves seven independent external rows. The projection is an ambient Grassmannian isomorphism, and the remaining source condition is the cyclic positroid divisor $\Delta_{678}=0$ in $\operatorname{Gr}(3,7)$. The actual closed facet region is exactly its nonnegative image. Thus all eight short-gap facets obtained cyclically satisfy the full recursive positive-geometry axioms for every positive external matrix.

## Consecutive facet

On a dense incidence chart, the consecutive-four facet is a positive three-simplex family with lower fiber $\mathcal A_{7,2,4}$. Its candidate form is

\[
\Omega_{\Delta^3}\wedge\Omega_{\mathcal A_{7,2,4}}.
\]

The [interval reduction](../work/rank-three-interval.md) proves its closed source description, small incidence model, vertical first-boundary identification, and absence of unwanted vertical poles. The new ingredient is the [adjacent collision limit](../work/rank-two-collision.md): when two lower external rows coalesce transversely, the canonical eight-form limits to the canonical form of $\operatorname{Gr}_{\geq0}(2,6)$ with coefficient one and no pole in the collision parameter. Exact valuations of the six terms are retained in a reproducible script.

There are eighteen first-boundary components: four vertical and fourteen horizontal. Two vertical components and four horizontal components are loop-containing images under invertible seven-row maps and are already positive geometries. The endpoint vertical components belong to the smaller rank-three interval induction.

The other horizontal components fall into two families:

* **Height family H.** Seven components organize into four largest endpoint-block types. Their base is a six-dimensional rank-two positroid geometry on $5,6,7$, or $8$ supporting labels, with endpoint parallel blocks of size $1,2,3$, or $4$. Each dense residual fiber is a cyclic four-polytope on six explicitly constructed height rays. Positivity of every ordered five-minor is proved, with an exact symbolic certificate. The shorter-interval induction also requires cyclic base classes beyond the initially proposed asymmetric endpoint list; the correction is preserved in the interval note.
* **Parallel-pair family U.** Three representatives have parent parallel pairs $(12,56)$, $(23,67)$, or $(34,78)$, together with exterior rank at most two. They are the shared horizontal regions between consecutive and balanced facets.

Their ambient ten-dimensional varieties are normal Schubert or two-divisor varieties. Their full real boundary closures and recursive residues have not been proved. A positive base and positive dense fiber alone do not supply that conclusion.

## Balanced facet

The exact regularized $D_{1256}$ region is the compact image of the single positroid variety with parallel adjacent pairs $34$ and $78$. It has a closed lift to a small incidence model over a positive quadrilateral in the dual projective plane. Each fiber is the known positive $\operatorname{Gr}(3,6)$ in six effective external vectors.

Its ten first boundaries are identified:

* Four quadrilateral edges are loop-containing positroid images and are already positive geometries.
* Six horizontal components are $D_{1256}\cap D_M$, where

\[
M\in\{5678,1678,1278,1234,2345,3456\}.
\]

These are the U-type boundaries seen from consecutive facets. Proving their positive geometry using the balanced facet itself would be circular; an independent closed-family argument is needed.

The positive projection is birational on the dense cell but is not a global isomorphism. A seven-dimensional antiparallel source stratum has a one-dimensional fiber and six-dimensional image; two additional maximal contraction strata have dimensions $5\to4$. The entire noninjective positive image is therefore at most six-dimensional. This is distinct from the positive Schubert-singular locus, which also contains seven-dimensional loop strata with singleton positive fibers.

The complete incidence and boundary description is in [the boundary-geometry note](../work/rank-three-boundary-geometry.md). The [compressed core catalog](../work/rank-three-core-catalog.md) records 302 loop-free descendants, 93 marked-symmetry orbits, and the twenty-one nine-dimensional image cells in eight symmetry classes.

## Algebraic tool

The [positroid pole-center theorem](../work/positroid-pole-center.md) proves that every divisorial pole valuation of a positroid canonical form is centered on a positroid subvariety. Its proof uses log canonicity, reduction to compatible Frobenius splittings, and the classification of compatibly split subvarieties.

For a birational amplituhedron projection to a normal image, this excludes new poles arising over complex indeterminacy. Target poles are precisely the dimension-preserving source-facet images, and their residues match birationally with coefficient one. This resolves an algebraic pole issue but does not prove that the corresponding closed real boundary pairs are positive geometries.

The separate [normality note](../work/projected-image-normality.md) gives counterexamples to several tempting shortcuts. Normal affine source and prime affine-linear fiber equations do not imply normality of the entire image. Even a smooth proper source with reduced projective-space fibers need not have a normal target. Positroid-specific scheme and cohomological arguments remain necessary.

## Next proof obligation

The most concrete next target is the H family over $\operatorname{Gr}_{\geq0}(2,5)$, followed by its endpoint-parallel variants. One must identify the full boundary of the height-polytope family when base columns become parallel or vanish, and prove the residues on those closed pairs. The U families require the same treatment independently of the balanced facet they would complete.

Once H and U are proved with the required unit residue identifications, the consecutive interval induction and the balanced facet can be completed, and the already proved facet-extension theorem supplies the full $(3,8)$ canonical form. Until those closures are established, no rank-three amplituhedron theorem is claimed.
