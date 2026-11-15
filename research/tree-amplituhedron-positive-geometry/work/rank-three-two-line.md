# Rank three image with two three-point lines

All nine seven-dimensional two-line models have normal image closures for every positive \(8\times7\) external matrix. Seven follow from a positroid description of their universal four-plane incidence varieties. The other two, IDs \(19073,23094\), have complete exact affine-chart Cohen–Macaulay certificates; together with the established codimension-one regularity theorem, these prove normality.

The nine orbit IDs are

\[
10806,\ 11373,\ 12515,\ 19065,\ 19073,\
21012,\ 21026,\ 23094,\ 23104.
\]

The geometric argument also proves rational singularities for its seven cases. No additional rational-singularity claim is needed or made for the two cases completed by the affine calculation.

Status: complete normality derivation with exact computation, 2026-11-15; independent review pending. The source-to-image frontier, uniqueness, and recursive residue induction are established separately.

## Common notation

There are five parallel classes, denoted \(P,A,B,C,D\). Their simple rank-three configuration has exactly the two three-point lines

\[
PAB,\qquad PCD,
\]

meeting in the class \(P\). Write the block sizes as

\[
p;(a,b)\mid(c,d),\qquad p+a+b+c+d=8.
\]

The source variety \(\Pi\subset\operatorname{Gr}(3,8)\) is the closure of the generic configuration with block rank one and rank two on each of these two unions. It is a seven-dimensional torus-orbit closure: the five simple directions on two lines have no projective moduli.

Use the universal four-plane incidence image

\[
\mathcal H=\{W\in\operatorname{Gr}(4,8):
\text{there exists }V\in\Pi,\ V\subset W\}.
\tag{1}
\]

It is irreducible as the image of the projective flag bundle over \(\Pi\).

In a frame of \(W\), let \(S_J\subset W^*\cong\mathbb C^4\) be the span of the coordinate-evaluation columns on a label set \(J\). A witness \(V\) is a hyperplane \(\ker\lambda\subset W\). On the generic rank locus its existence means:

* each nonsingleton block span is a two-plane containing the line \(\lambda\);
* \(R_1=S_{PAB}\) and \(R_2=S_{PCD}\) are three-planes containing \(\lambda\);
* after quotienting by \(\lambda\), the two source rank-two flats meet in the rank-one class \(P\).

For a block of rank at most one the first condition is automatic in its correct quotient-rank form. We identify \(\mathcal H\) by a dense open locus, so no assertion that the displayed generic incidence description covers every degeneration is needed.

## Orbit identification

The catalog classes translate to the following size patterns:

| ID | Central class \(P\) | Two rank-two flats | Pattern |
| --- | --- | --- | --- |
| 19065 | 678 | \(12P\), \(34\,5P\) | \(3;(1,1)\mid(2,1)\) |
| 12515 | 34 | \(12P\), \(5\,678P\) | \(2;(1,1)\mid(1,3)\) |
| 11373 | 1 | \(2\,34P\), \(5\,678P\) | \(1;(1,2)\mid(1,3)\) |
| 21012 | 2 | \(1\,678P\), \(34\,5P\) | \(1;(1,3)\mid(2,1)\) |
| 21026 | 5 | \(1\,678P\), \(2\,34P\) | \(1;(1,3)\mid(1,2)\) |
| 10806 | 15 | \(2\,34P\), \(6\,78P\) | \(2;(1,2)\mid(1,2)\) |
| 23104 | 56 | \(1\,78P\), \(2\,34P\) | \(2;(1,2)\mid(1,2)\) |
| 19073 | 78 | \(12P\), \(34\,56P\) | \(2;(1,1)\mid(2,2)\) |
| 23094 | 2 | \(1\,78P\), \(34\,56P\) | \(1;(1,2)\mid(2,2)\) |

Interchanging arms on a line and interchanging the two lines does not change the complex model. The orbit IDs and label sets come from [the closure catalog](rank-three/closure-catalog.json).

## Central block and one nonsingleton arm

First consider
\[
3;(1,1)\mid(2,1)
\quad\text{or}\quad
2;(1,1)\mid(1,3).
\]

Put the coordinate blocks in the order
\[
A,\ B,\ P,\ C,\ D.
\]

Impose these rank upper bounds on \(W\):

\[
\operatorname{rank}S_P\leq2,\qquad
\operatorname{rank}S_{PAB}\leq3,\qquad
\operatorname{rank}S_{PCD}\leq3,
\tag{2}
\]

