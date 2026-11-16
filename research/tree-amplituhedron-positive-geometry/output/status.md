# Tree amplituhedron positive geometry exploration

The exploration began on 2026-11-15 after a full reading of [ENTRY.md](../ENTRY.md), the [input provenance](../input/README.md), and the [specified proposition](../input/06-tree-amplituhedron-positive-geometry.md). **The current derivation proves the specified statement for $k=2$ and every $n\geq6$ with the required generic-positive-data quantifier, and proves the full $(k,n)=(3,8)$ statement for every positive external matrix. Independent review is pending. The rank-two cases $n=6,7,8$ also have the stronger all-positive result. The universal proposition remains unresolved outside the established families.** Eleven exploration batches now include the full generic nine-point mixed-phase theorem, a uniform three-divisor component theorem, generic image normality in arbitrary corank, a parallel-block real-interior theorem, and a closed pair-support family in every corank-one rank. Exact examples and failed sufficient criteria remain recorded separately from the proved results. No novelty or priority claim is made.

## Established parameter

The [rank-two theorem](rank-two-theorem.md) assembles the proof for all $n\geq6$:

* Every cyclic-interval incidence region with interval size at most four is a positive geometry for every positive external matrix and every $n$. The proof includes its closure, all first boundaries, and unit residues.
* A physical facet is the regularized union of at most two such interval phases on selected external configurations.
* Generic strict gluing follows by decreasing the supported interval size. Horizontal boundary varieties from different phases are generically distinct; shared vertical boundaries are smaller unions with nonzero canonical forms. A finite exceptional-locus construction supplies one nonempty real Zariski-open set.
* Canonical facet forms glue by oriented residue balance and lift uniquely through the boundary dualizing sheaf. This proves ambient existence and all recursive axioms without requiring an explicit general numerator.

The [seven-point theorem](seven-point-theorem.md) additionally gives an explicit six-term eight-form and exact denominator calculations. The [eight-point facet proof](../work/eight-point-facet.md) removes the generic restriction in the new two-phase case at $n=8$. The new [eight-point rank-three theorem](eight-point-rank-three-theorem.md) proves every recursive axiom for $(3,8)$ and every positive Z. The previously known elementary families $k=1$ and $n=k+4$ remain established inputs. Rank three with $n>8$ and the nontrivial higher-rank range are still open in this exploration.

## Strongest partial result

Let $Z$ have positive ordered maximal minors and let $\mathcal F$ be a finite family of physical four-label supports $I=\{i,i+1,j,j+1\}$. Then

\[
\mathcal A_{n,k,4}(Z)\cap\bigcap_{I\in\mathcal F}D_I\ne\varnothing
\quad\Longleftrightarrow\quad
\exists\,T\subset[n],\ |T|=k,\ T\cap I\ne\varnothing\text{ for every }I\in\mathcal F.
\]

This follows from the sign-definite Cauchy–Binet expansion of each physical bracket. For necessity, any nonzero source Plücker basis meets every support. For sufficiency, the coordinate $k$-plane indexed by $T$ gives a witness. The underlying positivity lemma is established literature; the full deduction is in [the obstruction route](../work/obstruction-route.md).

More than $k$ pairwise disjoint supports therefore have no common zero in the amplituhedron. In particular, the higher-genus curve constructed from $4k-1$ disjoint supports in the supplied Koefler–Pavlov–Sinn paper is disjoint from the positive region. This establishes the suggested disjointness statement for that construction. Membership in a particular formal definition of the “residual arrangement” is a separate issue.

## Rank-three boundary reduction

The [rank-three theorem](eight-point-rank-three-theorem.md) completes the earlier [corank-one checkpoint](corank-one-reduction.md), [facet reduction](rank-three-reduction.md), and [closure checkpoint](rank-three-closure.md). Each of the three $(3,8)$ facet types has one full-dimensional source phase:

| Support | Source description | Current result |
| --- | --- | --- |
| $1234$ | Exterior block $5678$ of rank at most two | Full positive geometry through H-family and interval induction |
| $1245$ | Loop 3 and cyclic minor $\Delta_{678}=0$ | Full positive geometry under an invertible seven-row map |
| $1256$ | Parallel adjacent pairs $34$ and $78$ | Full positive geometry; all ten first boundaries and their recursion established |

