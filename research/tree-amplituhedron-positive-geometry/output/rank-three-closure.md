# Rank three closure and normality reduction

The full $(k,n)=(3,8)$ amplituhedron statement remains unresolved. This batch gives a general frontier theorem for its birational positroid images and reduces their recursive positive geometry to normality of a finite family of complex images. It also proves new closed boundary geometries and corrects a missing cyclic case in the height-family induction. **All new deductions await independent review.** The rank-two theorem is unchanged.

The subsequent [corank-one checkpoint](corank-one-reduction.md) completes all 21 normality targets listed below, proves the balanced facet and H₁, and extends fiber rigidity and the normality reduction to every corank-one rank. The present note retains the preceding checkpoint and its intermediate counts.

## Corank one algebraic theorem

For any positroid variety $\Pi\subset\operatorname{Gr}(k,n)$ and any kernel line $K$ with all coordinates nonzero, let $W$ be its image closure in $\operatorname{Gr}(k,n-1)$. The [completed-graph argument](../work/corank-one-normality-route.md) proves:

* The full incidence graph is irreducible, normal, and has rational singularities. This follows from a tower of projective bundles with varying $K$, trivialized over the coordinate torus.
* Its proper projection to $W$ has reduced projective-linear fibers. Every codimension-one point of $W$ lies in the maximal-rank bundle locus, so $W$ satisfies $R_1$. Normality therefore reduces to $S_2$.
* Some positroid descendant of $\Pi$ maps birationally onto the same complex image $W$. Positive fiber vertices supply a finite cover by such descendant images; irreducibility supplies one with dense image. Thus every corank-one positroid image is rational.
* If $W$ is normal and positive dimensional, $H^0(W,\omega_W)=0$. A formal-fiber and Leray argument proves the needed canonical-form uniqueness without assuming rational singularities of $W$.
* A scheme-theoretic complete intersection of nonbasis Plücker hyperplanes has a normal image with rational singularities. The pushed Koszul resolution proves the required sheaf descent directly.

The missing $S_2$ condition is substantive. The [new linear-incidence counterexample](../work/linear-incidence-normality.md) has a smooth proper graph, reduced projective-linear fibers, and a globally prime homogeneous linear-incidence ideal, but a nonnormal image. It is not a positroid example or an amplituhedron counterexample.

## Real frontier theorem

Let $\Pi\subset\operatorname{Gr}(3,8)$ project birationally, let $S$ be its positive cell, and let $Q$ be the image of its entire nonnegative closure. The [frontier argument](../work/rank-three-u-closure.md) proves

$$
\operatorname{int}_{W(\mathbb R)}Q=f(S),\qquad
\partial Q=f(\partial\Pi_{\geq0}).
$$

The positive cell has constant zero-dimensional fibers and maps locally isomorphically onto a smooth open image. To exclude a source-boundary fiber from the target interior, the proof uses the closed-ball topology of a positroid closure and the convexity of each positive fiber. Removing a fiber contained in the ball's boundary leaves a contractible space. Relative Vietoris–Begle therefore gives zero local cohomology at its image. An interior point in the $R_1$ real image variety has a nonzero top mod-two local class, a contradiction.

Consequently the actual first-boundary pairs are precisely the closed images of source positroid facets that preserve dimension. Distinct such facets cannot give the same prime divisor, by the codimension-one valuation argument. The same statement applies recursively to their birational descendants. This identifies the regularized real regions and their induced orientations; it does not substitute raw physical-divisor intersections for them.

The interior equality alone also holds for every rank-three eight-label positroid image, even when its generic fiber is positive dimensional. Its source boundary can then map into the target interior, so the boundary equality and source-facet recursion above are retained only for birational projections.

## Conditional positive geometry theorem

Starting from a birational rank-three positroid source, follow only source-facet arrows that preserve image dimension. If the complex image of every source reached in this recursion is normal, then the entire closed starting image is a positive geometry.

The proof is induction on dimension. The frontier theorem identifies its actual boundary pairs. The [pole-center theorem](../work/positroid-pole-center.md) gives precisely their simple poles and transports source residues with coefficient one. Induction supplies the full boundary canonical forms, and the new vanishing $H^0(W,\omega_W)=0$ supplies uniqueness. The orientation is transported from the positive source cell and inherited along the actual boundary. Zero-dimensional residues retain their signs.

Thus normality, or equivalently $S_2$ in this setting, is sufficient to finish each such finite recursion. Separate image rational-singularity, interior, pole, or normalization hypotheses are no longer required.

## Closed boundary family