together with rank at most two for the one nonsingleton arm, if its size is three. Rank bounds for blocks of size two are automatic.

All sets in (2), and the nonsingleton arm itself, are cyclic intervals in this block order. On the open locus where the indicated ranks are maximal, the central two-plane and the nonsingleton-arm two-plane lie in the same three-plane \(R_2\). Their intersection is generically a line \(\lambda\). It lies in both \(R_1\) and \(R_2\), because \(S_P\subset R_1\cap R_2\). Quotienting by it makes the central and nonsingleton-arm blocks rank one and the two flats rank two. Singleton arms impose no further rank-one condition. Generically the remaining source incidences are exactly the specified two-line matroid.

Thus the full generic rank locus defined by (2) lies in the universal image (1); conversely the generic universal image satisfies (2). It is a nonempty open locus in the relevant component, not an extra equation inside that component.

This proves the shadow description for IDs \(19065\) and \(12515\).

## Singleton central block and two nonsingleton arms

Consider
\[
1;(1,3)\mid(1,2).
\]

Name the singleton arms \(A,C\) and the two nonsingleton arms \(B,D\), and order the blocks cyclically as
\[
P,\ A,\ B,\ D,\ C.
\]

Impose

\[
\operatorname{rank}S_B\leq2,\qquad
\operatorname{rank}S_{BD}\leq3,\qquad
\operatorname{rank}S_{PAB}\leq3,\qquad
\operatorname{rank}S_{PCD}\leq3.
\tag{3}
\]

All four label sets are cyclic intervals: \(BD\) is consecutive, \(PAB\) is an initial interval, and \(PCD\) wraps across the end.

On the generic full-rank locus, \(S_B,S_D\) are two-planes whose sum is three-dimensional, so
\[
\lambda=S_B\cap S_D
\]
is a line. It is contained in \(R_1\) and \(R_2\). Their intersection is generically the two-plane spanned by \(S_P\) and \(\lambda\). Quotienting by \(\lambda\) gives precisely the five rank-one class directions and their two rank-two flats. Again no additional generic equation is needed.

This covers IDs \(11373,21012,21026\), after the harmless arm relabelings shown in the table.

More generally, this proves the following position-independent statement: for **any** partition of the eight labels whose weighted two-line matroid has central singleton and arm sizes \((1,3)\mid(1,2)\), its quotient-image closure is normal and has rational singularities for every full-support kernel. The selected cyclic order is an auxiliary complex coordinate order used to identify the shadow. It need not be the original positive order. Coordinate permutations transport the source variety, and the full-support kernel fibers are identified by the diagonal-torus argument below. Consequently this statement applies to new descendant configurations with the same unlabeled weighted matroid, not only the three original orbit representatives.

## Three pair blocks and full-rank concurrence

Now consider
\[
2;(1,2)\mid(1,2).
\]

Use the same cyclic order \(P,A,B,D,C\), and impose

\[
\operatorname{rank}S_{BD}\leq3,\qquad
\operatorname{rank}S_{PAB}\leq3,\qquad
\operatorname{rank}S_{PCD}\leq3.
\tag{4}
\]

All nonsingleton blocks have two labels, so their individual rank bounds are automatic. On the generic locus, the two-planes \(S_P,S_B,S_D\) meet pairwise in lines. Furthermore they span all of \(W^*\): the singleton columns \(A,C\) already lie in \(S_P+S_B\) and \(S_P+S_D\), respectively, so otherwise the full frame would have rank at most three.

Three two-planes in a four-space that meet pairwise and span the four-space have a common line. To prove this, write
\[
R_1=S_P+S_B,\qquad R_2=S_P+S_D.
\]
They are distinct three-planes, so \(R_1\cap R_2=S_P\). A nonzero vector in \(S_B\cap S_D\) belongs to both \(R_1,R_2\), hence to \(S_P\). This gives the required common \(\lambda\).

Quotienting by that line gives the desired rank-one class directions and source line incidences. The alternative of three coplanar two-planes is excluded here by the full-rank frame condition. This proves the shadow description for IDs \(10806,23104\).

## Why the shadow is a positroid component

For each of the four proved patterns, let \(\mathcal R\) be the closed locus in \(\operatorname{Gr}(4,8)\) given by its displayed cyclic-interval rank bounds in the chosen reordered basis.

