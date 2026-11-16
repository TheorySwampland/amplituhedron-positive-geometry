# Higher rank frontier

Date: 2026-11-15. **Current derivations; independent review pending. No novelty or priority claim is made.** The [all-positive eight-point rank-three theorem](eight-point-rank-three-theorem.md) remains the strongest newly completed parameter case. The results below extend structural control beyond it, while the universal proposition remains open.

## Separated phase

For a physical support $I=\{1,2,p,p+1\}$ with nonempty exterior gaps G,H of lengths g,h, every full phase comes from a positroid source

$$
\operatorname{rank}C_G\leq r,\qquad
\operatorname{rank}C_H\leq s,\qquad r+s=k-1.
$$

The [uniform phase theorem](../work/separated-phase-sign.md) proves, for every positive external matrix and arbitrary n,k, that this phase has full physical-facet dimension exactly when

$$
\max(0,k-h)\leq r\leq\min(k-1,g-1).
$$

Its generic source fiber dimension is $r(g-r-1)+s(h-s-1)$. In the corank-one case $n=k+5$ there is exactly one full phase and its projection is birational. Longer configurations can have several full phases.

Target bracket signs recover the allocation. The [closed contact theorem](../work/rank-three-larger-n-phase.md) further places every intersection of two different full phase closures in the singular physical locus $\dim(Y\cap L_I)\geq2$, of codimension three inside the physical divisor. This proves genuine separation of the generic phases. It does not supply their recursive positive geometry or an automatic gluing theorem; the [opposite-cube example](../work/codimension-three-gluing-obstruction.md) shows why codimension-three contact alone is insufficient.

An [exact nine-point counterexample](../work/rank-three-eight-row-cover-obstruction.md) also rules out covering every larger rank-three mixed phase by balanced eight-row pieces. Its entire positive fiber retains all nine source columns; the endpoints occur when core minors vanish before any gap coefficient reaches zero. The selected-row proof of fullness above remains valid, but does not yield a cover.

At nine points, an [exact three-section decomposition](../work/rank-three-nine-point-mixed.md) replaces that failed cover for gaps $34$ and $789$. The positive fibers are intervals, and fixed sections at loop 7, $r(C_{2345})\leq2$, and loop 9 cover the closed mixed phase with disjoint dense interiors. Their source residues have unit normalization.

The [middle-tile theorem](nine-point-middle-theorem.md) now completes this tile and its entire closed recursion for generic positive data. The [classification](../work/nine-middle-generic-normality.md) proves normality and top-form vanishing for all 166 genuinely nine-point loop-free sources, on one common generic positive-data set. Together with 10,271 proved loop-containing images and the uniform parallel-block interior theorem, noncollapsed-facet induction closes all 10,437 birational descendants. The [full mixed-phase theorem](nine-point-mixed-phase-theorem.md) now completes their union by an explicit closed height induction. Its sixteen first pairs consist of two split endpoints, nine tetrahedra, two internal-repeat pairs, and three smaller full-height families. The other full allocation deletes the two-label gap and is an established minimal-row positroid geometry. Their [exact contact](../work/nine-phase-contact.md) is an eight-dimensional positroid pair, and their union has smooth actual interior. Their recursive boundary gluing remains open.

## Image normality

The [disjoint-block theorem](../work/separated-descendant-normality.md) proves normality and rational singularities for the image of a source defined by arbitrary rank bounds on disjoint coordinate blocks, under every corank-one projection with full-support kernel. There is no bound on the number of blocks or on the generic fiber dimension.

The proof uses a common-line incidence over a product of Grassmannians. Explicit Bott inequalities show that its geometric complex has no negative terms and has the ambient coordinate ring as its only degree-zero term. This proves the required coordinate-ring surjectivity and higher direct-image vanishing. A frame-bundle argument and a product with the coordinate torus transfer the result to each fixed full-support kernel.

This provides a uniform class of normal descendants, including new sources in the separated $(4,9)$ facet. For direct sums of cyclic simplex positroids whose full source-face recursion retains a disjoint-block presentation, it also closes the complete positive-geometry proof. The [two-chain theorem](../work/separated-quiver-extension.md) additionally proves normality and rational singularities for two disjoint nested chains of coordinate-rank bounds, at arbitrary chain length. Its applications include new thirteen- and twelve-dimensional $(4,9)$ descendants. General crossing constraints are still outside the current mechanism, so normality of every required higher-rank descendant is not claimed.