The short-gap and [balanced-facet theorems](../work/rank-three-balanced-theorem.md) cover twelve physical facets. The completed H₂–H₄ proofs and [endpoint inheritance](../work/interval-endpoint-inheritance.md) now prove the eight consecutive-four facets as well. The [assembly argument](../work/rank-three-assembly.md) applies facet extension to all twenty and proves the full all-positive $(3,8)$ theorem.

The [exact facet catalog](../work/rank-three-facet-catalog.md) enumerates all 26,799 rank-three positroids on eight labels and identifies these maximal phases and their image dimensions. The [core catalog](../work/rank-three-core-catalog.md) records the 302 loop-free descendants of the balanced phase, including the twenty-one nine-dimensional images in eight marked-symmetry classes. These are source and image descriptions, not a substitute for recursive boundary proofs.

The [adjacent-row collision calculation](../work/rank-two-collision.md) proves that the lower seven-point canonical form tends to the normalized positive-Grassmannian form without a collision pole. Combined with the single-cofactor limit in [the rank-three interval reduction](../work/rank-three-interval.md), it settles vertical pole control of the consecutive-facet candidate.

The U parallel-pair families are now fully proved. The [closure catalog](../work/rank-three-closure-catalog.md) records all 87 marked source classes, representing 290 cells, with normality and full positive geometry established throughout the noncollapsed recursion. Geometric models handle most classes; the final two use the [exact depth certificate](../work/rank-three-two-line-cm.md), covering all 70 standard affine charts across the two images. Every nonempty chart has dimension seven and a length-five free resolution, proving Cohen–Macaulayness and then normality via $R_1$. These are source-class counts, not distinct target-face counts.

The recursive ingredients include the [three-block theorem](../work/rank-three-block-image.md), the [disjoint-product theorem](../work/disjoint-product-theorem.md) for every rank-two positroid on a cyclic block of three through six labels with a complementary positive line, and the [four-block theorem](../work/rank-three-four-block.md). The [Lam–Brion criterion](../work/corank-one-depth.md) also proves normality when the exact image Schubert class is multiplicity-free. A class with larger coefficients merely lies outside that criterion.

The H₁ five-label incidence region is now a full positive geometry. The [shared-endpoint theorem](../work/shared-endpoint-product.md) proves its two nonloop horizontal pairs. The [vertical-boundary analysis](../work/rank-three-height-boundary.md) provides all 131 symbolic base-height cones and the complete 135-cell birational-section catalog. The [fiber-one gluing proof](../work/fiber-one-gluing.md) then establishes endpoint and cyclic vertical families by base-face induction, with unit residues and explicit compactification control. All fourteen first-boundary pairs are covered. The shorter-interval cyclic class omitted in an earlier batch is included in this proof; its correction remains recorded.

The [endpoint-height theorem](../work/endpoint-height-gluing.md) now completes H₂, H₃, and H₄. Its geometric inputs handle non-small incidence maps and contracted divisors, and its boundary closures retain inherited loops. Exact source residue Jacobians give unit normalization. H₂ and H₄ use completed full-parent image-normality lists; H₃ uses a proved loop/coloop-4/selected-section classification of actual boundary sources. The optional broader image 7597 is not a required boundary case, so its standalone normality is not assumed.

The [H catalog](../work/rank-three-h-catalog.md) separates the complete boundary requirements from this stronger open image-normality question. [Exact depth certificates](../work/endpoint-height-cm.md) cover ten new complex models through all 350 affine-chart records, directly or by verified source-coordinate symmetries. The endpoint-inheritance theorem supplies every shorter-q mixed and wrapping horizontal pair as an actual recursive boundary, then the ascending q-induction completes the interval theorem.

The U and H proofs are independent of the consecutive-facet theorem they supply. Their unit horizontal residue comparison is recorded in the endpoint-inheritance note, and the ambient extension consequently has the full closed recursion required by the original axioms.

