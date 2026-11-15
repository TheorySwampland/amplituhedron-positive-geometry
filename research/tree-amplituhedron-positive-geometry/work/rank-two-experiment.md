# Rank-two boundary experiment

Date: 2026-11-15. Parameters: \(k=2,n=7,m=4\). Status: exact-arithmetic generic-dimension catalog and an elementary example of a recursive boundary that is invisible to the original physical-zero signature. The general positive-geometry proposition remains unresolved. No independent review or novelty claim is asserted.

## Result

The computation enumerates all 1,611 rank-two positroid cells and determines the generic dimension of each image in \(\operatorname{Gr}(2,6)\). In every case, an exact Jacobian rank reaches an algebraic upper bound. There are 932 distinct physical vanishing signatures, but these signatures do not form the full recursive boundary stratification.

A concrete failure of that shortcut occurs in

\[
D_{1234}\cap D_{2345}=R\cup S,
\qquad
R=\{Y:Y\cap\operatorname{span}(Z_2,Z_3,Z_4)\ne0\},
\qquad
S=\operatorname{Gr}(2,\operatorname{span}(Z_1,\ldots,Z_5)).
\]

Both components have dimension six and contain relatively open positive parts. Their intersection \(H=R\cap S\) has dimension five. The positive region on \(S\) is exactly an embedded \(\operatorname{Gr}_{\geq0}(2,5)\), and \(H\) is its cyclic boundary divisor \(\Delta_{15}=0\). A generic positive point of \(H\) and a generic interior point of \(S_{\geq0}\) have the same original physical-zero signature:

\[
\{D_{1234},D_{1245},D_{2345}\}.
\]

Thus \(H\) is a genuine recursive boundary divisor, yet no additional original physical twistor vanishes on it. In particular, \(H\) is not an irreducible component of the Zariski closure of any full physical-divisor intersection with the amplituhedron: every such intersection containing a generic positive point of \(H\) also contains the six-dimensional region \(S_{\geq0}\).

## Artifact

* [Executable catalog](rank-two/catalog.py).
* [Cell catalog](rank-two/catalog.json): every source basis pattern, source dimension, physical vanishing set, exact sample ranks, and image-dimension bound.
* [Summary](rank-two/summary.json): signature grouping, every physical-divisor pair, and the selected contact example.

Reproduce from the repository root:

~~~sh
uv run --with sympy==1.14.0 python research/tree-amplituhedron-positive-geometry/work/rank-two/catalog.py
~~~

The run used Python with SymPy 1.14.0. It writes the two JSON files beside the source. Arithmetic is integral until exact rank computation over \(\mathbb Q\); no floating-point tolerance is used.

## Enumeration

A rank-two nonnegative plane is specified by its loop set and a cyclic partition of its \(m\) nonloop labels into \(b\geq2\) parallel classes. Each class is an interval in the cyclic order after removing loops. Choosing \(b\) cut gaps among the \(m\) cyclic gaps specifies the partition. Conversely, every such partition has a nonnegative rank-two realization.

For a nonwrapping class \(c\), assign column \(j\) the vector

\[
C_j=\lambda_j(1,t_c)^{\mathsf T},
\qquad \lambda_j>0,
\]

with slopes increasing between successive classes. If the first class also contains terminal labels, those terminal columns use \(-\lambda_j(1,t_0)^{\mathsf T}\). These are antipodal columns of the same projective parallel class. Every ordered minor between distinct classes is positive, including minors involving terminal columns; within a class it is zero. The implementation checks these sign and basis conditions for each actual sample.

There are \(m+b\) scale-and-slope parameters before the four-dimensional row-basis action of \(\operatorname{GL}_2\), giving cell dimension \(m+b-4\). The enumeration count is

\[
\sum_{m=2}^{7}\binom7m\sum_{b=2}^{m}\binom mb
=3^7-9\cdot2^6
=1611.
\]

A basis is precisely a pair of nonloop labels from different parallel classes. The physical vanishing sets follow from the positive expansion in [the obstruction route](obstruction-route.md): \(D_I\) vanishes exactly when every basis intersects \(I\).

## Dimension certificate

The external sample is the positive Vandermonde matrix

\[
Z_{jp}=j^{p-1},
\qquad 1\leq j\leq7,\quad1\leq p\leq6.
\]

Every ordered maximal minor is a positive Vandermonde determinant. Two deterministic positive scale-and-slope choices are used per cell.

Let \(A=CZ\), choose a nonsingular two-column block \(A_P\), and use the eight free coordinates of \(A_P^{-1}A\) as a Grassmannian chart. The implementation differentiates

