# Recovering fibers from a cover by short parallel blocks

Research date: 2026-11-15. Status: complete linear-algebra criterion, full generic positive geometry for a short-block product class, and an exact boundary obstruction; independent review pending. This note extends the recovered-direction method beyond a single parallel block of length corank plus one. It does not establish normality of all resulting image varieties.

## Result

Let \(Z\) be positive of size \(n\times(k+4)\), and let \(c=n-k-4\geq1\). The useful objects are not just individual parallel blocks, but cyclic intervals whose source rank defect is at least c.

A saturated interval of that kind has a target-recoverable column span. If a family of these recovered spans has intersection of dimension at most one, every complex source lift differs by a rank-one update. Its complete positroid fiber is then affine-linear, and its positive fiber is a convex polytope.

The criterion is finite and matroidal on each positive descendant cell. A concrete class satisfying it on its entire closed positive source is the direct sum of k rank-one cyclic blocks, each of size at most five. For example, the rank-three source with block sizes \(4|4|3\) has \(n=11,c=4\), but has no parallel block of length \(c+1=5\). Its recovered spans nevertheless force every ordinary complex fiber over a positive target to be a point.

The extension cannot be based only on a generic count of overlaps. Three adjacent parallel pairs in \((k,n)=(3,9)\) have singleton fibers on their positive open cell, but a generic dependent-block boundary has an exact parabolic fiber. That obstruction is retained in [parallel-block-boundary.md](parallel-block-boundary.md).

## A recovered span for a sufficiently long interval

Let \(A\in\mathbb R^{c\times n}\) span the kernel of Z. Fix a positroid source \(\Pi\), a positive point C in it, and a cyclic interval J. Suppose

\[
r_\Pi(J)=r_C(J)=r,\qquad |J|-r\geq c.
\tag{1}
\]

The equality says that this source rank bound is saturated at C.

The row space of \(C_J\), of rank r, is nonnegative. For an interval this follows by completing a basis of its column span with fixed independent columns outside J; its ordered r-minors become common-sign maximal minors of C. The alternating Gale dual of Z implies that every nonzero vector in the row space of \(A_J\) has at least \(|J|-c\) sign changes. Vectors in the nonnegative rank-r row space of \(C_J\) have at most \(r-1\) sign changes. Hence (1) gives

\[
\operatorname{row}(C_J)\cap\operatorname{row}(A_J)=0.
\tag{2}
\]

These are the standard variation bounds already used in [twist-fiber-rigidity.md](twist-fiber-rigidity.md). Cyclic rotation is legitimate because the source and external cyclic twists agree for \(m=4\).

Choose a matrix \(N_J\) whose columns form \(\ker A_J\), extend those columns by zero outside J, and solve

\[
ZB_J=\widetilde N_J.
\]

Such \(B_J\) exists because \(A\widetilde N_J=0\). If \(M=CZ\) is the fixed target frame, then

\[
C_JN_J=MB_J
\tag{3}
\]

is target-determined. Equation (2) says this matrix has rank r. Its column span is therefore precisely

\[
U_J=\operatorname{span}(C_J).
\tag{4}
\]