The [explicit rank-three form theorem](../work/rank-three-form.md) subsequently identifies the canonical twelve-form with the ten-term parity residue sum. A universal affine-hyperplane residue identity cancels fifteen internal poles, and exact factorization puts all remaining poles on physical divisors. The short-gap and balanced residues each come from one source facet; the consecutive residue is the bridge extension of the proved six-term seven-point form. The [collision calculation](../work/rank-three-collision-candidate.md) therefore proves the unit adjacent-row limit of the actual canonical form. It removes the collision and fixed-form identification gaps in the next $(4,9)$ interval construction.

## Incidence and rationality

For a nonnegative source plane $V$, a physical support $I$, and $L_I=\operatorname{span}\{Z_i:i\in I\}$, sign variation gives

\[
\dim(VZ\cap L_I)=\dim(V\cap\mathbb R^I)
=\min_{T\text{ a basis of }V}|T\cap I|.
\]

Thus simultaneous incidence-rank conditions have an exact finite feasibility criterion: there must be a $k$-subset meeting each support in at least its required rank. This treats singular loci of individual physical divisors as well as their ordinary vanishing equations. See [the singular boundary route](../work/singular-boundary.md).

Every such inverse image is a union of entire positroid cells. Its positive image has Zariski closure with unirational irreducible components, because each component is the closure of a rational image of a rational positroid variety. This statement concerns the closure of the physically reached locus; it does not cover every complex intersection component. The full finite-union proof is in [the transfer route](../work/m2-transfer.md).

The second batch extends the rank formula to every cyclic interval $J$ of size $q\leq k+4$:

\[
\dim(VZ\cap\operatorname{span}Z_J)
=\max\{q-4,\dim(V\cap\mathbb R^J)\}.
\]

This controls the nested three-plane and five-plane incidences arising from consecutive physical supports, including their singular ranks. The complete proof is in [cyclic interval incidence](../work/interval-incidence.md).

## A boundary invisible to physical zero patterns

For $(k,n)=(2,7)$, the intersection $D_{1234}\cap D_{2345}$ has two six-dimensional components. One is

\[
S=\operatorname{Gr}(2,\operatorname{span}(Z_1,\ldots,Z_5)),
\qquad
S_{\geq0}\simeq\operatorname{Gr}_{\geq0}(2,5).
\]

Its five-dimensional contact with the other component is the genuine cyclic boundary $\Delta_{15}=0$ of this positive Grassmannian. Nevertheless, generic positive points on the contact and in the interior of $S_{\geq0}$ have exactly the same physical zero set $\{1234,1245,2345\}$.

This proves that full intersections of the original physical divisors do not exhaust the recursive boundary varieties. Component selection introduces new boundary equations. The example does not obstruct positive geometry: its additional boundary is itself a familiar Schubert geometry.

The [rank-two experiment](../work/rank-two-experiment.md) includes the complete geometric argument and reproducible exact-arithmetic code. It enumerates 1,611 source positroid cells and certifies every image dimension. The 932 physical-zero signatures are explicitly not a face count. Because all positive corank-one external matrices are equivalent, these image dimensions hold for every positive $Z$ in this family.

The [affine configuration model](../work/affine-configuration.md) makes the example concrete: the two components are a coincidence of two labeled planar points and a four-point collinearity. Their contact adds a collinearity equation that is not one of the original physical equations.

## Form reduction

The explicit rational BCFW candidates are sums of wedges of $d\log$ functions. A local uniformizer calculation proves that they have at most simple divisorial poles, including on smooth birational models, and that their complete iterated residues are integers. It does not force those integers to be $\pm1$, cancel all unwanted poles, or prove nonzero residues on every actual boundary. See [the boundary route](../work/boundary-route.md).

The [positroid pole-center theorem](../work/positroid-pole-center.md) now proves a stronger source statement: every polar valuation of a positroid canonical form is centered on a positroid subvariety. For a birational amplituhedron projection to a normal image, no new poles can arise over complex indeterminacy. Its target poles are precisely dimension-preserving source-facet images, with birational residue matching and coefficient one. This controls poles; the target's closed real boundary pairs still require their own positive-geometry proofs.

Top-level uniqueness follows from $K_{\operatorname{Gr}(k,k+4)}=-(k+4)H$. Each physical Schubert divisor is normal and also has no regular top forms, so first-boundary uniqueness is available as well. More generally, the top residue map identifies

\[
H^0(X,\omega_X(D))\simeq H^0(D,\omega_D)
\]

