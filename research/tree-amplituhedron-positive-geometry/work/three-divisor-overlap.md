# Triple incidence with a three-plane overlap

Date: 2026-11-15. Status: current deduction, independent review pending. Every reduced irreducible component in the configuration below is a normal rational-singularity variety. The statement does not assert that the whole three-equation scheme is reduced or pure dimensional.

## Statement

Let $E$ have dimension $k+4$, with $k\geq2$. Let $A,B,C\subset E$ be four-planes and suppose $\dim(A\cap B)=3$. Put

$$
U=A\cap B,\qquad S=A+B,
\qquad \dim U=3,\quad\dim S=5.
$$

For $D_T=\{Y\in\operatorname{Gr}(k,E):Y\cap T\ne0\}$, every reduced irreducible component of

$$
D_A\cap D_B\cap D_C
\tag{1}
$$

is, in a suitable auxiliary basis, a positroid variety. In particular each component is normal, has rational singularities, is rational, and has no regular top forms when its dimension is positive.

The auxiliary basis may differ between components. Its nonnegative locus is not asserted to be the actual amplituhedron boundary region.

## Proof

The [two-divisor decomposition](two-divisor-geometry.md) gives the reduced support

$$
D_A\cap D_B=R\cup T,
$$

$$
R=\{Y:Y\cap U\ne0\},\qquad
T=\{Y:\dim(Y\cap S)\geq2\}.
\tag{2}
$$

Both are Schubert varieties. Consequently the support of (1) is

$$
(R\cap D_C)\cup(T\cap D_C).
\tag{3}
$$

Any two fixed vector subspaces admit a common basis in which each is a consecutive coordinate block: place the first exclusive subspace, their intersection, and the second exclusive subspace successively, followed by the remaining ambient directions. A zero-dimensional intersection simply makes the two blocks adjacent.

Apply this first to U and C. In that basis, R and $D_C$ are cyclic-interval rank varieties, hence positroid varieties in the same auxiliary order. The standard Grassmannian Frobenius splitting compatibly splits both, so their intersection is reduced and each irreducible component is a positroid variety. This is the same compatible-splitting input used in the two-divisor theorem.

Apply it separately to S and C. The condition $\dim(Y\cap S)\geq2$ is likewise one cyclic-interval rank bound. Thus every component of $T\cap D_C$ is a positroid variety in this second order.

Every irreducible component of the union (3) is one of the components just described. Normality and rational singularities follow from the positroid theorem. Each is rational, and rational singularities identify its reflexive top forms with top forms on a smooth rational resolution. Their global sections vanish in positive dimension.

This proves the component statement. It does not require the two auxiliary bases to agree.

## Actual boundary scope

If a positroid image of dimension $4k-3$ lies in a component of (1) of that same dimension, it equals that component and inherits all these complex conclusions.

The dimension qualification is essential. A third incidence divisor can contain one of the codimension-two components in (2). A smaller recursive boundary image inside that retained component is not identified merely by its three physical zero equations. Such a hidden boundary needs its own equation or source-image argument, as in the earlier regularization example.

The [uniform irreducibility criterion](three-divisor-irreducibility.md) covers a different arrangement range, with all pairwise intersections at most two. The present lemma handles the three-plane-overlap case without asserting a universal classification of all triple intersections.