The new [laminar theorem](../work/laminar-shadow-normality.md) now removes the two-chain restriction: arbitrary nesting and branching are allowed when every two constrained coordinate blocks are disjoint or nested. A mixed Bott inequality makes the cohomological degree bound telescope through the whole rank tree. It proves normality and rational singularities of the complete corank-one images, including rank degenerations.

The [dual laminar theorem](../work/dual-laminar-image.md) supplies the corresponding result for lower bounds on supported intersections. Its proof uses a one-dimensional extension lemma and an explicit coordinate-torus product over full-support hyperplanes.

The [local separated-facet analysis](../work/rank-four-separated-boundary.md) initially found sixteen sources outside the laminar classes at its second boundary level. All sixteen are now normal: six complex models are irreducible triple complete intersections, and two are residual components linked to Schubert components. Thus all eleven first sources and all sixty-three second sources have normal images. The [new third-level analysis](../work/rank-four-third-boundary.md) adds 244 sources: 179 are normal by current proofs and 65 remain unmatched in 19 complex models. Normality is complete through depth two, not through the full recursion. The frozen earlier targets and their intrinsic nonlaminar witnesses remain preserved.

The [image-structure investigation](../work/uniform-image-structure.md) identifies the general universal image with an upper Chow–Lam incidence locus and proves a finite relative-syzygy criterion for descent. It also gives explicit reasons why known positroid, matrix-orbit, and quiver normality results cannot be applied without checking their variety-identification hypotheses.

## Three divisor theorem

The [uniform three-divisor theorem](../work/three-divisor-geometry.md) proves that every reduced irreducible component of three four-label incidence divisors is normal and has no regular top forms, for every $k\geq3$ and every positive external matrix, in arbitrary corank. The four-label supports need not even be physical adjacent pairs for the complex statement.

The proof separates four subspace configurations. Independent-witness dimension estimates and conormal calculations give normal irreducible complete intersections in the large-span case. Three-plane overlaps reduce to auxiliary positroid intersections. Common-two-plane and six-span triangle cases have a Schubert component and a residual component; reduced complete-intersection linkage supplies Cohen–Macaulayness, and explicit contact geometry supplies codimension-one regularity. A component-dualizing argument proves top-form vanishing without an unproved rational-singularity claim.

A [four-divisor arrangement theorem](../work/four-divisor-geometry.md) additionally proves that $D_{1256}\cap D_{1289}\cap D_{2345}\cap D_{5678}$ is an irreducible normal complete intersection for every $k\geq4$, with canonical bundle $\mathcal O(-k)$. Exact witness-plane classification and transversality certificates close one further rank-four model. Two [flag-Schubert sections](../work/rank-four-third-normality.md) close eight more source cells. These results do not claim the same statement for arbitrary four-divisor intersections.

The theorem applies when the actual boundary ambient is one of these components. It does not identify a smaller hidden boundary inside a retained larger component, or specify the recursively regularized real region.

## Generic kernel theorem

The [generic-shadow theorem](../work/generic-shadow-normality.md) now works in arbitrary external corank. A normal universal shadow with rational singularities gives normal quotient images with rational singularities on a nonempty Zariski-open kernel set. Its proof includes geometric integrality, correct scheme fibers, and equality with the actual image closure.

It applies to direct laminar rank systems with a Dynkin inclusion tree, to laminar systems satisfying the stated total-defect bound, and to all dual-laminar supported-intersection systems. A finite source family has one common nonempty real Zariski-open external-data set. This matches the original proposition's generic quantifier; these new matches are not asserted for every positive external matrix.

The nine-point classification also uses direct incidence proofs beyond these classes. A [three-/four-/four-plane model](../work/nine-middle-center-two.md) gives intrinsic normality; [Schubert-section vanishing](../work/schubert-section-vanishing.md) supplies its top-form condition. The last seven-dimensional product model is settled by a [generic transverse intersection](../work/nine-middle-product-section.md). Its earlier [Bott calculation](../work/nine-middle-bott.md) retains an extra degree-zero summand: that sufficient shortcut failed, although the geometric argument proves the needed image result. The final [center-one](../work/nine-middle-center-one.md) and [two-triple](../work/nine-middle-two-triples.md) cases close the list. The general [fixed-subspace section criterion](../work/fixed-subspace-section.md) extracts a reusable normality mechanism and a uniform linkage cohomology bound from these calculations.

## Higher corank obstruction

The [exact fiber construction](../work/higher-corank-fiber.md) disproves extension of the corank-one fiber-rigidity theorem to $n=k+6$, already for k=2 and, after adjoining coloops, for every $k\geq2$.