for the reduced actual boundary $D$. This reduces top-form existence to gluing the prescribed facet forms as a section of the boundary dualizing sheaf. Singular compatibility and the recursive existence problem remain. The derivation, established families $k=1$ and $n=k+4$, and a necessary caution about counting actual facets are in [the basic reduction](../work/base-reduction.md).

The second batch proves that every irreducible component of an intersection of two physical divisors is rational, normal, and has rational singularities. A common auxiliary basis makes both divisors positroid varieties. When their four-planes overlap in dimension three, the intersection splits into two Schubert components; their common codimension-three locus is also Schubert. Thus prescribed-form uniqueness now holds on every actual codimension-two boundary variety. See [two divisor geometry](../work/two-divisor-geometry.md).

The [three-divisor theorem](../work/three-divisor-geometry.md) now proves normality and vanishing of regular top forms for every reduced irreducible component of three four-label incidence divisors, for every $k\geq3$ and every positive external matrix in arbitrary corank. Independent-witness strata give the irreducible complete-intersection case; overlap and common-core configurations use auxiliary positroids or Schubert linkage and explicit contact regularity. The proof does not assert rational singularities for the linked residuals. Nor does it replace a smaller hidden recursive boundary by a component of the original physical intersection.

There is also a successful local existence calculation. On the chart

\[
Y=\begin{pmatrix}1&0&a&b&c&d\\0&1&e&f&g&h\end{pmatrix},
\]

the explicit six-term candidate has double residue along $ch-dg=0$, then $h=0$, equal, up to the common orientation, to

\[
\frac{da\wedge db\wedge dc\wedge de\wedge df\wedge dg}
{a\,g\,(af-be)(bg-cf)}.
\]

This is exactly the canonical form of the component $S_{\geq0}$ above; its pole at $g=0$ detects the hidden recursive boundary. The determinant expression and exact symbolic calculation are retained in [the corank-one route](../work/corank-one-route.md). This verifies one recursive branch, not all branches of the candidate.

## Regularization and image structure

The [noninterval calculation](../work/noninterval-incidence.md) proves that a five-plane incidence rank can change inside one positive source positroid cell, for every $k\geq2$ and $n\geq k+5$. Thus the interval formula cannot be extended merely by dropping its interval hypothesis.

In the concrete $(2,7)$ separated-support intersection, the raw set $B(\mathbb R)\cap\mathcal A$ contains a four-dimensional appendage outside its closed positive-Grassmannian region. The [parent-pair calculation](../work/boundary-regularization.md) proves that the genuine recursive boundary region is the regularized positive Grassmannian; the appendage is not part of that pair. A nonface complex component can therefore meet the positive region. The rule of deleting every nonface intersection component, used as an assumption in the earlier conditional Hodge reduction, fails in this example.

For arbitrary corank-one projection, the new [completed-graph theorem](../work/corank-one-normality-route.md) proves that the full graph is normal with rational singularities and has projective-linear fibers. Every image satisfies $R_1$, including along divisors missed by the original affine projection domain. Fiber vertices give a finite cover by birational descendant images; irreducibility shows that one such descendant has the whole complex image. Thus all these image varieties are rational, strengthening the previous stable-rationality result. These covering charts can have different dimensions and are not automatically the recursively prescribed boundary pairs.

The [positive-twist theorem](../work/twist-fiber-rigidity.md) now proves constant fiber dimension on every positive positroid cell for every k with $n=k+5$, extending the earlier rank-three polygon proof. The annihilator of each cyclic-interval column span has a selected left-twist basis; positivity of the twist makes any intersection dimension a fixed matroid rank. Relative closed-parent fibers along positive descendant cells are covered as well. The exact rank-four example illustrates the formula without sampled matrices.

Together with $R_1$, closed-ball source topology, and compact convex fibers, this extends the [Vietoris–Begle interior and boundary argument](../work/rank-three-u-closure.md) to every corank-one tree rank. Every closed positroid image has its open-cell image as its actual interior. For birational projections, the recursively regularized first boundaries are precisely noncollapsed source-facet images. The stronger boundary rule is not asserted for positive-dimensional generic fibers, nor is a global disjoint target stratification asserted.

