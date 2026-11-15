# Height boundary image class

Research date: 2026-11-15. Status: exact class computation, independent review pending. Of the thirty-one connected normality targets in the initial H₁ descendant catalog, twenty-four have multiplicity-free Schubert classes. These include all thirteen eight-dimensional targets and eleven of the eighteen seven-dimensional targets. Seven seven-dimensional targets remain outside Brion's multiplicity-free criterion.

## Frozen input and formula

The input consists of the thirty-one `connected_normality_target` records from [height-boundary-catalog.json](rank-three/height-boundary-catalog.json), with marked core

$$
(1,2,3,4,5,D=678)
$$

and root core masks $1047543$ and $1047039$. The [script](height-boundary-class.py) freezes every core mask, full eight-label source basis mask, affine window, and source dimension. Later changes to the catalog's unresolved-target list do not change this computation.

These core masks must be interpreted with this marking. An equal numeric six-label mask in the balanced U catalog has a different expansion to eight labels and need not have the same image class.

The method is the exact affine Stanley and Schur truncation calculation recorded in [corank-one-class.md](corank-one-class.md): normalize by $v(i)=f(i)-3$, expand $\widetilde F_v$ in the Schur basis, and retain $c_{\mu+(1,1,1)}$ for $\mu\subseteq(4,4,4)$. The projections are birational, so no degree division is needed. The earlier normalization checks were reused rather than rerun. The formula is [Lam, *Amplituhedron cells and Stanley symmetric functions*, Theorem 4.2](https://arxiv.org/html/1408.5531v2).

## Exact grouped result

Write $\sigma_{31}=\sigma_{(3,1)}$, and similarly for the other partitions.

| Dimension | Image class | Core mask |
| --- | --- | --- |
| 8 | $\sigma_{22}$ | 227839, 1046711 |
| 8 | $\sigma_{31}$ | 522367, 1014259, 1041334 |
| 8 | $\sigma_{31}+\sigma_{22}$ | 523255, 850415, 850919, 1040894 |
| 8 | $\sigma_{31}+\sigma_{22}+\sigma_{211}$ | 971263, 971767, 1047020, 1047520 |
| 7 | $\sigma_{41}+\sigma_{32}$ | 64487, 517046 |
| 7 | $\sigma_{32}$ | 227455, 227827, 522295, 1013939 |
| 7 | $\sigma_{41}+\sigma_{32}+\sigma_{311}$ | 446591, 522348, 938483, 967606, 1014240 |
| 7 | $\sigma_{41}+2\sigma_{32}+\sigma_{311}+\sigma_{221}$ | 447351, 523232, 840175, 840679, 850412, 967166, 1040876 |

The first seven rows satisfy the multiplicity-free hypothesis of [Brion, *Multiplicity-free subvarieties of flag varieties*, Theorem 1](https://arxiv.org/abs/math/0211028). In particular their irreducible image varieties are normal and Cohen–Macaulay. This applies throughout the all-nonzero-kernel locus: in corank one, diagonal source changes preserve the positroid variety and identify all these images up to an invertible target map. Every positive $8\times7$ matrix lies in that locus.

The coefficient two in the last row prevents this particular criterion from applying. It does not demonstrate nonnormality or any failure of positive geometry. Full closed-region recursion and residue identification remain separate obligations even for the twenty-four normal images.

## Reproduction

The complete Schur expansions and output classes are retained in [height-boundary-class.json](rank-three/height-boundary-class.json). From the repository root, run

```sh
uv run --no-project sage -python research/tree-amplituhedron-positive-geometry/work/height-boundary-class.py
```

The calculation uses exact SageMath arithmetic and the frozen source windows, with no sampled external matrix or numerical rank calculation.