\[
\delta(A_P^{-1}A)
=A_P^{-1}\bigl(\delta A-(\delta A_P)A_P^{-1}A\bigr)
\]

with respect to every column scale and class slope. Multiplying the full Jacobian by \((\det A_P)^2\) makes its entries integral without changing its rank.

Suppose a sample gives image Jacobian rank \(r\). This is a lower bound on the generic image dimension, rather than automatically the full dimension. The source cell dimension \(d\) gives one upper bound. A second upper bound comes from the gradients of the physical equations that vanish identically on the cell image: if their sample gradient rank is \(q\), then their generic gradient rank on the image is at least \(q\), so its dimension is at most \(8-q\). Consequently,

\[
r\leq\dim\overline{\widetilde Z(\Pi)}
\leq\min(d,8-q).
\]

All 1,611 cells satisfy equality between the recorded lower and upper bounds.

This certifies dimensions for the fixed Vandermonde \(Z\), and also for Zariski-generic \(Z\). Indeed, each nonzero Jacobian or constraint-gradient minor is a nonzero rational function of the cell parameters and \(Z\), witnessed by the sample. After clearing chart denominators, its specialization remains nonzero as a function of the cell parameters on a nonempty Zariski-open set of external matrices containing the Vandermonde sample. On that set, the same lower and upper bounds hold on a dense open part of the source cell. Intersect these finitely many open sets to obtain simultaneous generic dimension statements.

