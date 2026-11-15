# Assembly of the rank three eight point theorem

Status: complete current derivation, 2026-11-15; independent review pending. The argument proves the full $(k,n,m)=(3,8,4)$ positive-geometry theorem for every positive external matrix. The final H₃ boundary proof uses the actual loop/coloop/selected-section classification; it does not assume normality of the optional broader-parent model 7597. No novelty claim is made.

## Scope

The parameter pair is $k=3,n=8,m=4$, for every positive $8\times7$ external matrix Z. This strengthens the requested generic-positive-data quantifier for that single pair. It does not settle arbitrary $n>8$ at rank three or any unresolved higher-rank family.

The physical boundary has twenty facet components in three cyclic types:

| Type | Representative support | Number | Independent proof |
| --- | --- | ---: | --- |
| Short gap | 1245 | 8 | Invertible seven-row positroid model |
| Balanced | 1256 | 4 | Completed U source recursion |
| Consecutive | 1234 | 8 | Interval induction described below |

The exact closed source phases and their status are in [rank-three-separated-facet.md](rank-three-separated-facet.md), [rank-three-balanced-theorem.md](rank-three-balanced-theorem.md), and [rank-three-interval.md](rank-three-interval.md). The source classification, rather than a count of source strata alone, identifies these as the actual regularized facets.

## Independent horizontal theorem

On the rank-one incidence chart of the consecutive facet, retain the supported positive line $\ell=\sum_{i=1}^4u_iZ_i$. The candidate eleven-form is

$$
\omega_4=\Omega_{\Delta^3}(u)\wedge
\Omega_{\mathcal A_{7,2,4}(Q(u))}.
$$

The lower seven-point amplitude is a proved full positive geometry for every positive quotient configuration. Its fourteen facets give fourteen horizontal pairs. Four are known loop images and three are U pairs. The remaining seven belong to the four height types, with multiplicities two H₁, two H₂, two H₃, and one H₄.

H₁ is proved in [fiber-one-gluing.md](fiber-one-gluing.md). The closed geometry and full base-face reductions for H₂, H₃, and H₄ are respectively [rank-three-h2.md](rank-three-h2.md), [rank-three-h3.md](rank-three-h3.md), and [rank-three-h4.md](rank-three-h4.md). Their common recursive mechanism is [endpoint-height-gluing.md](endpoint-height-gluing.md).

For H₂ and H₄, every birational descendant of the original height source has a proved normal image, using the [H catalog](rank-three-h-catalog.md) and the exact completed certificates. For H₃, the actual boundary-source classification is sufficient: a required birational source face has a loop, has coloop 4, or has unique T-recovery in the original parent and hence belongs to a selected section. The first two classes are known, and all birational descendants of the selected sections have normal images. This argument does not assert that the original three sections contain every arbitrary birational source descendant.

The all-rank corank-one source-to-image theorem consequently proves every required birational boundary pair. The height-family induction proves H₂–H₄ through their full closed boundaries, including contracted incidence divisors and inherited loop restrictions. Normality of the connected broader-parent model 7597 is not used: it belongs to none of the three classes that can supply a required boundary face.

The coefficient-one source identities are established in [endpoint-height-unit.md](endpoint-height-unit.md). The final section of [interval-endpoint-inheritance.md](interval-endpoint-inheritance.md) compares their three-term polytope pushforwards with the horizontal residues of $\omega_4$. Thus there is no residual scalar-normalization assumption in using these height geometries as the consecutive facet's horizontal boundaries.

## Mixed interval boundary and consecutive facet

The shorter-q list cannot be replaced by only the nonwrapping endpoint-block formula: the earlier five-label cyclic example disproved that exhaustive classification. The [endpoint inheritance theorem](interval-endpoint-inheritance.md) instead identifies every shorter-interval horizontal pair as an actual boundary pair of the corresponding longer-interval horizontal geometry.

After the fourteen q=4 horizontal geometries are proved independently, descend to q=3,2,1 through this inheritance. The positive rescaled endpoint quotient configuration stays strictly positive; its compact lower-facet model proves equality of the entire limiting boundary pair. Generic unique supported-line recovery excludes an extra positive phase on that component. Anticommutation of residues supplies exactly the induced orientation sign and no multiplicity.

Now ascend through the interval regions $S_{[1,q]}$. At q=1 the pair is the established rank-two seven-point amplituhedron. At each later q, the horizontal pairs are already positive by the descending argument. Endpoint vertical pairs have smaller q, and interior vertical pairs are known invertible seven-row loop images. The interval note and the [adjacent-row collision limit](rank-two-collision.md) prove vertical regularity, unit residues, and absence of unwanted divisorial poles. Normality and top-form uniqueness on the Schubert ambient finish each step.

The independent H input is now complete, so this proves the entire consecutive-four facet. The two inductions have different roles and introduce no circular use of positive geometry of an interval parent to establish one of its required horizontal pairs.

## Ambient extension

With all twenty actual oriented facets proved, [facet-extension.md](facet-extension.md) applies. The physical Schubert divisors are normal and their codimension-two compatibility is controlled by the established two-divisor geometry. The oriented boundary-of-boundary relation matches the deeper residues and glues the facet forms into the boundary dualizing sheaf. Vanishing of $H^0$ and $H^1$ of the ambient Grassmannian canonical bundle gives the unique rational twelve-form.

Every actual facet has a nonzero canonical form, so the ambient form is nonzero and has a simple pole on every physical boundary component. Its residues are exactly the proved facet forms, whose recursive residues terminate at the prescribed oriented values $\pm1$. Compactness, regular closure, and the smooth oriented amplitude interior are the already established real-region inputs.

No step here requires an additional generic condition on positive Z: the geometric calculations use strict ordered-minor positivity, and image normality is transported from any computational kernel normalization to every full-support kernel by diagonal source changes. This proves the all-positive $(3,8)$ theorem, with a nonzero unique canonical twelve-form and the full recursive unit-residue prescription.

## Certificate scope

The [endpoint-height class calculation](endpoint-height-class.md) settles the multiplicity-free models, and completed exact affine-chart calculations are retained in [endpoint-height-cm.md](endpoint-height-cm.md). Each computed cover contains all 35 standard charts, either by a direct exact free resolution or by transport under an explicitly verified source-matroid automorphism fixing the normalized kernel.

An earlier sufficient assembly route asked for normality of every broader-parent birational image. That would include model 7597. The final H₃ proof replaces that sufficient condition with a proved classification of every image actually required by the recursive boundary. This completes the amplituhedron theorem without claiming the stronger standalone normality result. The original broader target and its partial computational record remain preserved for future research.
