# Endpoint-height image depth certificate

Status: ten complete new exact certificates and one explicitly unresolved optional model, checkpointed 2026-11-15; independent review pending. This note concerns the eleven non-multiplicity-free image models in the frozen full-parent H2/H3/H4 descendant list. It does not rerun the earlier two-line certificates. The sharper [H3 positive-boundary coverage argument](endpoint-height-gluing.md#h3-boundary-coverage-and-theorem) proves that the remaining model 7597 is not required for the endpoint-height positive-geometry induction. No worker process from this batch remains running.

## Input

The authoritative source is [the frozen endpoint-height class record](rank-three/endpoint-height-class.json), with geometric membership supplied by [the H catalog](rank-three/h-catalog.json). Every selected source is an actual positroid in the displayed eight-label order, and its quotient map to its image in $\operatorname{Gr}(3,7)$ is birational. Thus source and image dimensions agree.

The bit at position $i$ of each mask is one precisely when the $i$th lexicographically ordered triple in $\binom{[8]}3$ is a basis. No six-direction core mask is used.

| Source ID | Image dimension | Full source basis mask |
| --- | ---: | --- |
| 6794 | 8 | `0xfff0ffb9ff700` |
| 7488 | 9 | `0xfff0fffdfff80` |
| 7591 | 9 | `0xfffeffdfffbc0` |
| 7592 | 9 | `0x7dfe7ffefffc0` |
| 7594 | 8 | `0x7dfe7fceff9c0` |
| 7597 | 8 | `0xdf7edfdfbfbc0` |
| 7600 | 8 | `0x1c7e1ffe3ffc0` |
| 7604 | 7 | `0x1c7e1fc63f8c0` |
| 7610 | 8 | `0x7dfe03fe07fc0` |
| 11910 | 9 | `0xfbecfbdff7bde` |
| 11922 | 8 | `0xfbecfbde03bde` |

IDs 7591 and 7597 are needed for the full parent scope, beyond the narrower selected-section scope. The six multiplicity-free models already handled in [the class argument](endpoint-height-class.md) are excluded from this computation.

## Exact affine model

Let $\Pi\subset\operatorname{Gr}(3,8)$ be one of these sources. Normalize the kernel to $K_0=\langle(1,\ldots,1)\rangle$ and take

$$
Z_0=\begin{pmatrix}I_7\\-1&-1&-1&-1&-1&-1&-1\end{pmatrix}.
$$

For every pivot triple $J\subset[7]$, use the target matrix $Y$ with $Y_J=I_3$. Its other four columns give twelve independent affine coordinates $y$. Every normalized lift is uniquely

$$
C=(Y\mid0)+u(1,\ldots,1),\qquad u\in\mathbb A^3,
\qquad CZ_0=Y.
$$

In the fifteen-variable rational polynomial ring, set

$$
I_J=\left(\det C_B:B\in\binom{[8]}3\text{ is a source nonbasis}\right),
\qquad
E_J=I_J\cap\mathbb Q[y].
$$

These are the actual source equations, followed by elimination. In particular, the construction does not replace the image by a maximal-minor locus for a matrix of weights.

The positroid nonbasis-ideal theorem identifies the zero scheme of $I_J$ with the open source locus where the target pivot is nonzero. To see the normalization directly, take any row matrix $A$ for a source plane in that locus and replace it by

$$
C=((AZ_0)_J)^{-1}A.
$$

This is independent of the original row basis, is regular on the indicated open set, and is the unique representative whose image pivot equals $I_3$. Conversely, the equations $(CZ_0)_J=I_3$ force $C$ to have full row rank. The scheme-theoretic source theorem therefore applies without a rank saturation. Consequently $I_J$ is either the unit ideal or geometrically prime, and $E_J$ is the geometrically prime ideal of the target image closure in this chart.

The chart closure is the chart intersection of the global image closure. Indeed, intersecting the dense image of the rational-map domain with a nonempty target open set remains dense in that open part of the closure. An empty affine source slice therefore means that the corresponding target chart of the image is empty.

## Computational certificate

The parameterized driver is [endpoint-height-cm.py](endpoint-height-cm.py), and the incremental exact result is [endpoint-height-cm.json](endpoint-height-cm.json). Each model record freezes its full source mask and nonbasis list, expected dimension, model membership, and SHA256 of the input class file at the start of that run.

For a directly computed target chart, the driver performs the following operations. Every one of the 35 standard target charts is covered either by these operations or by the explicit exact transport below.

1. Compute a lexicographic standard basis of $I_J$, with $u_1,u_2,u_3$ before all target variables, using Singular's `slimgb` algorithm.
2. Extract the polynomials free of $u$ to obtain the exact elimination ideal $E_J$.
3. Put $E_J$ in a twelve-variable degree-reverse-lexicographic polynomial ring and determine its dimension.
4. Compute an exact **ungraded** free resolution of $S/E_J$, including the constants introduced by pivot normalization.
5. Record the resolution length and module ranks. A nonempty chart is certified precisely when its dimension is the catalog dimension $d$ and its resolution length is $12-d$.

The Sage call is `E_J.free_resolution(algorithm="heuristic")`. Its Singular implementation is `minres(res(std(module),0))`; “heuristic” selects an exact resolution algorithm and is not a guessed Betti table. The distinction from graded resolutions and its nonhomogeneous behavior are documented in [the earlier exact-method note](rank-three-two-line-cm.md#exact-resolution-calculation) and the [Sage free-resolution documentation](https://doc.sagemath.org/html/en/reference/resolutions/sage/homology/free_resolution.html). The present runs use SageMath 10.9 over $\mathbb Q$.

Every elimination generator is saved before the potentially longer resolution step. The output records live process ID, pivot and stage. Updates merge only the process's own model under a file lock and atomically replace the JSON, permitting simultaneous runs for different models. Restarting the same command skips completed charts and reuses saved elimination generators.

To reproduce a complete certificate from the research-unit directory, use:

```sh
uv run /usr/local/bin/sage -python work/endpoint-height-cm.py --case 7604 7488 6794 7594 7597 7600 7610 11922 7591 7592 11910
```

Use `--output` to choose a fresh result file. The actual batch distributed different models among up to four processes, after observed memory use justified increasing the initial two-process limit. A failed or longer resolution is recorded as not certified, without a nonnormality conclusion.

## Exact chart transport

The script exhaustively enumerates the permutations $\sigma$ of $[8]$ fixing label eight and retains precisely those preserving the source nonbasis set. The verification checks every nonbasis triple. Since a permutation acts bijectively on all 56 triples, inclusion of the finite nonbasis set into itself proves equality, and therefore also equality of the complementary basis set. Thus each recorded permutation is an actual scheme automorphism of $\Pi$, not an assumed symmetry of a numerical sample.

Such a permutation fixes $K_0$ and induces a permutation of the first seven quotient coordinates. It carries the target chart with pivot $J=(j_1,j_2,j_3)$ to the chart with ordered pivot $J'=\operatorname{sort}(\sigma(J))$. Renormalizing the latter pivot to $I_3$ only permutes rows. If

$$
r'(r)=\text{the position of }\sigma(j_r)\text{ in }J',
$$

then the exact affine coordinate isomorphism sends

$$
y_{rc}\longmapsto y_{r'(r),\sigma(c)}.
$$

It carries $I_J$ to $I_{J'}$ after applying the same row permutation to the lift coordinates $u$, and hence carries $E_J$ to $E_{J'}$. Transporting the matrices of an exact free resolution through this polynomial-ring isomorphism gives an exact resolution of the same length and module ranks. Empty charts transport to empty charts as well.

Every transported chart record contains its directly computed representative pivot, the complete eight-label permutation, the row permutation, the twelve-variable permutation, and the transported ideal generators. No transport chain is needed: the script always selects a representative whose certificate was directly computed. Transported generators need not be a standard basis in the target's chosen variable order; they generate the actual prime chart ideal, which is all that the resolution transport requires.

The first direct chart computations were retained when this optimization was enabled, even when a later symmetry description makes them redundant. Thus the final count of directly computed charts can exceed the number of chart orbits. The proof still covers every standard chart individually by an explicit direct or transported certificate.

## Depth implication

Let a nonempty chart have dimension $d$, and put $c=12-d$. Its ideal $E_J$ is prime of height $c$ in the regular ring $S=\mathbb Q[y]$. An exact free resolution of length $c$ proves that $S/E_J$ is perfect: its projective dimension is at most $c$, while its grade is $c$. Thus $S/E_J$ is Cohen–Macaulay.

The rational resolution stays exact after tensoring with $\mathbb C$. The scheme-theoretic source description gives geometric primeness, and the same elimination standard basis remains a standard basis under this field extension. Hence the complex chart has the same dimension and is Cohen–Macaulay. Certifying all 35 standard charts proves global Cohen–Macaulayness, and in particular $S_2$, for the image.

The [corank-one codimension-one theorem](corank-one-normality-route.md#projective-fiber-and-global-rank-bound) supplies $R_1$ for the actual image closure of every positroid with a full-support kernel. Serre's criterion therefore turns each completed global CM certificate into normality. No rational-singularity statement is needed or inferred here.

## Full-support transport

The all-ones kernel does not restrict the external data. For any full-support kernel $K=\langle(\kappa_1,\ldots,\kappa_8)\rangle$, the diagonal matrix $D=\operatorname{diag}(\kappa_1,\ldots,\kappa_8)$ sends $K_0$ to $K$ and preserves $\Pi$ scheme-theoretically. It induces an isomorphism

$$
\mathbb C^8/K_0\longrightarrow\mathbb C^8/K
$$

carrying the two image varieties to each other. Thus the certificate applies to every full-support complex kernel, including the alternating-sign kernel of every positive $8\times7$ external matrix. Similarly, a permutation of the eight source coordinates preserves $K_0$ and transports the certificate to every catalog member of the same unlabeled model class.

## Completion record

The authoritative completion flags are `complete_standard_chart_cover` and `all_charts_cm_certified` in the JSON. The following ten image models have complete Cohen–Macaulay certificates, and hence are normal by the preceding argument.

| Source ID | Dimension | Nonempty chart | Empty chart | Direct certificate | Transported certificate |
| --- | ---: | ---: | ---: | ---: | ---: |
| 6794 | 8 | 34 | 1 | 35 | 0 |
| 7488 | 9 | 34 | 1 | 35 | 0 |
| 7591 | 9 | 33 | 2 | 18 | 17 |
| 7592 | 9 | 33 | 2 | 18 | 17 |
| 7594 | 8 | 30 | 5 | 35 | 0 |
| 7600 | 8 | 28 | 7 | 8 | 27 |
| 7604 | 7 | 23 | 12 | 30 | 5 |
| 7610 | 8 | 25 | 10 | 18 | 17 |
| 11910 | 9 | 33 | 2 | 18 | 17 |
| 11922 | 8 | 30 | 5 | 25 | 10 |

Each nonempty chart has resolution length $12-d$. A direct empty certificate is the elimination ideal $(1)$, with no resolution computation required.

For model 7604, the chart $J=345$ uses the reverse of the usual target-variable order for the exact resolution. The prime ideal is unchanged, and the JSON records the actual `resolution_variable_order`. The driver reproduces this choice with `--reverse-resolution-variables`; `--row-major-resolution-variables` provides another exact variable-order choice. These switches alter the computation strategy, not the polynomial ring or image variety up to the identity on its named coordinates.

Only model 7597 remains incomplete. Its automorphism group has ten chart orbits, of which nine are directly certified. Its partial result covers 31 standard charts: 29 nonempty and two empty, using eleven direct certificates and twenty transported certificates. The four unresolved standard charts are $146,147,246,247$, one orbit represented by $146$. The direct certificate for $345$ is merged into the main model record and also retained under `supplementary_direct_certificate["7597_345"]`.

The original exact resolution of $E_{146}$ remained active for about 28 minutes. Several variable orders and the alternative exact Singular command `minres(nres(module,0))` were tried without returning a resolution before the final batch checkpoint. They are recorded as unfinished computations, not as failures of Cohen–Macaulayness or normality. The sole unresolved prime ideal's ten elimination generators are saved in the main record, with `stage="not_certified_checkpoint"`; all completed certificates are retained. The `--transport-only` option fills the proved symmetry orbits without restarting that calculation. No normality conclusion for 7597 is made.

To resume its remaining calculation with the original exact strategy, run:

```sh
uv run /usr/local/bin/sage -python work/endpoint-height-cm.py --case 7597
```

The saved elimination generators are reused. A different target-variable order can be selected with the flags above. To use `--resolution-algorithm standard` in an independent output file, initialize that file with the same source input or let the driver recompute the elimination; the recorded nonhomogeneous resolution command is then `minres(nres(module,0))`.

## Residual chart simplification

There is an exact additional coordinate simplification for a future attempt on model 7597. Its two parallel blocks are $12$ and $67$, and its three nontrivial rank-two flats are $1238$, $345$, and $5678$. The invertible source column operations

$$
C_2\longmapsto C_2-C_1,\qquad C_7\longmapsto C_7-C_6
$$

preserve the source variety scheme-theoretically. A nonbasis minor involving exactly one member of a parallel block is sent to a linear combination of minors with the same nonbasis status; one involving the whole block changes by the determinant of the block operation. They send $K_0$ to the kernel vector

$$
\kappa=(1,0,1,1,1,1,0,1).
$$

On the target chart $146$, the induced quotient isomorphism preserves the normalized pivot and translates only $y_{12}\mapsto y_{12}-1$ and $y_{37}\mapsto y_{37}-1$. In the corresponding sparse-kernel lift, $C_2=Y_2$ and $C_7=Y_7$. On the open locus where both of these columns are nonzero, the two parallel-block conditions express the intersection of the affine lines $\operatorname{span}(Y_2)-e_1$ and $\operatorname{span}(Y_7)-e_3$ in the lift variable $u$. When either column is zero, its parallel-block condition is automatic and this line description must be replaced by the original rank condition. This is a possible simpler presentation of the remaining chart, not a depth or normality proof for it.
