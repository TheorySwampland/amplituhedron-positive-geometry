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

The next batch replaces that failed cover for gaps $34$ and $789$ with an [exact three-section decomposition](../work/rank-three-nine-point-mixed.md). The positive fibers are intervals, and fixed sections at loop 7, $r(C_{2345})\leq2$, and loop 9 cover the closed mixed phase with disjoint dense interiors. Their source residues have unit normalization. The middle section's complete closed boundary recursion is still required.

## Image normality

The [disjoint-block theorem](../work/separated-descendant-normality.md) proves normality and rational singularities for the image of a source defined by arbitrary rank bounds on disjoint coordinate blocks, under every corank-one projection with full-support kernel. There is no bound on the number of blocks or on the generic fiber dimension.

The proof uses a common-line incidence over a product of Grassmannians. Explicit Bott inequalities show that its geometric complex has no negative terms and has the ambient coordinate ring as its only degree-zero term. This proves the required coordinate-ring surjectivity and higher direct-image vanishing. A frame-bundle argument and a product with the coordinate torus transfer the result to each fixed full-support kernel.

This provides a uniform class of normal descendants, including new sources in the separated $(4,9)$ facet. For direct sums of cyclic simplex positroids whose full source-face recursion retains a disjoint-block presentation, it also closes the complete positive-geometry proof. The [two-chain theorem](../work/separated-quiver-extension.md) additionally proves normality and rational singularities for two disjoint nested chains of coordinate-rank bounds, at arbitrary chain length. Its applications include new thirteen- and twelve-dimensional $(4,9)$ descendants. General crossing constraints are still outside the current mechanism, so normality of every required higher-rank descendant is not claimed.

The new [laminar theorem](../work/laminar-shadow-normality.md) now removes the two-chain restriction: arbitrary nesting and branching are allowed when every two constrained coordinate blocks are disjoint or nested. A mixed Bott inequality makes the cohomological degree bound telescope through the whole rank tree. It proves normality and rational singularities of the complete corank-one images, including rank degenerations.

The [dual laminar theorem](../work/dual-laminar-image.md) supplies the corresponding result for lower bounds on supported intersections. Its proof uses a one-dimensional extension lemma and an explicit coordinate-torus product over full-support hyperplanes.

The [local separated-facet analysis](../work/rank-four-separated-boundary.md) identifies the first genuine limit of this mechanism. All eleven first source facets of the balanced $(4,9)$ source have birational normal images. Of sixty-three next-level sources, forty-seven have normal images by the current structural theorems. Sixteen sources, representing eight complex models, remain unmatched. Exact circuit witnesses rule out both direct and dual laminar presentations for all sixteen. These are open normality cases, not evidence of nonnormality.

The [image-structure investigation](../work/uniform-image-structure.md) identifies the general universal image with an upper Chow–Lam incidence locus and proves a finite relative-syzygy criterion for descent. It also gives explicit reasons why known positroid, matrix-orbit, and quiver normality results cannot be applied without checking their variety-identification hypotheses.

## Higher corank obstruction

The [exact fiber construction](../work/higher-corank-fiber.md) disproves extension of the corank-one fiber-rigidity theorem to $n=k+6$, already for k=2 and, after adjoining coloops, for every $k\geq2$.

For every positive external matrix, one fixed positive positroid cell has a positive one-dimensional fiber at some points and singleton fibers at nearby points. The construction gives an actual fixed-target rational curve, rather than merely a tangent-rank calculation. Its positroid-restricted fiber is nonconvex in affine lift coordinates. An explicit transverse target perturbation also proves that an open source-cell point can map to the Euclidean boundary of its closed image. Both fiber rigidity and the corank-one equality between open-cell image and actual interior therefore fail in this higher-corank setting.

This is an obstruction to the proof route, not to positive geometry of the full amplituhedron. The k=2 instance lies in a family for which the exploration has already proved the requested positive-geometry statement.

The [new birational transfer theorem](../work/higher-corank-birational.md) supplies a replacement in arbitrary corank. For a complex-birational positroid projection to a normal target, its actual regularized divisorial boundaries are exactly the images of noncollapsed source facets, and their residues have coefficient one. Full recursive positive geometry follows under explicit descendant hypotheses: normality, smooth actual interior, and vanishing of regular reflexive top forms. Positive singular-locus coverage by noncollapsed facet images and rational singularities are concrete sufficient conditions for the last two checks. Fiber rigidity and equality between open-cell image and target interior are unnecessary in this theorem.

## Explicit form

The [ten-term twelve-form theorem](../work/rank-three-form.md) now identifies the parity candidate with the canonical form of the proved $(3,8)$ amplituhedron. Fifteen universal internal-pole cancellations, twenty exact physical denominator factorizations, and unit physical source residues establish the identification. The [collision certificate](../work/rank-three-collision-candidate.md) then proves its transverse adjacent-row limit is the canonical form of $\operatorname{Gr}_{\geq0}(3,7)$ with coefficient one. The other nine terms vanish after the collision Jacobian.

## Next requirement

The next consecutive case $(4,9)$ has the now-proved $(3,8)$ amplituhedron as its dense lower fiber. The [rank-four reduction](../work/rank-four-consecutive.md) identifies all twenty horizontal and four vertical first boundary pairs of its consecutive facet, and proves normality of their horizontal complex ambients. Two explicit rank-two height families have positive seven-row quotient data. The disjoint-four-plane family has its own proved eight vertical and fourteen horizontal first-boundary classification. The parent's collision and noncoordinate vertical-pole obligations are now settled by the explicit form theorem. Complete recursion for the new nonloop pairs remains open.

One lower height family is now completely proved: [three disjoint supports of size one or two](../work/rank-four-height-recursion.md) give rank-four positive geometries of dimension four through seven, for every positive external matrix. Their entire boundary recursion closes through smaller support families, invertible loop images, and laminar product images. The theorem does not cover the larger thirteen-dimensional families.

The remaining tasks are closed positive geometry of the full separated phases and next-rank height families, crossing image-normality cases, recursive gluing of their real boundary regions, and verification of the new birational criterion for useful higher-corank families. These reductions do not establish the universal proposition.