For every positive external matrix, one fixed positive positroid cell has a positive one-dimensional fiber at some points and singleton fibers at nearby points. The construction gives an actual fixed-target rational curve, rather than merely a tangent-rank calculation. Its positroid-restricted fiber is nonconvex in affine lift coordinates. An explicit transverse target perturbation also proves that an open source-cell point can map to the Euclidean boundary of its closed image. Both fiber rigidity and the corank-one equality between open-cell image and actual interior therefore fail in this higher-corank setting.

This is an obstruction to the proof route, not to positive geometry of the full amplituhedron. The k=2 instance lies in a family for which the exploration has already proved the requested positive-geometry statement.

The [new birational transfer theorem](../work/higher-corank-birational.md) supplies a replacement in arbitrary corank. For a complex-birational positroid projection to a normal target, its actual regularized divisorial boundaries are exactly the images of noncollapsed source facets, and their residues have coefficient one. Full recursive positive geometry follows under explicit descendant hypotheses: normality, smooth actual interior, and vanishing of regular reflexive top forms. Positive singular-locus coverage by noncollapsed facet images and rational singularities are concrete sufficient conditions for the last two checks. Fiber rigidity and equality between open-cell image and target interior are unnecessary in this theorem.

The [parallel-block admissibility theorem](../work/nine-middle-fiber-admissibility.md) resolves the real-interior condition for another uniform class. In corank c, a consecutive rank-one block of c+1 labels has a strictly one-sign kernel relation. At a nonzero block, that relation forces every complex lift into a fixed rank-one affine update, making all source-minor equations linear. Zero-block positive fibers are singletons. Every normal birational descendant consequently has smooth actual positive interior. This applies throughout the now-completed nine-point middle recursion, where image normality and top-form vanishing have also been established.

## Cyclic block product

The [block-product theorem](block-product-theorem.md) proves full positive geometry for generic positive data whenever the source is a direct sum of k cyclic rank-one blocks, each with at most five labels. It works in arbitrary corank and includes the entire product-of-simplices face recursion. A saturated-interval recovery argument supplies the closed real geometry; the generic dual-laminar theorem supplies normality and top-form vanishing for all descendants.

The [larger-block fiber calculation](../work/product-block-fiber.md) proves the exact fiber dimension $\sum_i\max(0,b_i-5)$, showing that the size-five bound is sharp for birationality. For arbitrary block sizes, every closed positive fiber is a product of convex polytopes, and the complex image is smooth near the entire positive region. The nonbirational boundary and gluing problem remains open for those larger blocks.

## Explicit form

The [ten-term twelve-form theorem](../work/rank-three-form.md) now identifies the parity candidate with the canonical form of the proved $(3,8)$ amplituhedron. Fifteen universal internal-pole cancellations, twenty exact physical denominator factorizations, and unit physical source residues establish the identification. The [collision certificate](../work/rank-three-collision-candidate.md) then proves its transverse adjacent-row limit is the canonical form of $\operatorname{Gr}_{\geq0}(3,7)$ with coefficient one. The other nine terms vanish after the collision Jacobian.

## Next requirement

The next consecutive case $(4,9)$ has the now-proved $(3,8)$ amplituhedron as its dense lower fiber. The [rank-four reduction](../work/rank-four-consecutive.md) identifies all twenty horizontal and four vertical first boundary pairs of its consecutive facet, and proves normality of their horizontal complex ambients. Two explicit rank-two height families have positive seven-row quotient data. The disjoint-four-plane family has its own proved eight vertical and fourteen horizontal first-boundary classification. The parent's collision and noncoordinate vertical-pole obligations are now settled by the explicit form theorem. Complete recursion for the new nonloop pairs remains open.

The completed height family has expanded in two directions. [Three rank-four supports with at most one three-label block](../work/rank-four-three-block-recursion.md) give full positive geometries through dimension eight, including the mixed $(3,2,2)$ case. The [uniform pair-support theorem](../work/uniform-pair-height.md) applies in every rank with $n=k+5$: k−1 disjoint cyclic supports of size one or two give positive geometries of dimension p+4, where p counts the paired supports and $p\leq6$. It includes the six-pair complex rank-drop case and the entire $2p+9$ first-boundary recursion. These theorems do not cover the larger thirteen-dimensional rank-four families.

The remaining tasks are closed positive geometry of the full separated phases and next-rank height families, crossing image-normality cases, recursive gluing of their real boundary regions, and verification of the new birational criterion for useful higher-corank families. These reductions do not establish the universal proposition.
