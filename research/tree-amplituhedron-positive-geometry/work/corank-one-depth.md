# Corank one depth from the Schubert class

Research date: 2026-11-15. Status: exact class calculation and a complete normality deduction for eight previously unresolved rank-three image orbits; independent review pending. This is a sufficient criterion for general corank-one images, not a uniform proof of their normality.

## Result

Eight of the twenty-one normality targets retained in the preceding [U closure catalog](rank-three-closure-catalog.md) have multiplicity-free Schubert classes. Brion's theorem therefore proves that their image varieties are normal and Cohen–Macaulay:

$$
12515,\quad19065,\quad11349,\quad18413,\quad18427,\quad19055,\quad19061,\quad21008.
$$

They represent thirty-two source cells. The deduction holds for every positive $8\times7$ external matrix. The other thirteen targets, representing forty-four cells, have Schubert coefficients greater than one, so this criterion does not settle them.

The computation is retained in [corank-one-class.py](corank-one-class.py), with complete source Schur expansions and target classes in [corank-one-class.json](rank-three/corank-one-class.json). It evaluates the affine Stanley symmetric functions exactly; it does not sample external matrices or infer normality from numerical tangent ranks.

## Class criterion

Let $\Pi_f\subset\operatorname{Gr}(k,n)$ be a positroid variety, and write its Schubert class as

$$
[\Pi_f]=\sum_{\lambda\subseteq(n-k)^k}c_\lambda\,\sigma_\lambda.
$$

For a quotient with one-dimensional kernel, define

$$
\tau_{n-1}[\Pi_f]
=\sum_{\mu\subseteq(n-k-1)^k}c_{\mu+(1^k)}\,\sigma_\mu.
\tag{1}
$$

The source coefficients are obtained from the affine Stanley symmetric function $\widetilde F_f$. Lam's [*Amplituhedron cells and Stanley symmetric functions*, Theorems 4.1 and 4.2](https://arxiv.org/html/1408.5531v2#S4) identify the source class and show that, when (1) is nonzero, the image is dimension preserving and its class for a generic external matrix is $(1/d)\tau_{n-1}[\Pi_f]$, where $d$ is the projection degree.

In corank one a generically finite positroid projection has degree one, by the affine-linear fiber argument in [global-obstruction.md](global-obstruction.md). Thus its image closure $W_f$ satisfies

$$
[W_f]=\tau_{n-1}[\Pi_f].
\tag{2}
$$

In this setting the genericity restriction in the class formula extends to every kernel line with all coordinates nonzero. The diagonal torus preserves $\Pi_f$ and acts transitively on those kernel lines. A diagonal change carrying one kernel line to another induces an isomorphism of the quotient vector spaces, hence an isomorphism of the corresponding Grassmannian image varieties. After choosing target identifications, this is a linear automorphism of the target Grassmannian and preserves its Schubert classes. The all-coordinate-nonzero locus meets Lam's generic open set, so (2) holds throughout that locus. Every positive corank-one external matrix has such a kernel.

Brion's [*Multiplicity-free subvarieties of flag varieties*, Theorem 1](https://arxiv.org/html/math/0211028) states that an irreducible subvariety of a flag variety whose Schubert coefficients are all zero or one is normal and Cohen–Macaulay. It also provides a reduced Cohen–Macaulay Schubert-union degeneration and projective normality in the ambient homogeneous embeddings.

Combining these facts gives the following sufficient criterion.

**Criterion.** If the truncation (1) is nonzero and every nonzero coefficient $c_{\mu+(1^k)}$ equals one, then every full-support-kernel corank-one image $W_f$ is normal and Cohen–Macaulay.

No image-normality assumption enters this criterion. The established [completed-graph theorem](corank-one-normality-route.md) already gives $R_1$ for every such image; Brion's theorem supplies the missing depth and more. Together with the image-uniqueness theorem and [birational frontier theorem](rank-three-u-closure.md), this normality result can be used in recursive positive-geometry proofs once the required child images are known.

## Exact computation

The [computation record](corank-one-class.md) gives the complete twenty-one-row table, affine-permutation normalization, four convention controls, and reproduction command. Its [script](corank-one-class.py) fixes the target IDs from checkpoint `dcbcfe9`, so subsequent normality updates in the closure catalog do not remove cases from the reproduced calculation. The [JSON](rank-three/corank-one-class.json) retains the full source Schur expansion as well as the truncated image class.

## Eight normal image orbits

Partitions in subscripts label Schubert classes in $\operatorname{Gr}(3,7)$. Every displayed coefficient is one.

| Orbit ID | Dimension | Image class | Source cells |
| ---: | ---: | --- | ---: |
| 12515 | 7 | $\sigma_{41}+\sigma_{32}+\sigma_{311}$ | 4 |
| 19065 | 7 | $\sigma_{41}+\sigma_{32}$ | 4 |
| 11349 | 8 | $\sigma_{31}+\sigma_{22}+\sigma_{211}$ | 4 |
| 18413 | 8 | $\sigma_{31}+\sigma_{22}$ | 4 |
| 18427 | 8 | $\sigma_{31}+\sigma_{22}$ | 4 |
| 19055 | 8 | $\sigma_4+\sigma_{31}$ | 4 |
| 19061 | 8 | $\sigma_{31}$ | 4 |
| 21008 | 8 | $\sigma_{31}+\sigma_{22}+\sigma_{211}$ | 4 |

The marked symmetries in the catalog are cyclic permutations and reflections of the external labels. They induce linear changes of the source and target configurations and preserve normality; equivalently, their members have the same recorded target classes. Thus a representative deduction covers every source cell in its orbit.

The two seven-dimensional cases already have proved lower boundary pairs in the preceding catalog, so their full positive geometries follow from the source-to-image induction. For the eight-dimensional cases, normality and the status of all their children are separate entries in that induction. This note supplies normality; the closure catalog records the resulting recursive completion.

## Thirteen cases beyond the criterion

The other seven-dimensional IDs are 10806, 11373, 19073, 21012, 21026, 23094, and 23104. The other eight-dimensional IDs are 10780, 18683, 19071, 21002, 21018, and 23092. Their exact coefficient vectors are in the [class table](corank-one-class.md#exact-class-table).

A coefficient greater than one is not an obstruction to normality or to positive geometry. It only prevents applying this multiplicity-free sufficient criterion. In particular, the coefficient two in the pure class $2\sigma_{31}$ for orbit 19071 is a cycle multiplicity, not the degree of the source projection, which is one. No nonnormality conclusion is drawn for any of these cases.

The remaining directions include explicit local image models, linkage inside complete intersections, or a resolution calculation proving $S_2$ for these actual image components. The [excess-component warning](torus-image-determinant.md) still applies to an unsaturated weight determinant: a class calculation for the genuine image does not remove its extraneous rank-deficient source solutions.