The completed-graph note also proves $H^0(W,\omega_W)=0$ for every normal positive-dimensional corank-one positroid image. Formal fiber-layer vanishing and Leray give this without requiring image rational singularities. Consequently normality of the image closures along noncollapsed source-facet chains is sufficient for full positive geometry of a birational image in every corank-one tree rank. Since $R_1$ is already known, the remaining algebraic condition is $S_2$.

The new [separated-facet source theorem](../work/corank-one-separated-facet.md) identifies every nonconsecutive physical facet for $n=k+5$. If the two exterior cyclic gaps have sizes g,h, their unique full source phase has ranks at most $g-1,h-1$, dimension $4k-1$, and a birational projection. Positivity fixes the parity of the gap count in every exterior basis; basis exchange forces the two gap ranks to add to $k-1$. The two other possible corank-one allocations have lower-dimensional images. A one-label gap deletes a loop and gives a minimal-row positroid divisor, proving that entire facet family positive in every rank.

The [normality investigation](../work/projected-image-normality.md) gives explicit counterexamples to inferring global image normality from a normal affine-linear source, or even from a smooth proper source with reduced projective-space fibers. The stronger [projected-Veronese example](../work/linear-incidence-normality.md) also has a globally prime homogeneous linear-incidence ideal. These shortcuts remain invalid. A new complete-intersection criterion proves normality and rational singularities when the source is cut out by the expected number of nonbasis Plücker hyperplanes; general sources require further structure.

The [cyclic block-product theorem](block-product-theorem.md) now gives another full family in arbitrary corank: k cyclic rank-one blocks of at most five labels each have positive-geometry images for generic positive data, with every closed face and unit residue. The [exact product-fiber theorem](../work/product-block-fiber.md) proves that this size bound is sharp for birationality and describes the larger-block positive fibers as products of convex polytopes. Their nonbirational recursion remains separate.

## Facet extension

The [extension theorem](../work/facet-extension.md) proves that, for tree amplituhedra, full positive geometry of every actual oriented facet pair is sufficient for the full ambient statement. Normal Schubert facets and generic transversality of their pair intersections provide the local setting. The oriented boundary-of-boundary identity, together with signed canonical-form additivity, balances the further residues. An explicit local logarithmic construction glues the forms in $\omega_D$, and $H^0(X,K_X)=H^1(X,K_X)=0$ supplies the unique lift.

The hypothesis requires the full facet recursion and the induced orientations. It does not infer positivity from unoriented regions or from a top-level residue formula alone.

## Higher rank frontier

The [new frontier report](higher-rank-progress.md) records three uniform advances beyond the completed $(3,8)$ case. First, the [separated-phase theorem](../work/separated-phase-sign.md) classifies every full allocation for arbitrary n,k. With exterior gap sizes g,h, the ranks r,s satisfy $r+s=k-1$, and the image is a full facet exactly when $g\geq r+1$ and $h\geq s+1$. Its generic fiber dimension is $r(g-r-1)+s(h-s-1)$. A selected $k+5$-row source proves fullness for every positive external matrix.

The [closed contact theorem](../work/rank-three-larger-n-phase.md) recovers the phase allocation through upper sign variation and places intersections of different full phase closures inside the singular physical locus, of codimension three in the divisor. This rules out full-dimensional phase overlap. It does not prove recursive gluing; an explicit [opposite-cube example](../work/codimension-three-gluing-obstruction.md) shows why contact codimension alone is insufficient.

The [nine-point mixed-phase example](../work/rank-three-eight-row-cover-obstruction.md) rules out another shortcut: its entire positive fiber retains all nine labels, so it has no lift in the proposed cover by balanced eight-row sources. The two fiber endpoints occur on core-minor boundaries. Thus the selected-row fullness argument does not also prove coverage by the completed small-row cases.

An [exact replacement at nine points](../work/rank-three-nine-point-mixed.md) now gives a closed three-section cover with disjoint dense interiors: loop 7, the core rank condition $r(C_{2345})\leq2$, and loop 9. The generic positive fiber is a completely described affine interval. Source forms and collapsed-endpoint residues have coefficient one. The middle section and the full mixed phase are now positive geometries for generic positive data.