The [three-block theorem](../work/rank-three-block-image.md) proves full positive geometry for every rank-three positroid consisting of three rank-one blocks on eight labels, including nonconsecutive blocks. For maximum block size at most five, its image is a normal toric inner projection of a Segre variety. An integer-decomposition argument proves normality, and every coordinate boundary deletes an external row, giving an invertible seven-row positroid image. The entire closed positive product has a regular recovered-line inverse. The remaining $6,1,1$ block type is a cyclic four-polytope.

This resolves the entire three-block bottom family of the balanced-facet descendant catalog. A further six-dimensional family has a common-basis positroid ambient and only loop or three-block boundary pairs, so the conditional theorem completes its full positive geometry as well. Higher-dimensional image models are organized in the [closure catalog](../work/rank-three-closure-catalog.md); counts there refer to source symmetry classes, not automatically to distinct target faces.

The [four-block theorem](../work/rank-three-four-block.md) proves normality and rational singularities for every source with four parallel classes and uniform rank-three simplification. Three or fewer nontrivial blocks give one-step Dynkin-quiver orbit closures. The $2,2,2,2$ case uses a separate explicit cohomology calculation. A torus product transfers the universal image theorem to every fixed full-support kernel. This settles ambient normality for that family; positive geometry of an individual node still requires its lower image models in the induction.

All seven nonloop nine-dimensional first-boundary varieties of a representative U region are now normal and Cohen–Macaulay. The proof uses Schubert models, irreducible triple-divisor complete intersections, and linkage to known components in the two reducible cases. The catalog includes the additional marked type from the other U representative. Their lower-dimensional descendants remain part of the induction.

The [disjoint-product theorem](../work/disjoint-product-theorem.md) proves full positive geometry for a rank-two positroid on a cyclic block of $p=3,4,5,6$ labels together with a positive line on the complementary block. It includes every rank-two positroid base face. Explicit local quotient models prove image normality; the positive intersection inverse identifies the entire closed product and its boundaries. The six-label cases require saturated toric, determinantal, and reductive-quotient models. This resolves a further full family in the U recursion and the disjoint-product boundary of the H₁ shared-endpoint regions.

The exact U recursion has 290 loop-free birational source models in 87 marked-symmetry classes. Normality is proved for 66 classes (214 cells); full positive geometry, including the required descendants, is proved for 56 classes (187 cells). The remaining normality problem has just the following four source configurations:

| Dimension | Simple source configuration | Remaining classes | Source cells |
| ---: | --- | ---: | ---: |
| 7 | Five directions on two three-point lines | 9 | 32 |
| 8 | Five directions with one three-point line | 8 | 30 |
| 8 | Six directions with a three-point and a four-point line | 3 | 12 |
| 8 | Six directions with three three-point lines | 1 | 2 |
| Total | | 21 | 76 |

The catalog retains every representative, source basis mask, and child relation. Proving normality for these 21 models would complete the U family by the conditional theorem; it would not by itself finish the H family or the full amplituhedron.

## Height family and correction

For the five-label height region $H_1$, the [closure calculation](../work/rank-three-height-closure.md) identifies all fourteen first boundaries: five vertical base facets and nine horizontal cyclic-polytope facets. Seven horizontal pairs have source loops and are already known positive geometries. The remaining two are explicit products with an endpoint-containing four-ray simplex.

The cyclic base facet $\Delta_{15}=0$ requires an antiparallel endpoint chart. Its three bounded slope gaps give a new positive six-ray height cone and a regular transverse limit. This case was missing from the previous shorter-interval H list. The correction and its concrete counterexample are preserved in the interval and height-closure notes; the four largest symmetric H types remain valid.

The [unit form calculation](../work/rank-three-height-form.md) proves

$$
\Omega_\Pi=\Omega_{\operatorname{Gr}_{\geq0}(2,5)}\wedge\Omega_{\Delta^5}
$$

on the dense source chart, with coefficient one. Three birational source sections give the rational height candidate. Pole-center control and the fourteen-boundary classification prove that its poles are exactly those actual first boundaries, all simple, with explicit nonzero generic residues. The five vertical total pairs and two nonloop horizontal total pairs still need their full recursive proofs.

## Next target

The most direct U route is now to prove normality for the remaining image models in the exact descendant catalog, using common-basis positroid descriptions, determinantal models, or appropriate quiver incidence resolutions. The real frontier and canonical uniqueness no longer need to be solved again for each model. The [torus-image determinant calculation](../work/torus-image-determinant.md) records an excess-component obstruction to one tempting determinantal shortcut, so that shortcut should not be reused without saturation and a depth argument for the main component.

For H, continue the seven unresolved $H_1$ boundary pairs and include the corrected cyclic class. Completing H and U would complete the consecutive and balanced rank-three facets; the established facet-extension theorem would then give the full $(3,8)$ result. Neither that result nor the universal higher-rank proposition is claimed at this checkpoint.
