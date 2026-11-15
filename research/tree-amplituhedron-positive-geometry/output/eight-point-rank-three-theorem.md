# Eight point rank three theorem

**Current derivation:** for every real $8\times7$ matrix Z with positive ordered maximal minors,

$$
\bigl(\operatorname{Gr}_{\mathbb C}(3,7),\mathcal A_{8,3,4}(Z)\bigr)
$$

is a positive geometry. After choosing the interior orientation, its canonical rational twelve-form is nonzero and unique, has precisely the simple physical-boundary poles, and has the complete recursively prescribed residues, ending in oriented values $\pm1$.

**Independent review is pending. No novelty or priority claim is made.** This proves the requested statement for $(k,n)=(3,8)$ with the stronger all-positive-data quantifier. The universal proposition remains unresolved for $k=3,n>8$ and the nontrivial higher-rank range.

## Proof structure

The [assembly proof](../work/rank-three-assembly.md) combines the following independent steps.

| Facet class | Number | Closed positive-geometry proof |
| --- | ---: | --- |
| Short gap, represented by 1245 | 8 | Invertible seven-row positroid model |
| Balanced, represented by 1256 | 4 | Complete U boundary recursion |
| Consecutive four, represented by 1234 | 8 | Height-family theorem and interval induction |

The balanced theorem uses the completed [U catalog](../work/rank-three-closure-catalog.md): all 87 marked source classes, representing 290 source cells, have normal images and full recursive positive geometry. These counts classify source models, not necessarily distinct target faces.

For a consecutive facet, its dense incidence chart is a positive three-simplex family of the proved seven-point rank-two amplituhedron. The fourteen horizontal pairs consist of the H₁–H₄ height families, three U regions, and four loop images. H₁ is established in [fiber-one-gluing.md](../work/fiber-one-gluing.md). The [endpoint-height gluing theorem](../work/endpoint-height-gluing.md), with exact cone and source-form calculations, completes H₂–H₄. It allows contracted incidence divisors and retains loop restrictions when taking a boundary closure; an arbitrary union-of-positive-geometries assertion is not used.

The [endpoint inheritance theorem](../work/interval-endpoint-inheritance.md) identifies the shorter-interval horizontal pairs as actual recursive boundaries of these independently proved pairs. Their unit forms follow from transverse endpoint limits and the residue orientation rule. Descending through horizontal boundaries and then ascending through interval parents completes the consecutive facet without a circular boundary argument.

Finally, [facet extension](../work/facet-extension.md) glues the twenty oriented canonical facet forms and lifts them uniquely to the ambient Grassmannian. Nonzero facet residues give nonvanishing of the ambient form, and every facet already has its complete recursion.

The subsequent [explicit twelve-form theorem](../work/rank-three-form.md) identifies this form with the ten-term parity residue sum. Universal residue cancellation removes nonphysical poles; exact source-facet identifications give the normalized physical residues. Its [adjacent-row collision limit](../work/rank-three-collision-candidate.md) is the unit canonical form of the minimal positive Grassmannian. These supply concrete form inputs for the next-rank interval argument without changing the established parameter scope.

## Exact normality input

The new image-normality proofs use adapted-basis positroid models, complete-intersection linkage, explicit flag collapses, the Lam–Brion multiplicity-free criterion, and exact affine-chart depth certificates. The [H catalog](../work/rank-three-h-catalog.md) preserves the source masks, theorem mappings, and required descendant scope. The computational certificates use exact rational elimination and actual free resolutions, with all standard charts covered directly or by explicitly verified coordinate symmetries. Full-support kernel conjugacy extends the complex normality statements to every positive external matrix.

For H₃, each required birational boundary source is a loop image, a known coloop-4 image, or a descendant of a selected section. The [positive recovery argument](../work/rank-three-h3.md) proves this classification, including the essential loop qualification. The optional broader-parent model 7597 is outside these necessary cases. Its standalone normality is not assumed in this theorem; its unresolved or partial computational record is kept separate from the completed proof.

## Remaining universal task

The established parameter families are now $k=1$, $k=2$ for every allowed n with the specified generic quantifier, the minimal cases $n=k+4$, and this all-positive $(3,8)$ case. The [uniform corank-one reduction](corank-one-reduction.md) supplies fiber rigidity and a normality-based theorem for birational images in every rank with $n=k+5$.

The new [separated-facet source theorem](../work/corank-one-separated-facet.md) additionally identifies the unique full birational source phase of every separated physical facet in that corank-one family. A one-label exterior gap gives an invertible minimal-row model and hence a full facet theorem in every rank. Larger gap allocations still require their descendant normality, while consecutive facets have positive-dimensional generic source fibers.

The remaining research must extend the closed facet and gluing mechanisms to larger n and higher rank. The single-parameter theorem above does not provide that extension automatically, so the original exploration goal remains active.