The catalog does not assert constant differential rank at every point. There is, however, a further uniformity deduction in this particular family: [the corank-one configuration model](affine-configuration.md#configuration-quotient) identifies all positive external matrices by positive row scaling and a target linear isomorphism. Positive row scaling preserves each source positroid cell. Hence the image dimensions certified at the Vandermonde sample are in fact the image dimensions for every positive \(Z\) with \((k,n)=(2,7)\). The exact sample calculation alone would only give the fixed-matrix and Zariski-generic conclusions; this stronger statement uses the separate equivalence argument.

## Catalog

The counts below count source cells, not distinct image components.

| Dimension | Source-cell count | Cell-image count of this generic dimension |
| --- | ---: | ---: |
| 0 | 21 | 21 |
| 1 | 105 | 105 |
| 2 | 245 | 245 |
| 3 | 350 | 350 |
| 4 | 350 | 357 |
| 5 | 266 | 266 |
| 6 | 161 | 161 |
| 7 | 77 | 77 |
| 8 | 28 | 29 |
| 9 | 7 | 0 |
| 10 | 1 | 0 |

Grouping by the exact set of vanishing physical twistors gives:

| Maximal image dimension within signature | Signature count |
| --- | ---: |
| 0 | 14 |
| 1 | 49 |
| 2 | 147 |
| 3 | 252 |
| 4 | 231 |
| 5 | 154 |
| 6 | 70 |
| 7 | 14 |
| 8 | 1 |

These 932 signatures are not a face \(f\)-vector. Different source cells can have overlapping or identical images, and a single signature can contain a higher-dimensional region together with one of its recursive boundary divisors.

## Contact example

Put \(W=\operatorname{span}(Z_2,Z_3,Z_4)\), \(S_0=\operatorname{span}(Z_1,\ldots,Z_5)\), \(V_1=\operatorname{span}(Z_1,\ldots,Z_4)\), and \(V_2=\operatorname{span}(Z_2,\ldots,Z_5)\). Strict positivity gives \(\dim W=3\), \(\dim S_0=5\), \(V_1\cap V_2=W\), and \(V_1+V_2=S_0\).

The determinant equation \(D_{1234}\) means that the two-plane \(Y\) meets \(V_1\), and similarly for \(D_{2345}\). If the two intersection lines coincide, then \(Y\) meets \(W\). If they are distinct, their span is \(Y\), so \(Y\subset S_0\). Conversely, a plane meeting \(W\) meets both \(V_i\), and any two-plane in \(S_0\) meets each four-plane \(V_i\). This proves the decomposition \(R\cup S\) stated above. Cases with larger intersection dimension are included by choosing appropriate intersection lines.

Both components are irreducible of dimension six. For \(R\), choosing a line in \(W\) and then a two-plane through that line gives a \(\mathbb P^4\)-bundle over \(\mathbb P^2\), birational to \(R\). For \(S\), the dimension is \(\dim\operatorname{Gr}(2,5)=6\). Their intersection \(H\) is the Schubert divisor in \(S\) defined by meeting \(W\), so it has dimension five.

The selected cells are:

| Catalog ID | Nonloop label | Parallel class | Source dimension | Image dimension | Physical zero |
| --- | --- | --- | ---: | ---: | --- |
| 571 | \(1,2,3,4,5\) | all singleton | 6 | 6 | \(1234,1245,2345\) |
| 1501 | \(1,\ldots,7\) | \(\{1,5,6,7\},\{2\},\{3\},\{4\}\) | 7 | 6 | \(1234,2345\) |
| 556 | \(1,2,3,4,5\) | \(\{1,5\},\{2\},\{3\},\{4\}\) | 5 | 5 | \(1234,1245,2345\) |

The first cell has an open image in \(S\). The second has an open image in \(R\). The third has an open image in \(H\). The image-dimension statements in this table follow from exact rank certificates; the descriptions of \(S\) and \(H\) also follow directly from the embedding of \(\operatorname{Gr}(2,5)\).

For this pair there are exactly two maximal source positroid cells, IDs 571 and 1501, among the 443 cells satisfying both physical equations. The combinatorial maximality uses basis-set inclusion. This is a statement about source closures, not a general rule identifying distinct image components.

## Positive region on the component

The identification

\[
S\cap\mathcal A_{7,2,4}(Z)
=
\{\operatorname{rowspan}(C_{[5]}Z_{[5]}):
C_{[5]}\in\operatorname{Gr}_{\geq0}(2,5)\}
\tag{7}
\]

holds for every positive \(Z\), without genericity.

To prove it, choose a linear functional \(\ell\) on the six-dimensional target with kernel \(S_0\). Normalize it by

\[
\ell(v)=\det(Z_1,Z_2,Z_3,Z_4,Z_5,v).
\]

Then \(a=\ell(Z_6)>0\) and \(b=\ell(Z_7)>0\). If \(Y=CZ\subset S_0\), the two source columns satisfy

\[
aC_6+bC_7=0.
\]

If either is nonzero, they are opposite proportional. For every \(j<6\), both ordered minors \(\det(C_j,C_6)\) and \(\det(C_j,C_7)\) are nonnegative, hence both must vanish. All columns would be parallel, contradicting rank two. Thus \(C_6=C_7=0\). The converse is immediate. Since \(Z_{[5]}\) has rank five, multiplication embeds \(\operatorname{Gr}(2,5)\) isomorphically onto \(S\), proving (7).

This component is reached as a genuine boundary of the physical facet \(D_{1234}\). Starting from a positive \(C_{[5]}\), append small positive multiples of its fifth column as columns 6 and 7. The resulting positive cell has only the physical zero \(1234\), and its image has dimension seven. Its closure contains \(S_{\geq0}\). Because \(D_{2345}\) has a simple transverse zero at a generic point of \(S\) outside \(R\), \(S_{\geq0}\) is a codimension-one boundary region of the facet.

Inside \(S\), the condition \(Y\cap W\ne0\) is exactly \(\Delta_{15}(C_{[5]})=0\): projection to \(S_0/W\) retains only the coordinates of \(Z_1\) and \(Z_5\). Therefore \(H_{\geq0}\) is the cyclic facet of the nonnegative Grassmannian where its first and fifth columns become antiparallel. Its generic positive points are represented by cell 556. The nonnegative Grassmannian has the usual recursive positive geometry, so its canonical form has a nonzero boundary residue at \(H\).

## Invisible physical signature

For cell 571, every pair among \(1,\ldots,5\) is a basis. A physical support \(I\) therefore vanishes precisely when it contains at least four of these five labels. The possibilities are \(1234,1245,2345\).

For cell 556, the only removed basis is \(15\). An additional physical zero could occur only if the complement of \(I\) among \(1,\ldots,5\) were exactly \(\{1,5\}\). That would require \(I\) to contain \(234\) while excluding \(1,5\), giving \(2346\) or \(2347\). Neither is a physical support formed by two disjoint cyclic adjacent pairs. Hence the physical zero set remains exactly the same three supports.

The pair-gradient rank at cell 556 is one, whereas it is two at the generic points sampled on \(R\) and \(S\). Thus the contact lies in the singular locus of the selected pair intersection. Including the third vanishing physical equation \(D_{1245}\) raises the gradient rank back to two at the contact. This illustrates why recording only the full vanishing signature can conceal a boundary that is visible after choosing and separating algebraic components.

## Implication

This example closes one proposed shortcut: knowing every physically reached full intersection of the original boundary divisors does not automatically give every recursive boundary pair. Even the simple \(k=2,n=7\) case requires selecting a component and then adding a new boundary equation on that component.

The contact does not refute positive geometry. Here the component and its additional boundary are familiar positive Grassmannian geometries. The example instead identifies what a successful general recursion must handle: component selection, normalization or resolution where needed, and poles along branch-specific boundary divisors that are not new zeros of the original physical twistors.
