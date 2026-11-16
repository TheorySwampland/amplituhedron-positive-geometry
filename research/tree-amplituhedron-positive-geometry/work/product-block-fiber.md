# Fiber of a cyclic block product

Date: 2026-11-15. Status: current derivation, independent review pending. This note describes closed positive fibers for arbitrary block sizes and proves that the size-five bound in the birational product theorem is sharp. A full positive-geometry theorem for arbitrary block sizes is not asserted here.

## Exact fiber

Partition the cyclic labels into k nonempty consecutive blocks $B_i$ of sizes $b_i$. The source is the direct sum of k rank-one blocks,

$$
\Pi=\prod_{i=1}^k\mathbb P^{b_i-1},\qquad
\Pi_{\geq0}=\prod_{i=1}^k\Delta^{b_i-1}.
$$

Let Z be any strictly positive $n\times(k+4)$ external matrix and let Y belong to the compact positive image. For each block define the vector space

$$
K_i(Y)=\{v\in\mathbb C^{B_i}:vZ\in Y\}.
\tag{1}
$$

Then

$$
\dim K_i(Y)=\max(1,b_i-4).
\tag{2}
$$

For $b_i\leq k+4$, the block external map is injective. The cyclic-interval incidence formula gives

$$
\dim(Y\cap L_{B_i})
=\max\{b_i-4,\dim(V\cap\mathbb R^{B_i})\}
=\max(b_i-4,1),
$$

because every source point has a nonzero independent direction on each block. For $b_i\geq k+4$, the block external map is surjective and its preimage of Y has dimension $b_i-(k+4)+k=b_i-4$. These calculations agree at equality. Thus (2) holds on the entire compact positive image, including all coordinate faces.

The entire positive fiber is exactly

$$
\prod_{i=1}^k\mathbb P\bigl(K_i(Y)\cap\mathbb R_{\geq0}^{B_i}\bigr).
\tag{3}
$$

Indeed a tuple on the right defines a nonnegative source plane with independent block directions, since the supports are disjoint and each vector is nonzero. Its image is contained in Y and still has rank k by positivity of Z, so its image equals Y. Conversely every positive lift has exactly those supported rows. Normalizing each row by the sum of its coordinates identifies (3) with a product of compact convex polytopes.

If Y has a lift in the positive open source cell, every factor in (3) meets the strictly positive orthant. Its affine dimension is then $\dim K_i(Y)-1$. Consequently the positive fiber dimension over every open-cell image point is

$$
f=\sum_i\max(0,b_i-5).
\tag{4}
$$

The ordinary complex fiber is the open subset of $\prod_i\mathbb P(K_i(Y))$ on which the projected block lines are independent. It is nonempty because Y has a positive lift. Thus its complex dimension is also (4). Formula (2), rather than an extrapolation from generic data, supplies the constant projective completion on every positive target.

## Sharp birational bound

The image dimension is

$$
\dim X=\sum_i(b_i-1)-f
=\sum_i\min(b_i-1,4).
\tag{5}
$$

To justify using the positive calculation for the complex generic dimension, choose a point of the positive open source outside the algebraic exceptional locus for generic fiber dimension. Such a point exists because the positive cell is Zariski dense. Equation (4) computes its complex fiber dimension exactly.

In particular the map is birational if and only if every $b_i\leq5$. Sufficiency, including positive uniqueness and generic image normality, is the [short-block product theorem](parallel-block-cover.md#full-generic-positive-geometry-of-the-short-block-product). Necessity also has an immediate local interpretation: a block with $b_i\geq6$ has at least two independent supported coefficient vectors mapping into the fixed Y. Perturbing its strictly positive coefficient vector within that space preserves positivity and target rank, giving a nonconstant positive family in the same fiber.

## Smooth complex image near the positive region

Let X be the reduced complex image closure. For each i, the map of bundles

$$
\mathcal O_X^{B_i}\longrightarrow(E/\mathcal S_Y)|_X
$$

has kernel (1). Its kernel dimension cannot be smaller anywhere on X than $\max(1,b_i-4)$: the dimension bound $b_i-4$ follows from the rank-four quotient, and the bound one follows from the supported-line incidence satisfied by the dense source image and hence by its closure. At every positive Y equality holds by (2). There is therefore a Zariski-open neighborhood U of the whole positive image on which all these kernels are vector bundles of the ranks in (2).

Over U form the product projective bundle

$$
\mathcal I_U=\prod_{i,U}\mathbb P_U(K_i).
$$

Its points are supported source lines whose external images lie in Y. The locus where those images are independent is nonempty and open, and is exactly the ordinary graph of the source projection. Since U and the bundle are integral, that locus is dense; hence $\mathcal I_U$ is the reduced graph closure over U.

At every positive source point the projection to the target is defined and its graph is locally isomorphic to the smooth source product. Thus $\mathcal I_U$ is smooth at a point over each positive Y. A projective bundle is locally a product with a smooth projective space, so regularity there implies regularity of X at Y. Therefore X is smooth along its entire compact positive image, for every strictly positive Z, regardless of block sizes. This conclusion is local near the real positive region and does not prove global image normality for every Z.

## Continuation route

The [generic dual-laminar theorem](generic-shadow-normality.md) already supplies global normality and rational singularities for this product source and every coordinate face on a common generic external-data set. Equations (2)–(3) add an exact closed fiber description and smoothness near the positive region. These facts are stronger than generic fiber counting, but they do not by themselves identify every regularized boundary pair when (4) is positive.

A promising next step is to classify boundary regions by shrinking one active block to a facet of its four-dimensional quotient cyclic polytope, while retaining all other block constraints. One must prove the exact closed boundary and unit residue statements, including possible coincident target closures. The existing short-block theorem settles the birational terminal cases. Neither the product of convex fibers nor a finite cover by those terminal images is used here as an automatic positive-geometry gluing theorem.
