# Four parallel classes in rank three

Let a rank-three source variety on eight labels have four parallel classes and uniform simple core \(U_{3,4}\). Its image under any corank-one linear map whose kernel has all coordinates nonzero is normal and has rational singularities. This includes every positive \(8\times7\) external matrix.

The proof uses a universal four-plane incidence variety, a quiver normality theorem, and an explicit torus trivialization. It does not assume that a special linear section of a normal variety remains normal.

Status: complete complex-image normality derivation, 2026-11-15; independent review pending. Canonical forms and actual positive frontier pairs are handled by the separate source-to-image induction.

## Source and universal incidence variety

Partition the eight labels into four nonempty blocks \(A_1,\ldots,A_4\), of sizes \(a_i\). Let

\[
\Pi=\{V\in\operatorname{Gr}(3,8):
\operatorname{rank}(V|_{A_i})\leq1\text{ for every }i\}.
\]

This is the closure of the locus with four nonzero parallel classes and no dependent triple of class directions. It is irreducible: choose one coefficient line on each block, then a three-plane in their four-dimensional direct sum. The generic source dimension is
\[
\sum_i(a_i-1)+\dim\operatorname{Gr}(3,4)=4+3=7.
\]

Define the reduced universal incidence image

\[
\mathcal H=
\{W\in\operatorname{Gr}(4,8):
\text{some }V\in\Pi\text{ satisfies }V\subset W\}.
\tag{1}
\]

The defining flag incidence is projective, so its image is closed; it is irreducible because the flag incidence is a projective bundle over \(\Pi\).

Choose a frame of \(W\). The restrictions of the coordinate functions to \(W\) give four block matrices

\[
M_i:\mathbb C^{a_i}\longrightarrow W^*\cong\mathbb C^4.
\]

A hyperplane \(V=\ker\lambda\subset W\), for a line \(\lambda\subset W^*\), has rank at most one on block \(A_i\) exactly when

\[
\operatorname{rank}\bigl(M_i\bmod\lambda\bigr)\leq1.
\tag{2}
\]

Equivalently, there is an \((a_i-1)\)-plane \(R_i\subset\mathbb C^{a_i}\) with \(M_i(R_i)\subset\lambda\). For a rank-two block this says that its image plane contains \(\lambda\). Rank-one and zero blocks are included automatically by the quotient-rank formulation, so no degeneration is omitted.

Thus the frame pullback of \(\mathcal H\) is the full-row-rank open subset of the affine incidence-image variety defined by (2).

## Quiver formulation

Discard singleton blocks temporarily; their matrices are unconstrained columns and give a free affine factor. For the remaining \(r\) blocks, use the inward star quiver with central dimension four, leaf dimensions \(a_i\), and subrepresentation dimensions

\[
\beta_0=1,\qquad \beta_i=a_i-1.
\]

Its complementary dimension vector is \(\gamma=(3;1,\ldots,1)\). The usual one-step quiver incidence condition is precisely \(M_i(R_i)\subset\lambda\).

The incidence image is a single orbit closure. For \(r=2,3\), a generic tuple has rank-two block maps, a unique common line, and independent quotient directions in the three-dimensional quotient by that line. Central and leaf changes of basis act transitively on this open locus. For \(r=1\), the image is the ordinary rank-at-most-two determinantal variety. For \(r=4\), the only possible size pattern is \(2,2,2,2\); the four quotient directions form a projective frame in \(\mathbb P^2\), again giving a dense orbit.