Any complex alternative source lift \(C'=C+XA\) has the same matrix (3). Its rank on J is at most the parent bound r, so its entire J-column span equals the same \(U_J\). Since \(A_J\) has row rank c,

\[
\operatorname{im}X\subset U_J.
\tag{5}
\]

For \(r=0\), the source equation \(C'_J=0\) gives (5) directly; \(|J|\geq c\) still makes \(A_J\) surjective.

The saturation hypothesis cannot be dropped. If the positive point has smaller rank than the parent bound, the recovered target subspace can be smaller than an allowed alternative column span.

## Intersect the recovered spans

For a positive descendant cell \(\mathcal N\subset\Pi\), take any family \(\mathcal J_{\Pi,\mathcal N}\) of intervals satisfying (1), and put

\[
U(C)=\bigcap_{J\in\mathcal J_{\Pi,\mathcal N}}U_J.
\tag{6}
\]

Every ordinary complex lift in the **parent** \(\Pi\) has \(\operatorname{im}X\subset U(C)\).

If \(\dim U(C)=0\), the entire ordinary fiber is a point. If \(\dim U(C)=1\), write \(U(C)=\mathbb C h\); then

\[
C'=C+h v^{\mathsf T}A,\qquad v\in\mathbb C^c.
\tag{7}
\]

Every maximal source minor is affine in v. Thus all parent nonbasis equations become linear, and the full complex fiber is an affine-linear subspace. Its projective Plücker closure is linear. The no-indeterminacy and target-volume argument from [nine-middle-fiber-admissibility.md](nine-middle-fiber-admissibility.md#plucker-linearity-and-convexity) makes its entire positive fiber a compact convex polytope in a common affine chart.

The dimension in (6) is combinatorial on \(\mathcal N\), not a sampled matrix rank. If \(I_a(\mathcal N)\) is its forward cyclic greedy basis, the twist formula gives

\[
\dim U(C)=
k-r_{\mathcal N}\left(
\bigcup_{J=[a,b]\in\mathcal J_{\Pi,\mathcal N}}
\bigl(I_a(\mathcal N)\setminus J\bigr)
\right).
\tag{8}
\]

Thus one can test the strongest available family by taking all saturated intervals with \(|J|-r_\Pi(J)\geq c\).

**Finite sufficient criterion.** If (8) is at most one for every positive cell \(\mathcal N\) of the closed source \(\Pi_{\geq0}\), then all positive fibers have projectively linear complex closures. If the projection is birational and its image is normal, the [linear-complex-fiber theorem](positive-singular-locus.md#projectively-linear-complex-fiber-theorem) proves smooth actual positive interior. The arbitrary-corank boundary/residue theorem then applies, with image normality and top-form vanishing still required recursively.

This test is sufficient rather than necessary. Failure at a boundary cell does not prove a singular interior point; it means that this particular linear-fiber argument no longer applies.

## A uniform short-block class

Partition all n cyclic labels into k consecutive nonempty blocks

\[
B_1,\ldots,B_k,\qquad |B_i|=b_i\leq5,
\]

and let \(\Pi\) impose rank one on each block. Since the total source rank is k, its k block directions are independent. This holds at every point of the source variety: no entire block can vanish. The variety is the product

\[
\Pi\simeq\prod_{i=1}^k\mathbb P^{b_i-1},
\]

with its product-of-simplices positive region.

The complement \(J_i=[n]\setminus B_i\) is a cyclic interval of constant source rank \(k-1\), and

\[
|J_i|-(k-1)=n-b_i-k+1=c+5-b_i\geq c.
\tag{9}
\]

Its span is therefore recovered from the target. It is the span of every block direction except the ith. Intersecting all k such spans gives zero:

\[
\bigcap_{i=1}^k U_{J_i}=0.
\tag{10}
\]

Consequently every ordinary complex fiber over a positive target is a point, including over the entire closed positive boundary. In particular the map is generically one-to-one and birational onto its image. The argument remains valid after any source face is taken: such a face only deletes some coordinates inside the blocks, each surviving block stays nonzero, and the complements in (9) retain rank \(k-1\).

Whenever the relevant image is normal, the proper-graph quasi-finiteness theorem makes the map an isomorphism near every positive source point. The image is then smooth along its **entire closed positive region**, not only in the interior. All its noncollapsed descendants have the same property once their normality is known.

The example \(k=3,n=11\), with blocks \(4|4|3\), illustrates the gain: \(c=4\), every individual block is shorter than \(c+1=5\), yet the overlapping complementary intervals determine every lift. More generally, block sizes at most five are independent of the corank. Their image normality is not inferred from this recovery argument.

The independent dual-laminar generic shadow theorem supplies normality and rational singularities for this entire finite source-face list. The following corollary therefore upgrades this class to full positive geometry for generic positive external data.


## Full generic positive geometry of the short-block product

**Theorem.** Fix k consecutive blocks \(B_1,\ldots,B_k\) partitioning n labels, with \(1\leq b_i=|B_i|\leq5\), and suppose \(c=n-k-4\geq1\). Let

\[
\Pi=\bigoplus_{i=1}^k\operatorname{Gr}(1,B_i)
\simeq\prod_{i=1}^k\mathbb P^{b_i-1}.
\]

There is a nonempty real Zariski-open set of \(n\times(k+4)\) external matrices such that, for every positive Z in this open, the compact image pair

\[
\left(W_Z,\ \Phi_Z(\Pi_{\geq0})\right),
\qquad W_Z=\overline{\Phi_Z(\Pi)}^{\,\mathrm{Zar}},
\]

is a positive geometry. Its canonical form is the birational transport of the product simplex form. The conclusion includes every recursively regularized boundary pair and the unit oriented residues at points.

The singleton-fiber and positive-region recovery statements above hold for every positive Z. The **full positive-geometry assertion here is generic in Z**, because the independent image-normality theorem used below has that quantifier.

**Proof.** A source face is specified by a nonempty surviving subset \(S_i\subset B_i\) in each block. It is exactly

\[
\Pi_{\mathbf S}
=\{V:\dim(V\cap E_{S_i})\geq1\text{ for every }i\}
=\bigoplus_{i=1}^k\operatorname{Gr}(1,S_i).
\tag{13}
\]

The supported subspaces are disjoint, so the k required lines already span the entire k-plane V. All labels outside their union are consequently source loops. This proves equality with the full intersection locus in (13), not merely containment in one component.

The family \(\{S_i\}\) is disjoint and hence laminar. Equivalently, the dual matroid is

\[
\bigoplus_i U_{|S_i|-1,S_i}
\ \oplus\
\bigoplus_{j\notin\cup_i S_i} U_{1,\{j\}},
\tag{14}
\]

with the deleted source labels becoming dual coloops. Thus every source face has an exact dual-laminar presentation. The [dual-laminar generic shadow theorem](generic-shadow-normality.md#every-dual-laminar-source) proves that its reduced quotient-image closure is normal with rational singularities for kernels in a nonempty Zariski-open set, in the original corank c. No loop deletion or change of corank is needed to invoke that theorem.

There are only finitely many such source faces, namely
\(\prod_i(2^{b_i}-1)\). Their good external-data opens can therefore be intersected. The resulting open remains nonempty and is defined over the reals after intersecting with its conjugate. The strictly positive external matrices form a nonempty Euclidean-open, Zariski-dense set, so the common good open meets that positive set.

Every positroid descendant of this direct-sum source is one of the faces (13): its nonzero bases are precisely the choices of one surviving label per block. There are no additional positroid boundary relations once the surviving labels are fixed. The recovered-complement argument (9)–(10) makes every face projection birational and gives singleton complex fibers over every positive point. Under the now-established normality, the graph map is an isomorphism near each such point. Hence every descendant image has smooth actual positive interior, with the orientation transported from its product source.

Each source face is rational, and its image is birational to it. Rational singularities identify its reflexive top forms with the pushforward of the canonical sheaf of a resolution, so it has no global regular top forms in positive dimension. All hypotheses of the [arbitrary-corank birational positive-geometry criterion](higher-corank-birational.md#recursive-positive-geometry-criterion) are therefore satisfied simultaneously throughout the finite source-face recursion. That theorem supplies the complete closed boundary pairs, simple poles, unit residues, nonvanishing, and uniqueness.

This proves the corollary. It resolves the earlier conditional algebraic step for this particular short-block product class; it does not assert normality or positive geometry for every source passing the more general interval-cover test.

## Three adjacent pairs at the first higher-corank case

Consider \(k=3,n=9,c=2\), with source constraints

\[
r(C_{12}),\ r(C_{34}),\ r(C_{56})\leq1.
\tag{11}
\]

On the positive open cell its three block directions \(u_A,u_B,u_C\) are independent. The intervals \(1234\) and \(3456\) have rank two and defect two, so their recovered spans are

\[
U_{AB}=\operatorname{span}(u_A,u_B),\qquad
U_{BC}=\operatorname{span}(u_B,u_C).
\]

Their intersection is \(\mathbb C u_B\), forcing every complex lift to have the form \(C+u_Bv^{\mathsf T}A\).

Preserving the outer pair A imposes

\[
v^{\mathsf T}(\eta_1 A_2-\eta_2 A_1)=0,
\]

and pair C imposes the corresponding equation from labels 5 and 6. After alternating Gale normalization, these two vectors have projective slopes strictly between the kernel slopes of their respective disjoint adjacent pairs. They are therefore independent. Hence \(v=0\).

This proves positive-open-cell injectivity and birationality for every positive \(9\times7\) external matrix, with no parallel triple present. The source dimension is twelve, equal to \(\dim\operatorname{Gr}(3,7)\), so its complex image closure is the full smooth Grassmannian.

But this does not establish a closed fiber theorem. On the generic source facet where

\[
r(C_{123456})=2,
\]

the two recovered planes coincide. Their intersection has dimension two, and the update is no longer forced to rank one.

The companion [exact obstruction](parallel-block-boundary.md) constructs, for every positive Z, a positive point of that generic facet whose **entire** ordinary complex fiber is

\[
X_\lambda=
\begin{pmatrix}
\lambda&0\\
\lambda^2&\lambda\\
0&0
\end{pmatrix}.
\tag{12}
\]

A real open arc stays in the same positive facet cell. The inherited interval rank is preserved throughout this parabola, so adding the already-present interval conditions cannot restore affine linearity. The facet image lies in the codimension-two Schubert locus
\(Y\cap\operatorname{span}(Z_7,Z_8,Z_9)\neq0\), consistent with its contraction.

This obstruction is narrower than a failure of real admissibility: the top image is smooth, and a nonlinear positive fiber can still map to its boundary. It does show that generic recovery from several short blocks must be supplemented by a boundary-stratum argument. No claim about all birational BCFW cells follows from overlap counting alone.

## Checkpoint

The completed extension is the saturated-interval witness criterion (1)–(8), together with the closed short-block product class (9)–(10). The three-pair calculation records both a useful open-cell birationality theorem and the exact boundary obstruction to a blanket linear-fiber extension.

For the universal amplituhedron route, this gives another finite source-combinatorial test for real admissibility. Its successful cases can be passed to the normality/top-form criterion already established; its failures identify specific boundary strata where a different real-fiber argument is needed.