The preceding arguments show that a nonempty open generic-rank locus of \(\mathcal R\) lies in \(\mathcal H\), and that the generic point of \(\mathcal H\) lies in that same locus. In a frame, these generic loci have dimension 27; for example they are parametrized by the indicated two- and three-planes and freely chosen block vectors spanning them. Dividing by the 16-dimensional frame group gives dimension 11. The witness line is generically unique, so this also agrees with \(\dim\Pi+4=11\) from the source flag incidence.

It follows that the irreducible \(\mathcal H\) is one whole irreducible component of \(\mathcal R\). This does not assert that every degeneration in the raw rank locus belongs to the same component.

A closed locus given only by cyclic-interval rank bounds is a finite union of positroid strata. Its irreducible components are positroid closures. Therefore [Knutson–Lam–Speyer, Theorems 5.1, 5.10 and 5.13](https://arxiv.org/html/1111.3660v1) imply that \(\mathcal H\) is normal, Cohen–Macaulay, and has rational singularities.

This is a component identification supported by the generic incidence calculation. It does not use the unsaturated torus-weight determinant discussed in [torus-image-determinant.md](torus-image-determinant.md).

## Fixed-kernel image

The diagonal coordinate torus preserves all of these source varieties and their universal shadows. Consequently the argument in [rank-three-four-block.md](rank-three-four-block.md#fixed-external-kernel) applies unchanged:

\[
\{(K,W):W\in\mathcal H,\ K\subset W,\ K_i\ne0\}
\cong(\mathbb C^*)^7\times\mathcal H_{K_0}.
\]

The left side is an open subset of the projectivized tautological rank-four bundle over \(\mathcal H\). Normality and rational singularities therefore descend to each full-support fixed-kernel fiber. The density argument in that reference identifies the fiber with the actual quotient-image closure of \(\Pi\).

The kernel of a positive \(8\times7\) external matrix has no zero coordinate. Thus all seven stated image closures are normal for every positive external matrix, rather than only on a generic subset.

## The two concurrence configurations

The patterns
\[
2;(1,1)\mid(2,2),\qquad
1;(1,2)\mid(2,2)
\]
correspond to IDs \(19073,23094\). They require a different normality argument.

In the first, the three nontrivial two-planes \(S_P,S_C,S_D\) lie in the same three-plane. Pairwise rank bounds do not distinguish a common line from three pairwise intersections forming a projective triangle. In the second, an analogous coplanar possibility survives together with the singleton incidence constraints. Therefore the automatic-concurrence arguments above do not prove equality with a positroid component.

There is useful local structure in the first case. On a chart where the relevant three-plane is fixed and \(S_P=\operatorname{span}(e_1,e_2)\), write the two arm matrices as
\[
C=\begin{pmatrix}a&b\\c&d\\u&v\end{pmatrix},
\qquad
D=\begin{pmatrix}e&f\\g&h\\s&t\end{pmatrix}.
\]
Their intersection lines with \(S_P\) have coordinates
\[
x=(av-bu,\ cv-du),\qquad
y=(et-fs,\ gt-hs).
\]
The additional concurrence equation is \(x_1y_2-x_2y_1=0\). Away from degeneration of the ambient flat, this gives an explicit hypersurface model. Extending such a model across the flat-rank drop, or producing a global quiver normality theorem for the actual component, remains necessary.

The affine calculation below supplies the missing global depth condition, including these flat-rank degenerations.

## Exact affine cover

The retained calculation consists of:

* [the full affine-certificate derivation](rank-three-two-line-cm.md);
* [rank-three-two-line-cm.py](rank-three-two-line-cm.py), the reproduction script;
* [the complete 19073 chart record](rank-three-two-line-cm-19073.json), including its source model, nonbases, eliminated generators, dimensions, and free-resolution ranks;
* [the executed 19073 Sage script](rank-three-two-line-cm-19073.sage), archived with its hash in the chart record;
* [the combined record of all 70 charts](rank-three-two-line-cm.json), with the same data for both models.

Both calculations use the full-support kernel \(K_0=\mathbb C(1,\ldots,1)\), represented by
\[
Z_0=\begin{pmatrix}I_7\\-1\ -1\ -1\ -1\ -1\ -1\ -1\end{pmatrix}.
\]
This complex representative need not itself be positive. The source nonbasis ideal is invariant under diagonal column scalings. For any other full-support kernel \(K=\mathbb C(\lambda_1,\ldots,\lambda_8)\), the diagonal matrix \(\operatorname{diag}(\lambda_i)\) sends \(K_0\) to \(K\), preserves the source variety, and induces an isomorphism of the quotient-image closures. Thus one such calculation proves the normality assertion for all positive external data as well.

The 19073 calculation uses the relabeling
\[
(1,2,3,4,5,6,7,8)\longmapsto(1,2,5,6,7,8,3,4),
\]
so its central class is 34 and its flats are 1234 and 345678. This permutation fixes \(K_0\) and gives the same complex image up to target isomorphism. The 23094 calculation uses the original classes 34,56,78 and flats 1278,23456.

For each of the 35 standard Grassmann charts, choose a three-subset \(J\subset[7]\) and normalize its target columns to \(I_3\). The other four columns give twelve variables \(y\). Every lift with this target representative has the form

\[
C(y,u)=
\bigl[Y_1+u,\ldots,Y_7+u,u\bigr],
\qquad u\in\mathbb A^3.
\tag{5}
\]

Let \(I_J\subset\mathbb Q[y,u]\) be generated by the three-minors indexed by the source matroid nonbases: 28 nonbases for the relabeled 19073 model and 24 for 23094.

On a nonempty chart this is a prime ideal by the source geometry, not a primality guess from the calculation; an empty chart has the unit ideal. The nonbasis Plücker equations define the source positroid scheme. Normalizing the nonzero minor \((CZ_0)_J\) gives an affine open chart of that integral source variety, and (5) is its unique matrix representative. The identity target pivot also enforces rank three of \(C\) everywhere. Consequently no rank-deficient source matrix has been introduced by this lift description.

Eliminating \(u_1,u_2,u_3\) gives
\[
J_J=I_J\cap\mathbb Q[y],
\]
the prime ideal of the actual image closure in this chart. Taking image closure commutes with restriction to a target open chart. A lexicographic Gröbner basis with the \(u\)-variables first therefore gives the required elimination ideal directly.

## Free-resolution result and depth

The script computes an exact free resolution of \(\mathbb Q[y]/J_J\) in each nonempty chart using SageMath 10.9 and Singular. The Sage API calls its default selection “heuristic”, but the recorded operation is

    minres(res(std(module),0))

It is a free-resolution computation on the actual nonhomogeneous ideal. The certificate does not infer depth from a guessed Hilbert series, a graded Betti table, or a sampled numerical Jacobian.

The complete result is:

| Model | Standard charts | Nonempty charts | Empty charts | Dimension of every nonempty chart | Resolution length |
| --- | --- | --- | --- | --- | --- |
| 19073 | 35 | 25 | 10 | 7 | 5 |
| 23094 | 35 | 32 | 3 | 7 | 5 |

All 35 triples \(J\subset[7]\) occur in each record. An empty chart has elimination ideal \((1)\) and needs no local depth calculation. The recorded resolutions begin with the rank-one polynomial-ring module, so the length in the table is the projective-dimension bound for the quotient ring.

For a nonempty chart, put \(S=\mathbb Q[y_1,\ldots,y_{12}]\). The prime ideal \(J_J\) has height five. The free resolution gives
\[
\operatorname{pd}_S(S/J_J)\leq5.
\]
At every prime \(\mathfrak p\supset J_J\), localization and the [Auslander–Buchsbaum formula](https://stacks.math.columbia.edu/tag/090U) imply
\[
\operatorname{depth}(S/J_J)_{\mathfrak p}
\geq\operatorname{ht}\mathfrak p-5
=\dim(S/J_J)_{\mathfrak p}.
\]
The equality uses the height-five prime and dimension theory in the regular polynomial ring. Hence every such local ring is Cohen–Macaulay. Flat extension from \(\mathbb Q\) to \(\mathbb C\) preserves the exact free resolutions; the same geometrically integral source-and-image construction identifies the complex elimination ideals. Thus every complex chart is Cohen–Macaulay.

The [corank-one image theorem](corank-one-normality-route.md) already proves \(R_1\) for these actual image closures. The complete affine cover proves \(S_2\). [Serre's criterion](https://stacks.math.columbia.edu/tag/031O) therefore proves normality of both 19073 and 23094 globally.

Reproduce the calculations from the research unit with:

    uv run sage -python work/rank-three-two-line-cm.py --case 19073 --kernel ones
    uv run sage -python work/rank-three-two-line-cm.py --case 23094 --kernel ones

The resulting normality statements supply the last two ambient hypotheses for the recursive frontier-and-residue induction. They do not replace that induction with a numerical criterion.
