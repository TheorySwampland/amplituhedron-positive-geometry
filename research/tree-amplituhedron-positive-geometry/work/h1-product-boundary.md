# Disjoint product boundary for the H1 region

Status: complete derivation of the disjoint \(5|3\) theorem below, 2026-11-15; independent review pending. The shared-endpoint regions \(R_1,R_5\) remain separate obligations. This note does not infer normality from connected fibers.

The subsequent [uniform disjoint-product theorem](disjoint-product-theorem.md) extends this result to all cyclic splits \(p|(8-p)\) with \(3\leq p\leq6\), including every rank-two positroid base face. The present note retains the five-label local calculation used in that extension.

The shared-endpoint gap recorded below has now been resolved separately by [shared-endpoint-product.md](shared-endpoint-product.md). Its proof uses the actual birational source closure and all required descendant images; it is not inferred from the disjoint theorem alone.

## Statement

Let \(Z\in\mathbb R^{8\times7}\) have positive ordered seven-minors, and put

\[
A=\operatorname{span}(Z_1,\ldots,Z_5),\qquad
B=\operatorname{span}(Z_6,Z_7,Z_8),\qquad
K=A\cap B.
\]

Then \(\dim A=5\), \(\dim B=3\), and \(\dim K=1\). For any rank-two positroid variety \(\Pi\subset\operatorname{Gr}(2,5)\), let

\[
X_\Pi=\overline{\{TZ_A+\mathbb Cv:T\in\Pi,
\ v\in B,\ \dim(TZ_A+\mathbb Cv)=3\}}^{\rm Zar}
\subset\operatorname{Gr}(3,7),
\]

and let \(P_\Pi\) be the image of its closed nonnegative product

\[
\Pi_{\geq0}\times\Delta(Z_6,Z_7,Z_8).
\]

**Theorem.** \((X_\Pi,P_\Pi)\) is a positive geometry. Its canonical form is the birational pushforward of

\[
\Omega_{\Pi_{\geq0}}\wedge\Omega_{\Delta^2}.
\tag{1}
\]

In particular this proves the closed region K that occurs when the shared-vertex coefficient is set to zero in either H1 horizontal product region \(R_1\) or \(R_5\).

The proof establishes normality and rational singularities of **all** image varieties needed for this induction, not only the eight-dimensional top image.

## Positive closed inverse

In the source, the product is the positroid direct sum of a rank-two plane on the interval 12345 and a rank-one plane on the interval 678. The source rank-three plane is nonnegative. The interval-incidence identity gives

\[
\dim(Y\cap A)=2,\qquad \dim(Y\cap B)=1
\tag{2}
\]

for every point of the entire closed positive product. Thus the product map is everywhere defined and injective there, with inverse obtained by the two intersections in (2). The input two-plane and line remain disjoint, because the external map is injective on every nonnegative source plane.

This inverse is regular on an algebraic neighborhood of the positive image. Hence the actual positive interior is the image of the product interior, is smooth and orientable, and the closed region is compact, semialgebraic, and regular closed. Every source boundary facet has its full dimension preserved and is an actual target boundary facet. The closures of two distinct such divisors are distinct once target normality is established below.

If \(\Pi\) has a loop, at most seven original labels survive in the product. The external map is then an algebraic isomorphism on its supporting vector space, so the image pair and every recursive boundary pair are already established positroid positive geometries. It remains to handle loop-free \(\Pi\).

## Complex source classification

A loop-free rank-two positroid on five labels is described by its cyclic parallel classes. Its complex closure is given by the condition that the columns in each class have rank at most one. There are no further equations needed on the rank-two matrix locus: the product of the rank-one block matrix varieties is irreducible, and its full-rank quotient by \(\operatorname{GL}_2\) gives the closure.

Ignoring singleton classes, the possible block types are

\[
\varnothing,\quad 2,\quad 3,\quad 2+2,\quad4,\quad3+2.
\tag{3}
\]

If r is the number of parallel classes, then

\[
\dim\Pi=r+1,\qquad \dim X_\Pi=r+3.
\]

The images are rational: the product map is birational by its nonempty recovered-intersection open set, and positroid varieties are rational.

## Normality away from planes contained in A

On the open set \(\dim(Y\cap A)=2\), write \(T=Y\cap A\). When \(K\not\subset T\), the image is locally a projective-plane bundle over \(\Pi\), so it has rational singularities.

