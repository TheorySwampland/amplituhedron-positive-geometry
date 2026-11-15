# Cohen Macaulay certificate for two residual images

The two remaining two-line image closures, orbit IDs \(19073\) and \(23094\), are Cohen–Macaulay. Combined with the established corank-one \(R_1\) theorem, both are normal for every positive \(8\times7\) external matrix.

This is an exact computer-algebra proof over \(\mathbb Q\), using all 35 standard affine charts of \(\operatorname{Gr}(3,7)\) for each image. It does not infer global depth from a generic chart or from a finite sample of points.

Status: complete computational derivation, 2026-11-15; independent review pending. No rational-singularity conclusion is inferred from the depth calculation.

## Source model

Both representatives have parallel classes
\[
\{1\},\ \{2\},\ \{3,4\},\ \{5,6\},\ \{7,8\}.
\]

Their two rank-two flats are:

| Model | Rank-two flat | Number of nonbasis triples |
| --- | --- | --- |
| 19073, relabeled | \(1234,\ 345678\) | 28 |
| 23094 | \(1278,\ 23456\) | 24 |

A triple is a nonbasis exactly when it contains two labels from one parallel class or is contained in one displayed rank-two flat. Every such nonbasis Plücker coordinate is imposed.

The first model is obtained from the original catalog ID \(19073\), whose central class is \(78\), by the permutation
\[
(1,2,3,4,5,6,7,8)\longmapsto(1,2,5,6,7,8,3,4).
\]
Thus its computed central class is \(34\), with arms \(1,2\mid56,78\). The permutation preserves the all-ones kernel used below. The second model uses the catalog labels without permutation.

These source ideals are the scheme-theoretic nonbasis ideals of the corresponding positroid varieties, after the indicated coordinate permutation where applicable. In particular they are geometrically prime. The source input is the positroid nonbasis-ideal theorem, already used throughout the unit.

## Genuine affine lift and elimination

Use the normalized quotient
\[
Z_0=\begin{pmatrix}I_7\\-1&-1&-1&-1&-1&-1&-1\end{pmatrix},
\qquad K_0=\ker Z_0^{\mathsf T}=\mathbb C(1,\ldots,1).
\]

For each three-subset \(J\subset[7]\), write a target-chart representative \(Y\) with \(Y_J=I_3\). Its other four columns give 12 affine variables. Every lift with this fixed image representative is
\[
C=(Y\mid0)+u(1,\ldots,1),\qquad u\in\mathbb A^3.
\tag{1}
\]

Substitute (1) into every source nonbasis three-minor. This gives an ideal \(I_J\) in 15 variables. Eliminate the three entries of \(u\), obtaining \(E_J\) in the 12 target variables.

This is the actual image ideal, without an extraneous rank-deficient-weight component. The identity \((CZ_0)_J=I_3\) forces \(C\) to have rank three. The scheme cut out by the nonbasis equations in this normalized lift is isomorphic to the open subset of the source positroid variety where the image pivot \(J\) is invertible. Indeed, there is a unique row-basis normalization setting that pivot to \(I_3\). Hence \(I_J\) is either the unit ideal or geometrically prime, and its elimination ideal \(E_J\) is the prime ideal of the image closure in that target chart.

The dense domain of a rational map remains dense after restriction to any nonempty target open set. Therefore this chart closure is exactly the intersection of the global image closure with the chart.

Unlike the failed torus-weight determinant, the construction never permits a rank-one or rank-two matrix to stand for a point of the source Grassmannian.

## Exact resolution calculation

The reproducible driver is [rank-three-two-line-cm.py](rank-three-two-line-cm.py). The complete combined output is [rank-three-two-line-cm.json](rank-three-two-line-cm.json). It retains the kernel, source nonbases, pivot, target variables, eliminated generators, dimension, resolution length, module ranks, algorithm, and timing for every chart.

The first run was performed with the archived [19073 script](rank-three-two-line-cm-19073.sage); its complete original results and script checksum are retained in [the 19073 record](rank-three-two-line-cm-19073.json). The unified driver reproduces the same construction.