The [nine-point middle-tile theorem](nine-point-middle-theorem.md) now proves its complete positive geometry for generic positive data. The [finite recursion](../work/nine-mixed-middle-recursion.md) contains 10,437 birational source descendants: 10,271 have loops and 166 are genuinely nine-point loop-free sources. The [complete normality classification](../work/nine-middle-generic-normality.md) covers all 166 with the required top-form vanishing; the parallel-block theorem supplies their actual interior smoothness. Upward noncollapsed-facet induction closes every required pair. The generic scope is kept distinct from the all-positive scope of individual intrinsic models. The [mixed-phase theorem](nine-point-mixed-phase-theorem.md) then completes their union by an explicit height induction, with sixteen first pairs and full unit recursion. Other allocations on the physical divisor and the full nine-point amplituhedron remain separate.

Second, the [disjoint-block theorem](../work/separated-descendant-normality.md) proves normality and rational singularities of every corank-one image whose source is defined by rank bounds on disjoint coordinate blocks. A common-line incidence and explicit Bott inequalities prove coordinate-ring surjectivity and higher direct-image vanishing. The number of blocks is unrestricted. The [two-chain extension](../work/separated-quiver-extension.md) handles two disjoint nested chains at arbitrary length and supplies new thirteen- and twelve-dimensional rank-four descendants. A simplex-product class also has its full recursive positive geometry. Arbitrary crossing conditions remain unresolved.

The new [laminar theorem](../work/laminar-shadow-normality.md) allows arbitrary nesting and branching, through a mixed Bott inequality that telescopes along the rank tree. The [dual theorem](../work/dual-laminar-image.md) treats laminar lower bounds on supported intersections by an extension lemma and a fixed-hyperplane torus product. Both prove normality and rational singularities of the complete corank-one image. The [local rank-four boundary search](../work/rank-four-separated-boundary.md) initially left sixteen second-level sources outside these classes. All sixteen are now normal by the triple-intersection and Schubert-linkage arguments, so all 63 second-level images are settled. The [new third-level search](../work/rank-four-third-boundary.md) adds 244 sources: 179 have normality proofs and 65 remain unmatched in 19 complex models. Its completed-depth field remains two, and all original targets are preserved. The newest matches are eight [flag-section images](../work/rank-four-third-normality.md) and one [normal four-divisor arrangement](../work/four-divisor-geometry.md).

Third, the [higher-corank construction](../work/higher-corank-fiber.md) proves that a fixed positive positroid cell can have one-dimensional fibers and nearby singleton fibers for every positive external matrix at $n=k+6$, for every $k\geq2$. This is an actual fixed-target curve, not only a tangent-rank drop. Its positroid-restricted affine fiber is nonconvex, and an explicit missing-target perturbation proves that an open source-cell point maps to the boundary of its closed image. Thus both fiber rigidity and the open-image/interior equality fail beyond corank one. The rank-two instance is compatible with the established positive-geometry theorem, so this obstruction concerns the method rather than the universal proposition.

The [arbitrary-corank birational theorem](../work/higher-corank-birational.md) supplies a replacement: for a complex-birational source map to a normal target, every actual regularized divisorial boundary is the image of one noncollapsed source facet, with unit residue. Full recursive positivity follows under explicit descendant normality, smooth-interior, and top-form-vanishing conditions. Positive singular-locus coverage and rational singularities are sufficient for the latter checks. This argument does not require cellwise fiber rigidity or preservation of the entire open-cell image as interior.

The [generic-shadow theorem](../work/generic-shadow-normality.md) now proves normality and rational singularities for generic kernels of arbitrary dimension whenever its universal shadow has those properties. It identifies the entire generic scheme fiber with the actual image closure and excludes extra components. Concrete classes include Dynkin laminar sources, the stated bounded-defect laminar class, and every dual-laminar source. Finite source lists share a nonempty real Zariski-open external-data set, exactly the kind of quantifier required by the original proposition. This is not an all-positive claim.