Consider \(K\subset T\). The coordinate vector of K in the five A-rows has all entries nonzero, since any seven external rows are independent. For this complex-local argument, rescale the five coordinates so that K is represented by \((1,1,1,1,1)\). Every such T is smooth in \(\Pi\): choose the row K and another row, whose coordinate ratios are constant on each parallel class. These give local smooth block coordinates whenever T has rank two. The locus \(K\subset T\) has dimension \(r-2\), hence codimension three in \(\Pi\).

Use local normal coordinates \(x\in\mathbb C^3\) for the image of K in \(A/T\), and write a line in \(\mathbb C^7/T\) as \((a,b)\), with \(a\in\mathbb C^3\) and \(b\in\mathbb C^2\). The closure of the condition that this extension meets B is

\[
\operatorname{rank}[x\ a]\leq1.
\tag{4}
\]

It is the rank-one locus of a \(3\times2\) matrix, times smooth coordinates. It is normal with rational singularities. This proves the required properties on the whole open set \(\dim(Y\cap A)=2\).

## A local quotient at the remaining locus

The remaining points have \(Y\subset A\). Because \(Y\cap B\ne0\), they contain K. Fix such a three-plane \(Y_0\). Normalize K as above, choose three independent A-columns of \(Y_0\) as pivot columns, and work in that Grassmann chart.

The condition \(Y\cap B\ne0\) says that the A-projection of Y contains K. In this pivot gauge its matrix \(P\in\operatorname{Mat}_{3\times5}\) has its three pivot columns equal to the identity, while each of the other two columns has coordinate sum one. Thus P has four affine parameters. The two remaining, non-A columns form a \(3\times2\) matrix Z. The condition \(\dim(Y\cap A)\geq2\) is

\[
\operatorname{rank}Z\leq1.
\]

Factor \(Z=hv^{\mathsf T}\), with \(h\in\mathbb C^3\), \(v\in\mathbb C^2\). When \(h\ne0\), the supported two-plane is \(T=\ker(h)\) in the coefficient three-space. For a parallel block C, its restriction has rank at most one precisely when

\[
\operatorname{rank}[P_C\ h]\leq2.
\tag{5}
\]

Let R be the affine incidence cone in the four P-parameters and h defined by these block conditions, taking the component reached from nonzero h. The target chart is

\[
(R\times\mathbb A^2_v)\mathbin{/\!/}\mathbb G_m,
\qquad \lambda\cdot(h,v)=(\lambda h,\lambda^{-1}v).
\tag{6}
\]

Indeed its invariant coordinate ring is generated by the four P-parameters and the entries \(h_iv_j\). The rank-one locus with nonzero h and v is dense in each model below and is precisely the recovered-source locus of the image. Thus (6) describes the image closure itself, not a larger unsaturated incidence component.

The following explicit list proves that R has rational singularities. Pivot choices can be changed at each point, so the listed alternatives cover the whole remaining locus.

| Nontrivial parallel blocks | Local model for R, up to smooth factors |
| --- | --- |
| None | Affine space |
| One pair | Smooth, or the quadric \(x h_3-y h_2=0\) |
| One triple | Smooth, or rank at most one for a generic \(2\times3\) matrix |
| Two pairs | The normal toric complete intersection (7), or a quadric |
| One quadruple | Affine space |
| Triple and pair | Rank at most one for a generic \(2\times3\) matrix, or a quadric |

Here are details sufficient to reproduce the list.

* For one pair, if its columns are independent, use them as two pivot columns; (5) is a linear condition on h. If they coincide, use one of them and two other independent columns as pivots. The second pair column is \((1-x-y,x,y)\), and its condition is \(xh_3-yh_2=0\); the remaining nonpivot column and \(h_1\) are free.
* For a triple, its column rank cannot exceed two. At rank two choose two triple columns and one outside column as pivots; the third triple column and h are constrained to their plane, giving smooth coordinates. At rank one choose its common column and the two outside singleton columns as pivots. Subtract the first coordinate from the other two triple columns; their last two entries and \((h_2,h_3)\) form a generic \(2\times3\) matrix of rank at most one, with \(h_1\) free.
* For two pairs, when possible choose one column from each pair and the singleton as pivots. Write the other pair columns as \((1-b-c,b,c)\) and \((d,1-d-f,f)\). Equations (5) are