Run from this research unit:

    uv run sage -python work/rank-three-two-line-cm.py --case 19073 --kernel ones
    uv run sage -python work/rank-three-two-line-cm.py --case 23094 --kernel ones

The completed runs used SageMath 10.9 and exact rational arithmetic. Elimination uses a lexicographic order with the three lift variables first and Singular's slimgb standard-basis algorithm. The target ideal is then put in a degree-reverse-lexicographic polynomial ring, and its **ungraded** free resolution is computed.

Sage's resolution algorithm named “heuristic” selects the exact Singular command
\[
\operatorname{minres}\bigl(\operatorname{res}(\operatorname{std}(E_J),0)\bigr).
\]
Here “heuristic” denotes selection of a resolution strategy, not an approximate Betti-number guess. The implementation computes an actual free complex for the nonhomogeneous ideal, including constants arising from the pivot normalization. The distinction from graded resolutions and an explicit nonhomogeneous example appear in the [Sage free-resolution documentation](https://doc.sagemath.org/html/en/reference/resolutions/sage/homology/free_resolution.html).

The results are:

| Model | Standard charts covered | Nonempty | Empty | Dimension of every nonempty chart | Free-resolution length |
| --- | --- | --- | --- | --- | --- |
| 19073 | 35 | 25 | 10 | 7 | 5 |
| 23094 | 35 | 32 | 3 | 7 | 5 |

For 19073, the empty pivots are exactly the three-subsets of \(\{3,4,5,6,7\}\). For 23094, they are \(127,347,567\). The output confirms all 70 pivot records; no symmetry reduction is needed for coverage.

Representative resolution ranks, including the initial rank-one module, are:

* 19073, pivot \(123\): \(1,9,20,19,9,2\).
* 19073, pivot \(125\): \(1,11,26,26,14,4\).
* 23094, pivot \(123\): \(1,8,19,21,12,3\).

Different charts can have different free-module ranks; the required uniform fact is length five at dimension seven.

## From resolution length to global depth

Each nonempty chart has coordinate ring \(S/E_J\), where \(S\) is a polynomial ring in 12 variables and \(E_J\) is prime of height five. The computed free resolution has length five, so its projective dimension is at most five. Its grade is five, since \(S\) is regular. Hence it is a perfect \(S\)-module, and \(S/E_J\) is Cohen–Macaulay.

Tensoring the rational free resolution with \(\mathbb C\) preserves exactness by flatness. The source ideals and the elimination image ideals are geometrically prime, and standard bases are unchanged by this field extension, so their dimensions and heights remain the ones used above.

The 35 charts cover the projective Grassmannian, and therefore cover each image closure. This proves Cohen–Macaulayness globally, hence Serre's condition \(S_2\).

The [completed corank-one graph theorem](corank-one-normality-route.md) already proves \(R_1\) for these actual image closures, including codimension-one points outside the naive affine projection domain. Serre's criterion now gives normality of both models.

## Arbitrary full-support kernel and positive data

The all-ones kernel is a computational normalization. Let \(K=\mathbb C(\kappa_1,\ldots,\kappa_8)\), with every \(\kappa_i\ne0\), and let \(D=\operatorname{diag}(\kappa_1,\ldots,\kappa_8)\). Then \(D K_0=K\), and \(D\) preserves each source nonbasis variety because a diagonal coordinate change rescales every Plücker coordinate without changing its vanishing.

The induced isomorphism
\[
\mathbb C^8/K_0\longrightarrow\mathbb C^8/K
\]
therefore identifies their quotient-image closures. The same observation handles the source-label permutation used for 19073.

In particular the positive normalized external matrix
\[
\begin{pmatrix}I_7\\1&-1&1&-1&1&-1&1\end{pmatrix}
\]
has kernel \((-1,1,-1,1,-1,1,-1,1)\) and is covered by this diagonal conjugacy. Every positive external matrix has a full-support kernel. Normality and Cohen–Macaulayness consequently hold for every positive external matrix in both models.

This final transport concerns the complex ambient varieties. It does not require a complex diagonal conjugacy to preserve the real positive region.
