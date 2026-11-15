# Endpoint height image class

Research date: 2026-11-15. Status: exact computation, independent review pending. Six of the seventeen remaining H₂/H₃/H₄ complex image models have multiplicity-free Schubert classes. They cover fifty-six of the eighty-seven source cells represented by this frozen target list. Eleven models remain outside this particular normality criterion.

## Scope

The input is the full-parent birational-descendant normality list `broader_parent_normality_target` in [h-catalog.json](rank-three/h-catalog.json), frozen on 2026-11-15. It includes models 7591 and 7597, which are absent from the narrower fifteen-model list for the chosen sections. Model 11442 is already covered by an ambient normality result and is not recomputed.

The [script](endpoint-height-class.py) freezes all seventeen representative IDs, full source basis masks, affine windows, dimensions, and complex-model member IDs. Later changes to the catalog's unresolved list do not change the input. No earlier normalization check is rerun.

The method is the previously established [corank-one Schubert class computation](corank-one-class.md). For $v(i)=f(i)-3$, compute the affine Stanley function and its exact Schur expansion, then retain the coefficients indexed by $\mu+(1,1,1)$ for $\mu\subseteq(4,4,4)$. The corank-one projections in this list are birational, so these coefficients are directly the image class. This uses [Lam, *Amplituhedron cells and Stanley symmetric functions*, Theorem 4.2](https://arxiv.org/html/1408.5531v2).

## Exact result

Write $\sigma_{31}=\sigma_{(3,1)}$, and similarly for the other partitions.

| Representative ID | Dimension | Image class | Multiplicity-free |
| --- | --- | --- | --- |
| 6048 | 9 | $\sigma_3+\sigma_{21}$ | Yes |
| 6408 | 8 | $\sigma_4+\sigma_{31}+\sigma_{22}$ | Yes |
| 6433 | 9 | $\sigma_3+\sigma_{21}$ | Yes |
| 6794 | 8 | $\sigma_4+2\sigma_{31}+2\sigma_{22}+\sigma_{211}$ | No |
| 6903 | 9 | $\sigma_3+\sigma_{21}$ | Yes |
| 7488 | 9 | $\sigma_3+2\sigma_{21}+\sigma_{111}$ | No |
| 7591 | 9 | $2\sigma_3+3\sigma_{21}+\sigma_{111}$ | No |
| 7592 | 9 | $\sigma_3+3\sigma_{21}+\sigma_{111}$ | No |
| 7594 | 8 | $\sigma_4+3\sigma_{31}+2\sigma_{22}+\sigma_{211}$ | No |
| 7597 | 8 | $\sigma_4+4\sigma_{31}+3\sigma_{22}+3\sigma_{211}$ | No |
| 7600 | 8 | $\sigma_{31}+2\sigma_{22}+\sigma_{211}$ | No |
| 7604 | 7 | $\sigma_{41}+2\sigma_{32}+\sigma_{311}$ | No |
| 7610 | 8 | $\sigma_4+2\sigma_{31}$ | No |
| 11445 | 9 | $\sigma_3+\sigma_{21}$ | Yes |
| 11910 | 9 | $\sigma_3+2\sigma_{21}+\sigma_{111}$ | No |
| 11922 | 8 | $\sigma_4+2\sigma_{31}+\sigma_{22}+\sigma_{211}$ | No |
| 15201 | 9 | $\sigma_3$ | Yes |

The six multiplicity-free representatives are

$$
6048,\quad6408,\quad6433,\quad6903,\quad11445,\quad15201.
$$

[Brion, *Multiplicity-free subvarieties of flag varieties*, Theorem 1](https://arxiv.org/abs/math/0211028), therefore gives normality and Cohen–Macaulayness of these six irreducible image varieties. Their fifty-six catalog members have the same complex image models. The statement holds for every positive external matrix: in corank one all quotient maps with an all-nonzero kernel vector are identified by diagonal source changes, which preserve positroid varieties, and invertible target changes.

The other eleven representatives do not satisfy the multiplicity-free hypothesis. A coefficient greater than one does not establish nonnormality. These computations concern complex image varieties; closed positive-region recursion and the unit residue condition still require their own argument.

## Reproduction

The [data file](rank-three/endpoint-height-class.json) contains the full Schur expansions, truncated classes, and all frozen source identifiers. From the repository root, run

```sh
uv run --no-project sage -python research/tree-amplituhedron-positive-geometry/work/endpoint-height-class.py
```

All arithmetic is exact. No numerical external matrix or sampled rank calculation enters the class computation.
