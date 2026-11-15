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

## Image normality

The [disjoint-block theorem](../work/separated-descendant-normality.md) proves normality and rational singularities for the image of a source defined by arbitrary rank bounds on disjoint coordinate blocks, under every corank-one projection with full-support kernel. There is no bound on the number of blocks or on the generic fiber dimension.

The proof uses a common-line incidence over a product of Grassmannians. Explicit Bott inequalities show that its geometric complex has no negative terms and has the ambient coordinate ring as its only degree-zero term. This proves the required coordinate-ring surjectivity and higher direct-image vanishing. A frame-bundle argument and a product with the coordinate torus transfer the result to each fixed full-support kernel.

This provides a uniform class of normal descendants, including new sources in the separated $(4,9)$ facet. For direct sums of cyclic simplex positroids whose full source-face recursion retains a disjoint-block presentation, it also closes the complete positive-geometry proof. The [two-chain theorem](../work/separated-quiver-extension.md) additionally proves normality and rational singularities for two disjoint nested chains of coordinate-rank bounds, at arbitrary chain length. Its applications include new thirteen- and twelve-dimensional $(4,9)$ descendants. General crossing constraints are still outside the current mechanism, so normality of every required higher-rank descendant is not claimed.

The [image-structure investigation](../work/uniform-image-structure.md) identifies the general universal image with an upper Chow–Lam incidence locus and proves a finite relative-syzygy criterion for descent. It also gives explicit reasons why known positroid, matrix-orbit, and quiver normality results cannot be applied without checking their variety-identification hypotheses.

## Higher corank obstruction

The [exact fiber construction](../work/higher-corank-fiber.md) disproves extension of the corank-one fiber-rigidity theorem to $n=k+6$, already for k=2 and, after adjoining coloops, for every $k\geq2$.

For every positive external matrix, one fixed positive positroid cell has a positive one-dimensional fiber at some points and singleton fibers at nearby points. The construction gives an actual fixed-target rational curve, rather than merely a tangent-rank calculation. Its positroid-restricted fiber is nonconvex in affine lift coordinates. An explicit transverse target perturbation also proves that an open source-cell point can map to the Euclidean boundary of its closed image. Both fiber rigidity and the corank-one equality between open-cell image and actual interior therefore fail in this higher-corank setting.

This is an obstruction to the proof route, not to positive geometry of the full amplituhedron. The k=2 instance lies in a family for which the exploration has already proved the requested positive-geometry statement.

## Next requirement

The next consecutive case $(4,9)$ has the now-proved $(3,8)$ amplituhedron as its dense lower fiber. The [rank-four reduction](../work/rank-four-consecutive.md) identifies all twenty horizontal and four vertical first boundary pairs of its consecutive facet, and proves normality of their horizontal complex ambients. Two explicit rank-two height families have positive seven-row quotient data. The disjoint-four-plane family has its own proved eight vertical and fourteen horizontal first-boundary classification. Complete recursion for the new nonloop pairs and the parent's rank-three collision limit remain open.

The remaining tasks are closed positive geometry of the full separated phases and next-rank height families, recursive gluing of their real boundary regions, and a replacement for fiber rigidity in higher corank. The new phase classification and image-normality class reduce these requirements but do not establish the universal proposition.
