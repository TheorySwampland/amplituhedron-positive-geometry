# Codimension three contact does not imply recursive gluing

Date: 2026-11-15. Status: elementary current derivation, independent review pending. This is a counterexample to an abstract proof shortcut, not a counterexample to the amplituhedron conjecture.

Let $X=(\mathbb P^1)^3$. In each real projective line let $I_+$ and $I_-$ be the closures of the positive and negative affine rays. Each is a positive interval with endpoints $0,\infty$, and together they cover $\mathbb P^1(\mathbb R)$.

The two product regions

$$
C_+=I_+^3,\qquad C_-=I_-^3
$$

are positive geometries. Their interiors are disjoint, and their closed intersection consists of the eight coordinate vertices $\{0,\infty\}^3$, of codimension three in X.

Nevertheless $C_+\cup C_-$ is not a positive geometry. Its actual boundary on $D=\{x=0\}\simeq(\mathbb P^1)^2$ is

$$
D_{\geq0}=(I_+\times I_+)\cup(I_-\times I_-).
$$

The entire curve $E=\{x=y=0\}\simeq\mathbb P^1$ is an actual recursive boundary of this pair: for every z, arbitrarily small perturbations across $y=0$ pass from one included quadrant to an excluded quadrant. Hence its real boundary pair is

$$
(E,E(\mathbb R))=(\mathbb P^1,\mathbb P^1(\mathbb R)).
$$

This positive-dimensional pair has no Euclidean boundary, so a canonical form would have to be a nonzero regular one-form on $\mathbb P^1$. There is no such form. It therefore fails the positive-geometry axiom independently of orientation choices.

There is also a visible top-form cancellation. Give both open cubes the orientation inherited from $dx\wedge dy\wedge dz$ on the affine chart. The positive and negative intervals have canonical forms $dx/x$ and $-dx/x$, respectively, with these affine orientations. The two cube forms consequently sum to

$$
\frac{dx}{x}\wedge\frac{dy}{y}\wedge\frac{dz}{z}
-\frac{dx}{x}\wedge\frac{dy}{y}\wedge\frac{dz}{z}=0.
$$

Thus disjoint interiors and contact only in codimension three do not guarantee a nonzero sum or complete recursive positive geometry. The [separated-phase contact theorem](rank-three-larger-n-phase.md) removes ordinary phase overlap, but its application still needs the amplituhedron-specific control of repeated boundary varieties and their real boundary regions. No failure of those additional amplituhedron properties is asserted here.