\[
bh_3-ch_2=0,\qquad dh_3-fh_1=0.
\tag{7}
\]

    If this pivot choice is unavailable, one may choose both columns of a rank-two pair and one column of the other pair. The first pair makes one coordinate of h zero; the other equation becomes a single quadric, and the singleton contributes free coordinates. If both pairs have rank one, the first pivot choice must be available because P has rank three.
* For a quadruple, its rank must be exactly two: rank one together with the singleton would not give rank-three P. Use two quadruple columns and the singleton as pivots. The remaining two quadruple columns each lie on the same projective line, and h lies in their two-plane. The resulting four parameters are free.
* For a triple and pair, if the pair has rank two, choose its two columns and one triple column outside their span as pivots. The pair imposes \(h_1=0\); the other two triple columns and \((h_2,h_3)\) give a generic \(2\times3\) rank-one matrix. If the pair has rank one, the triple has rank two and its line does not contain that pair point. Pivot on two triple columns and the pair point. The third triple column and h lie in the first two coordinates; the remaining pair equation is a \(2\times2\) determinant, with one free coordinate from the third triple column.

The binomial ring in (7) is normal and has rational singularities. To check normality directly, rename its equations as

\[
x_1z-x_2u=0,\qquad y_1z-y_2v=0.
\tag{8}
\]

They form a complete intersection of dimension five. Every component meets \(z\ne0\), since the locus \(z=0\) has dimension four; the localization is a domain. The complete intersection is generically reduced and unmixed, hence is an integral domain. Its Jacobian singular locus has dimension at most two, so Serre's criterion gives normality. Its dense torus and monomial parametrization identify it as a normal affine toric variety; it therefore has rational singularities in characteristic zero. The rank-one determinantal models and the quadrics have the same established property.

The good quotient in (6) consequently has rational singularities, by [Boutot, *Singularités rationnelles et quotients par les groupes réductifs*, Inventiones 88 (1987), 65–68](https://doi.org/10.1007/BF01405091). Normality also follows directly from invariants of a normal ring. This completes the global normality and rational-singularity proof for \(X_\Pi\).

This argument replaces the earlier incomplete observation that the uncovered locus had codimension at least two. Codimension alone would not establish the missing \(S_2\) condition; the local quotient calculation does.

## Canonical form and full recursive induction

The direct-sum source \(\Pi\times\mathbb P^2\) is itself a positroid variety in \(\operatorname{Gr}(3,8)\), and its canonical form is the product (1). The external map is birational onto \(X_\Pi\), whose normality has now been proved. It is defined at every nonnegative source point and therefore at the generic point of every positroid subvariety. The [positroid pole-center projection theorem](positroid-pole-center.md) applies: there are no new divisorial poles, every pole is a dimension-preserving source-facet image, and the residue is the corresponding source canonical form under its birational identification.

All boundary facets preserve dimension because the positive closed inverse (2) persists on them. Their actual closed positive regions are exactly the images of the source closed facets. Source facets come from either the simplex boundary, which deletes a B-label, or a positroid boundary of \(\Pi\). Deleting a B-label gives an invertible seven-row image. A loop in the latter also gives such an image. Otherwise a no-loop positroid boundary has fewer parallel classes and is another case of the theorem. Thus induction on the positroid dimension reaches only established invertible images. Every first-boundary residue is consequently the canonical form of its entire closed boundary pair, with the inherited orientation and unit normalization. The recursion reaches \(\pm1\) at zero-dimensional boundaries.

The image is rational with rational singularities, so there is no nonzero regular reflexive top form. This gives uniqueness. Nonvanishing follows already from any simplex boundary residue. The positive closed inverse proves the required compactness, regular closure, smooth interior, and orientability. Hence all axioms hold.

## Remaining shared-endpoint problem

This theorem settles the disjoint \(5|3\) region and all its positroid base-boundary images. It does not automatically settle

\[
R_s=\overline{\{T+\mathbb Cv:
T\in\operatorname{Gr}_{\geq0}(2,5),\quad
v\in\Delta(Z_s,Z_6,Z_7,Z_8)\}},\qquad s=1,5.
\]

Their sources share the endpoint label s. The wedge map has positive indeterminacy at \(T\ni Z_s,v=Z_s\), and boundary strata with a loop at s may retain that label through v. Such strata are not covered by the disjoint theorem above. The local image-normality proof must be adapted to these shared-label strata, or they must be matched with another already established closed pair. The product pole argument and first-form identity alone do not supply that missing recursion.
