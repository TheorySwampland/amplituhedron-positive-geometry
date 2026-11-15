# Corank one image class computation

Research date: 2026-11-15. Status: exact computation and convention check, independent review pending. This note computes the Schubert classes of the twenty-one rank-three image orbits marked as remaining normality targets at checkpoint `dcbcfe9` of [the closure catalog](rank-three-closure-catalog.md). Eight classes are multiplicity-free; thirteen contain a coefficient two or three. The resulting normality theorem is recorded in [corank-one-depth.md](corank-one-depth.md).

## Formula and convention

For a bounded affine permutation $f$ of type $(3,8)$, put $v(i)=f(i)-3$. Lam defines $\widetilde F_f=\widetilde F_v$, using cyclically decreasing factorizations of $v$. The positroid class is the image of this symmetric function in $H^*(\operatorname{Gr}(3,8))$. For a generically finite projection to $\operatorname{Gr}(3,7)$, his image-class formula removes one full column of height three from the surviving Schur indices and divides by the projection degree. See [Lam, *Amplituhedron cells and Stanley symmetric functions*, Sections 4.1–4.3 and Theorem 4.2](https://arxiv.org/html/1408.5531v2).

All projections under consideration have degree one by the corank-one linear-fiber argument. Thus if

$$
\widetilde F_f=\sum_\lambda c_\lambda s_\lambda,
$$

then

$$
[Y_f]=\sum_{\mu\subseteq(4,4,4)}
c_{(\mu_1+1,\mu_2+1,\mu_3+1)}\,\sigma_\mu.
\tag{1}
$$

The computation uses SageMath 10.9's exact affine Stanley implementation and conversion from the monomial basis to the Schur basis over $\mathbb Q$. The source dimension is seven or eight, so the affine length is respectively eight or seven and the target codimension is five or four. Every output term has the required codimension.

Four controls fix the possible convention ambiguities:

* The cyclically decreasing word $s_2s_1$ gives $s_{(2)}$.
* Lam's Example 4.5, $f=[4,3,6,5,8,7,10,9]$ at $(k,n,m)=(2,8,4)$, gives degree two after removing two height-two columns.
* The balanced rank-three facet $[5,6,4,7,9,10,8,11]$ gives $\sigma_{(1)}$.
* U-face representative 18401 gives $\sigma_{(2)}+\sigma_{(1,1)}$, the class of its known two-divisor intersection.

These controls address indexing and truncation; they do not re-enumerate the source catalog.

## Exact class table

In the table, a partition written as $41$, for example, means $\sigma_{(4,1)}$. IDs are the original rank-three source IDs retained by the core and closure catalogs.

| ID | Dimension | Image class | Multiplicity-free |
| --- | --- | --- | --- |
| 10806 | 7 | $2(41)+2(32)+(311)+(221)$ | No |
| 11373 | 7 | $(41)+2(32)+(311)+(221)$ | No |
| 12515 | 7 | $(41)+(32)+(311)$ | Yes |
| 19065 | 7 | $(41)+(32)$ | Yes |
| 19073 | 7 | $2(41)+2(32)+(311)$ | No |
| 21012 | 7 | $(41)+2(32)+(311)+(221)$ | No |
| 21026 | 7 | $(41)+2(32)+(311)+(221)$ | No |
| 23094 | 7 | $2(41)+3(32)+2(311)+2(221)$ | No |
| 23104 | 7 | $2(41)+2(32)+(311)+(221)$ | No |
| 10780 | 8 | $(4)+2(31)+(22)+(211)$ | No |
| 11349 | 8 | $(31)+(22)+(211)$ | Yes |
| 18413 | 8 | $(31)+(22)$ | Yes |
| 18427 | 8 | $(31)+(22)$ | Yes |
| 18683 | 8 | $2(31)+2(22)+2(211)$ | No |
| 19055 | 8 | $(4)+(31)$ | Yes |
| 19061 | 8 | $(31)$ | Yes |
| 19071 | 8 | $2(31)$ | No |
| 21002 | 8 | $(4)+3(31)+2(22)+2(211)$ | No |
| 21008 | 8 | $(31)+(22)+(211)$ | Yes |
| 21018 | 8 | $(4)+2(31)+(22)+(211)$ | No |
| 23092 | 8 | $2(31)+(22)+(211)$ | No |

The eight multiplicity-free orbits contain thirty-two source cells under the marked symmetry group. Their IDs are

$$
12515,\ 19065,\ 11349,\ 18413,\ 18427,\ 19055,\ 19061,\ 21008.
$$

Brion's [*Multiplicity-free subvarieties of flag varieties*, Theorem 1](https://arxiv.org/abs/math/0211028), supplies normality and Cohen–Macaulayness for an irreducible subvariety whose Schubert class is multiplicity-free. Applying that theorem to these eight image classes is therefore available. The thirteen other classes do not meet its hypothesis; this failure is not evidence of nonnormality.

Lam states (1) on a generic external-matrix locus. In corank one, any two quotient maps whose kernel vectors have all entries nonzero differ by an invertible diagonal source map and an invertible target map. Every positroid variety is invariant under source diagonal scaling. Consequently the resulting image varieties are target-linearly isomorphic throughout that kernel locus, and the computed class is unchanged there. Every positive $8\times7$ matrix belongs to this locus.

## Reproduction

The complete affine windows, full Schur expansions, truncated classes, and orbit counts are in [corank-one-class.json](rank-three/corank-one-class.json). Run

```sh
uv run --no-project sage -python research/tree-amplituhedron-positive-geometry/work/corank-one-class.py
```

from the repository root. The [script](corank-one-class.py) fixes the twenty-one checkpoint IDs and reads their source data from the core and full closure catalogs. Updating their normality status in the live catalog therefore does not remove them from the reproduced class calculation. It does not use numerical external data, floating-point arithmetic, or sampled Jacobian ranks.