Additional nine-point normality comes from explicit incidence geometry and generic proper intersections, rather than from extending the sufficient shadow classes by assertion. The [Schubert linear-section lemma](../work/schubert-section-vanishing.md) proves top-form vanishing on the new normal Cohen–Macaulay models. A [fixed-subspace section criterion](../work/fixed-subspace-section.md) gives generic normality after checking the fixed base explicitly; its linkage calculation gives top-form vanishing through three further hyperplane cuts in a uniform Grassmannian residual family. A failed [degree-zero Bott shortcut](../work/nine-middle-bott.md) is retained separately; the affected seven-dimensional product image is instead settled by its [generic geometric section](../work/nine-middle-product-section.md).

The [parallel-block theorem](../work/nine-middle-fiber-admissibility.md) makes the smooth-interior condition automatic for normal birational descendants with a consecutive rank-one block of c+1 labels in corank c. A one-sign kernel relation fixes the block direction and makes complex fibers affine linear whenever the block is nonzero; zero-block positive fibers are singletons. The acyclic-fiber argument then excludes singular positive-interior points. Applied to the nine-point middle tile, it removes separate real-admissibility checks throughout its finite recursion.

The [three-small-support rank-four theorem](../work/rank-four-height-recursion.md) has two completed extensions. Allowing [one three-label support](../work/rank-four-three-block-recursion.md) gives the full closed recursion through dimension eight, including $(3,2,2)$. The [uniform pair-support theorem](../work/uniform-pair-height.md) treats k−1 disjoint singleton or pair supports in every rank with $n=k+5$. Its dimension is p+4 for $p\leq6$ pairs, and all $2p+9$ first boundaries have unit complete recursion. The six-pair complex rank-drop locus is resolved and its exceptional image excluded from the positive region. Larger thirteen-dimensional rank-four height families remain open.

## Current obstruction

The recent $m=2$ proof removes residual strata and uses a recursive Hodge criterion, with unirational face varieties and rational singularities. Its target positroid stratification does not transfer directly to the separated-pair equations for $m=4$. The version-locked author source is retained and its metadata corrected in the input record.

For higher rank, the main unresolved requirement is positive geometry of the actual oriented facet pairs, with a boundary description closed under taking their Euclidean boundaries. The hidden-boundary example rules out closure using only the original physical vanishing sets. The noninterval rank counterexample also prevents a universal basis-only description. The extension theorem removes a separate ambient-form existence obligation once those facet questions are settled.

Corank-one positive fibers are convex polytopes, yet coverage by images of loop-containing source cells fails even near a smooth physical facet. The [consecutive-four construction](../work/consecutive-facet.md) gives a dense chart over a positive three-simplex with fiber $\mathcal A_{n-1,k-1,4}$ and positive quotient data. Its full compactification is now proved for $(2,7)$ in [the closure argument](../work/consecutive-facet-closure.md). A rank-three counterexample still prevents unqualified extension of the source-coordinate reduction through higher-rank singular incidence.

For rank two, the previously open larger-$n$ gluing is now proved in [the strict gluing theorem](../work/rank-two-gluing.md), using [the real-interior lemma](../work/interval-union-interior.md) at singular as well as smooth contacts. The generic restriction excludes coincident horizontal boundary varieties from different phases. Resolving exceptional positive rank-two data would be stronger than the specified proposition and is not the current priority.

## Next investigation

Continue toward the higher-rank part of the universal proposition; do not rerun unchanged lower-rank proofs as a substitute for new progress.

1. Extend the completed nine-point mixed-phase theorem to the other rank allocations and prove their actual recursive boundary gluing. The middle tile and all sixteen mixed-phase first pairs are now complete for generic positive data.
2. Extend the uniform pair-support and one-triple height recursions to the larger $(4,9)$ families. The parent form, collision limit, and vertical-pole control are already proved.
3. Resolve the rank-four third boundary layer: 65 twelve-dimensional sources in 19 complex models remain unmatched. The entire previous thirteen-dimensional layer is now normal, and the new three-divisor theorem is available in every external corank.
4. Extend the generic-shadow method and the parallel-block criterion to further source families. The universal proposition remains unresolved; optional model 7597 is separate and is not a gap in the completed $(3,8)$ theorem.

Keep the general proof route open: a uniform description of these boundary varieties, together with a compatible dualizing section or the residual-deletion criterion, could avoid an exhaustive enumeration. The next batch should develop that description rather than rerun the unchanged catalog or recheck the established partial lemmas.