The established input is [Lőrincz–Weyman, Free resolutions of orbit closures of Dynkin quivers](https://arxiv.org/html/1801.00193v1). Their Definition 1.1 permits nonbirational one-step incidence maps. Theorem 3.6 proves normality and rational singularities for one-step Dynkin orbit closures. Their equation (2) and Theorem 2.1(b) give a geometric-complex criterion used below for the four-leaf case.

If \(r\leq3\), the nontrivial star has Dynkin type \(A_2,A_3,D_4\), respectively. Theorem 3.6 therefore applies directly. This proves the required affine normality for the size patterns

\[
(5,1,1,1),\quad(4,2,1,1),\quad
(3,3,1,1),\quad(3,2,2,1).
\]

The first case has a projective-line generic incidence fiber, which is allowed by the cited definition.

## Four pairs

For \(a_1=\cdots=a_4=2\), the star is extended Dynkin, so a normalization theorem alone would not establish normality of the image. A short cohomology calculation supplies the stronger conclusion.

The incidence base is

\[
\mathbb P^3\times(\mathbb P^1)^4.
\]

Let \(Q\) be the rank-three quotient bundle on \(\mathbb P^3\), and let \(R_i=\mathcal O_{\mathbb P^1_i}(-1)\). The bundle in the geometric complex is

\[
\xi=\bigoplus_{i=1}^{4}R_i\otimes Q^*.
\]

Write \(A\) for the polynomial ring of the affine representation space. Its free-complex terms are

\[
F_i=\bigoplus_{j\geq0}
H^j\!\left(\mathbb P^3\times(\mathbb P^1)^4,
\bigwedge^{i+j}\xi\right)\otimes A(-i-j).
\tag{3}
\]

The normality criterion requires \(F_i=0\) for \(i<0\) and \(F_0=A\).

Decompose an exterior summand by \(t_i\in\{0,1,2,3\}\), with total degree \(t=\sum t_i\). A factor \(t_i=1\) kills all cohomology because \(\mathcal O_{\mathbb P^1}(-1)\) is acyclic. Let \(\ell\) count the nonzero remaining \(t_i\); each is 2 or 3, and the leaf cohomology has degree \(\ell\). If the central cohomology degree is \(h\), then its term has

\[
i=t-\ell-h.
\]

Thus a nontrivial contribution to \(i\leq0\) would require \(h\geq t-\ell\). The following calculation excludes all of them:

| Active degrees | Required central degree | Central bundle and vanishing |
| --- | --- | --- |
| one 2 | \(h\geq1\) | \(Q(-1)\), acyclic |
| one 3 | \(h\geq2\) | \(\mathcal O(-1)\), acyclic |
| two 2's | \(h\geq2\) | \(Q^{\otimes2}(-2)\), cohomology only in degree 1 |
| 2 and 3 | \(h\geq3\) | \(Q(-2)\), acyclic |
| two 3's | \(h\geq4\) | impossible on \(\mathbb P^3\) |
| three 2's | \(h\geq3\) | \(Q^{\otimes3}(-3)\), no cohomology in degree 3 |
| three active degrees with a 3 | \(h\geq4\) | impossible |
| four active degrees | \(h\geq4\) | impossible |

Here \(\bigwedge^2Q^*=Q(-1)\) and \(\bigwedge^3Q^*=\mathcal O(-1)\). The remaining vanishings follow by tensoring the Euler resolution. For \(Q^{\otimes2}(-2)\), its terms are

\[
\mathcal O(-4)\longrightarrow\mathcal O(-3)^8
\longrightarrow\mathcal O(-2)^{16},
\]

in homological degrees 2,1,0. Only \(H^3(\mathcal O(-4))\) can contribute, giving total cohomology degree one. For \(Q^{\otimes3}(-3)\), the terms in homological degree \(j=0,1,2,3\) are direct sums of \(\mathcal O(-3-j)\). The possible line-bundle cohomology has degree three and \(j\geq1\), so the resulting degree is at most two.

The sole nonpositive-degree contribution in (3) is therefore the trivial exterior term \(t=0\), which gives \(F_0=A\). Theorem 2.1(b) yields normality and rational singularities of the affine four-pair incidence image, including all rank-degenerate blocks.

## Descent to the Grassmannian

Restrict the affine incidence image to matrices of full total row rank four. Its quotient by row-basis change is \(\mathcal H\). The frame bundle is Zariski locally a product with \(\operatorname{GL}_4\). Consequently normality and rational singularities descend from the affine incidence image to \(\mathcal H\).

This step uses the entire rank-degenerate quiver closure, not only configurations of four honest projective lines with a unique intersection point.

## Fixed external kernel

Let \(\mathcal S_{\mathcal H}\) be the tautological rank-four vector bundle on \(\mathcal H\), and form

\[
\mathcal J=\mathbb P(\mathcal S_{\mathcal H})
=\{(K,W):K\subset W,\ W\in\mathcal H\}.
\]

It is a projective bundle over the normal rational-singularity variety \(\mathcal H\), so it has the same properties. Restrict to \(\mathcal J^\circ\), where the line \(K\subset\mathbb C^8\) has every coordinate nonzero.

The diagonal coordinate torus preserves \(\Pi\) and \(\mathcal H\) and acts transitively on such kernel lines. Put \(K_0=\mathbb C(1,\ldots,1)\). Normalizing the last coordinate of a kernel vector to one gives an algebraic product decomposition

\[
\mathcal J^\circ\cong
(\mathbb C^*)^7\times\mathcal H_{K_0},
\qquad
\mathcal H_{K_0}=\{W\in\mathcal H:K_0\subset W\}.
\tag{4}
\]

Explicitly, the diagonal matrix with entries \((k_1,\ldots,k_7,1)\) sends \(K_0\) to \(\mathbb C(k_1,\ldots,k_7,1)\), and applying its inverse to \(W\) gives the second factor. Normality and rational singularities are local for this smooth product, hence hold on every \(\mathcal H_K\) with full-support \(K\).

Under \(\{W:K\subset W\}\cong\operatorname{Gr}(3,\mathbb C^8/K)\), this fiber is exactly the reduced image closure of \(\Pi\) under the quotient map. One inclusion comes from \(W=V+K\) whenever \(V\cap K=0\). For the reverse closure statement, consider triples \((V,W,K)\) with \(V\in\Pi\), \(V\subset W\), \(K\subset W\), and \(K\not\subset V\). For each \(W\in\mathcal H\), choosing one witness \(V\) shows that these kernels are dense in \(\mathbb P(W)\). Thus their images are dense in \(\mathcal J^\circ\). The torus product (4) identifies every full-support kernel fiber with every other one and preserves this image condition. Density therefore holds in each fiber, proving the claimed equality.

This also proves irreducibility of the fiber, since \(\mathcal J^\circ\) is irreducible and has the product decomposition (4). No generic-section or Bertini assertion is needed.

For positive external \(Z\), its one-dimensional kernel has all coordinates nonzero, so the theorem applies for every such \(Z\).

## Dimension and application

The source dimension is seven in every case. With at least two nontrivial blocks, the generic concurrency line is unique, giving \(\dim\mathcal H=11\) and a seven-dimensional fixed-kernel image. The size pattern \((5,1,1,1)\) has a projective-line generic incidence fiber, giving \(\dim\mathcal H=10\) and a six-dimensional fixed-kernel image.

Thus the four-class normality assertion covers the balanced \((2,2,2,2)\) case and every other size pattern, independently of the cyclic positions of the blocks. When the source is a positroid, this removes ambient normality from the remaining source-to-image induction for that family. Actual boundary identifications, contraction handling, and nonzero canonical residues remain governed by the separate induction theorem.

## Next boundary family

A boundary class has a rank-one block \(A\) and a rank-two configuration on three parallel classes \(B,C,D\). Its universal four-plane incidence would involve a flag

\[
\lambda^1\subset R^3\subset W^4
\]

with the three latter block maps landing in \(R\), and their quotient ranks controlled by \(\lambda\). This is a different incidence problem from the uniform four-class source proved above; the present quiver theorem alone does not establish it. Subsequent work in this batch resolves the required positive source cases through the [disjoint-product theorem](disjoint-product-theorem.md) and the singleton-coloop reductions in [the closure catalog](rank-three-closure-catalog.md). The more general central-flag quiver construction is not needed for those cases and is not asserted here.
