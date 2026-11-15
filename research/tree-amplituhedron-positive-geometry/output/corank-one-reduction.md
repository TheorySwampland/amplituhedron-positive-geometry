# Corank one reduction in every rank

The universal tree amplituhedron proposition remains unresolved. The new [positive-twist argument](../work/twist-fiber-rigidity.md) proves a uniform fiber-rigidity theorem for every $k$ in the corank-one family $n=k+5$. It extends the positive-interior theorem and the normality-based recursive proof from rank three to every rank. **These are current derivations awaiting independent review; no novelty claim is made.**

Subsequent update: the [eight-point rank-three theorem](eight-point-rank-three-theorem.md) now completes H₂–H₄, the consecutive facets, and the full $(3,8)$ result. The present note retains the preceding corank-one checkpoint and its then-outstanding height-family targets.

## Combinatorial fiber theorem

Let C lie in a positive positroid cell with matroid $\mathcal M$. For a cyclic interval $J=[a,b]$, let $I_a$ be the forward cyclic greedy basis and put $B_J=I_a\setminus J$. The columns of the Muller–Speyer left twist indexed by $B_J$ form a basis of $\operatorname{span}(C_J)^\perp$. The twist preserves the positive cell, so for any fixed family of cyclic intervals,

$$
\dim\bigcap_J\operatorname{span}(C_J)
=k-r_{\mathcal M}\left(\bigcup_J B_J\right).
$$

The proof uses a triangular greedy-basis pairing and the established positive Laurent formula for the twist. It requires no representative sampling. Applying it to the deficient cyclic-interval conditions gives the dimension of each corank-one positroid fiber purely from its matroid, throughout the entire positive cell. The analogous closed-parent fiber dimension is also constant on every positive descendant cell.

Thus an interior fiber-dimension jump cannot provide an obstruction in any rank of the corank-one tree family. This conclusion is not asserted for higher-dimensional external kernels.

## Geometric consequence

Every positive-cell image in this family is smooth and contractible, and is exactly the actual interior of its closed image. The proof combines fiber rigidity with the affine bundle description, compact convex fibers, the closed-ball topology of the source, and the completed graph's $R_1$ property.

For birational sources, the entire boundary is the image of the source boundary. Its recursively regularized first-boundary pairs are precisely the dimension-preserving source-facet images. Therefore the following theorem now holds in every rank:

> If the image of a birational positroid source and every image reached along noncollapsed source-facet chains are normal, then its entire closed positive image is a positive geometry, with the transported source canonical form.

Pole support and unit residues come from the pole-center theorem; canonical-form uniqueness follows from the already proved vanishing of regular top forms on every normal corank-one positroid image. Since $R_1$ is known, the remaining normality condition is $S_2$.

For maps with positive-dimensional generic fibers, the interior theorem still holds, but source-boundary points can map to the target interior. Their full boundary recursion and the gluing of birational pieces remain separate requirements.

## Rank three progress

The [U catalog](../work/rank-three-closure-catalog.md) is now complete. Adapted-basis positroid models, complete-intersection linkage, and flag-collapse calculations settle all twelve previously open eight-dimensional models and seven of the nine seven-dimensional models. The durable records are [the two-line model](../work/rank-three-two-line.md), [the five-direction image model](../work/rank-three-eight-image.md), [its flag-collapse companion](../work/five-direction-model.md), and [the six-direction model](../work/rank-three-six-direction.md).

An independent algebraic criterion also helps: Lam's image-class formula and Brion's multiplicity-free theorem prove normality for eight of the checkpoint's models. The [exact class record](../work/corank-one-class.md) retains all 21 expansions. Coefficients greater than one merely prevent this criterion from applying; they are not evidence of nonnormality.

The final two models are settled by an [exact affine-chart depth certificate](../work/rank-three-two-line-cm.md). It covers all 70 standard Grassmannian charts across the two varieties. Every nonempty chart has dimension seven and an exact free resolution of length five over a polynomial ring in twelve variables, proving Cohen–Macaulayness. The established $R_1$ theorem then gives normality. This is an exhaustive chart computation, not point sampling.

Consequently all 87 marked source classes, representing 290 source cells, now have full positive-geometry proofs. The original targets and their proof references remain in the catalog. These counts do not purport to count distinct target varieties or faces.

The [balanced-facet theorem](../work/rank-three-balanced-theorem.md) assembles this recursion into full positive geometry for all four balanced physical facets, for every positive external matrix. Together with the previously proved short-gap class, twelve of the twenty physical facets are established. The eight consecutive-four facets remain unresolved.

The five-label H₁ incidence region is also now a full positive geometry. The [shared-endpoint theorem](../work/shared-endpoint-product.md) proves both nonloop horizontal pairs. The [vertical-boundary analysis](../work/rank-three-height-boundary.md) supplies all 131 symbolic base-height cones and the complete 135-cell birational-section catalog. Finally, the [fiber-one gluing proof](../work/fiber-one-gluing.md) handles endpoint and cyclic degenerations by induction over base faces, with explicit unit residues. It does not assume that an arbitrary union of positive geometries is positive. This closes all fourteen H₁ first boundaries and their recursion.

## Remaining scope

The remaining $(3,8)$ work is the H₂, H₃, H₄ height families and the associated mixed endpoint-block families needed by the shorter-interval induction. Their larger supported bases require complete closure and residue arguments; the H₁ proof does not automatically supply those. Completing them would finish the consecutive facets and allow the established facet-extension theorem to give the full $(3,8)$ result.

In parallel, the new uniform reduction makes positroid-specific $S_2$ mechanisms relevant in every corank-one rank. The original proposition still includes all higher-corank cases $n>k+5$, which these results do not settle.
