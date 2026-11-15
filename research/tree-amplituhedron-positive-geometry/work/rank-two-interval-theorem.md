# Rank-two interval theorem

Status: complete derivation, 2026-11-15; **independent review pending**. This extends the consecutive-interval closure theorem from seven external rows to every \(n\geq6\). The argument uses only positivity of ordered six-minors, so it proves the statement for every positive external matrix, without an additional genericity restriction. It does not by itself prove positive geometry of all rank-two amplituhedra: separated-pair facet geometry and top-form assembly are separate tasks.

## Statement

Let \(Z\in\mathbb R^{n\times6}\) have all ordered six-minors positive, with \(n\geq6\), and put \(\mathcal A=\mathcal A_{n,2,4}(Z)\). For a cyclic interval I of size \(1\leq q\leq4\), define

\[
L_I=\operatorname{span}\{Z_i:i\in I\},\qquad
X_I=\{Y\in\operatorname{Gr}_{\mathbb C}(2,6):Y\cap L_I\ne0\},
\qquad F_{n,I}=\mathcal A\cap X_I(\mathbb R).
\]

**Theorem.** \((X_I,F_{n,I})\) is a positive geometry. In particular, every consecutive-four facet of every rank-two tree amplituhedron is a positive geometry.

On its rank-one incidence chart its canonical form is

\[
\Omega_{F_{n,I}}
=\Omega_{\Delta^{q-1}}(u)\wedge
\Omega_{C_{n-1,4}(Q(u))}(v).
\tag{1}
\]

Here the fiber is the cyclic four-polytope on \(n-1\) positive quotient rays specified below. The orientations are chosen on this smooth interior and inherited by residues. The proof includes all closed recursive boundary pairs.

Twisted cyclic relabeling reduces the proof to \(I=[1,q]\). The relevant sign is the usual one preserving both the nonnegative rank-two source and positive ordered six-minors.

## Closed incidence model

The [interval-incidence lemma](interval-incidence.md) gives

\[
\dim(CZ\cap L_I)=\dim(\operatorname{rowspan}(C)\cap\mathbb R^I)
\quad(q\leq4).
\tag{2}
\]

Thus the nonnegative inverse image of \(F_{n,I}\) is the positroid closure with exterior-column rank at most one. Its dense cell has singleton parallel classes \(1,\ldots,q\) and one exterior class \(q+1,\ldots,n\), with all columns nonzero. The cyclic-interval positroid closure theorem, followed by continuity and compactness of the amplituhedron map, proves that \(F_{n,I}\) is the closure of the image of this cell. This excludes additional lower-dimensional appendages.

As in [consecutive-facet-closure.md](consecutive-facet-closure.md), the incidence resolution

\[
E_I=\{(\ell,Y):\ell\subset L_I,\ \ell\subset Y\}\longrightarrow X_I
\]

is a \(\mathbb P^4\)-bundle over \(\mathbb P^{q-1}\). Its exceptional locus has codimension \(6-q\geq2\); for q=1 the morphism is an isomorphism. Its positive lift is the closure of the dense incidence chart. The Schubert variety \(X_I\) is normal, rational, and has rational singularities, hence has no nonzero regular reflexive top forms.

Write

\[
\ell=\sum_{i=1}^{q}u_iZ_i,\qquad u_i>0,
\]

and use source coordinates

\[
C=\begin{pmatrix}
u_1&\cdots&u_q&0&\cdots&0\\
0&u_2s_2&\cdots&u_qs_q&b_{q+1}&\cdots&b_n
\end{pmatrix},
\qquad d_a=s_a-s_{a-1}>0,
\]

with \(s_1=0\) and \(b_j>0\). The fiber coefficient vector is

\[
w=(d_2,\ldots,d_q,b_{q+1},\ldots,b_n)
\in\mathbb P^{n-2}_{>0}.
\]

Modulo \(\ell\), its image is the positive span of

\[
Q(u)=(R_2,\ldots,R_q,Z_{q+1},\ldots,Z_n),
\qquad R_a=\sum_{i=a}^{q}u_iZ_i.
\tag{3}
\]

All ordered five-minors of this \((n-1)\times5\) configuration are positive: prepend \(\ell\), replace nested tails by sums on disjoint consecutive blocks, and expand into positive ordered six-minors of Z. Therefore its image is exactly a cyclic four-polytope \(C_{n-1,4}(Q(u))\). Its interior has strictly positive coefficient representatives, so (2) shows that every such point has rank-one incidence. This gives the entire dense interior chart, not just a parametrized subset.

## Technical real-region condition

The pair is compact and semialgebraic, and its real region is regular closed by the source-closure argument. Its actual interior is precisely the rank-one chart with all \(u_i>0\) and v in the fiber interior. At rank-one incidence, a zero u-coordinate or a fiber-boundary point admits a small perturbation outside the positive region. At a higher-incidence point \(Y\subset L_I\), choose a mixed-sign coordinate line \(\ell\subset Y\), write \(Y=\operatorname{span}(\ell,w)\), and perturb to \(\operatorname{span}(\ell,w+tz)\) with \(z\notin L_I\). The perturbed plane has unique intersection line \(\ell\), which cannot come from a nonnegative source. Thus higher-incidence points are not interior either.

This interior is smooth and orientable. Over the contractible positive base, the quotient vector bundle is trivializable. In each fiber the positive rays admit a linear functional strictly positive on them; a smooth partition of unity selects such functionals continuously over the base, because each corresponding dual cone is convex. Their affine hyperplanes identify the polytope interiors with open subsets of an orientable affine four-bundle. This supplies an orientation without requiring that different cyclic configurations be projectively equivalent when \(n>7\).

## New auxiliary region on eight rows

The only new auxiliary geometry beyond the seven-row proof is the following. Take eight ordered positive external rows and split them into two consecutive blocks A and B of size four. Consider

\[
K_{4,4}
=\{\operatorname{span}(a,b):
a\in\Delta(Z_A),\ b\in\Delta(Z_B)\}.
\tag{4}
\]

Its ambient variety is the six-dimensional Richardson variety of planes meeting both four-dimensional spans. The spans intersect in dimension two, since every six external rows are independent. The wedge map from \(\mathbb P^3\times\mathbb P^3\) is birational onto this image.

The map is regular and injective on the **entire closed** positive product. Its source plane is the direct sum of positive lines supported on the two coordinate blocks. Apply (2) in this selected eight-row configuration to each block: the target plane meets each span in precisely one line. These two lines are distinct because Z is injective on the nonnegative source plane. They recover the input and give a regular inverse in a neighborhood of the positive image. Thus the image interior is smooth and orientable, its coordinate facets are its distinct actual boundary facets, and it is regular closed.

Every coordinate facet deletes one of the eight rows and is a seven-row \(3|4\) or \(4|3\) product image. These are the positive geometries K proved in [consecutive-facet-closure.md](consecutive-facet-closure.md), with their full recursion. Their forms are the pushforwards of the product-face canonical forms with unit normalization.

For completeness, the no-extra-pole argument is unchanged. A pole valuation of the product simplex form has a coordinate-face center; this follows from the local differential-order estimate in the preceding closure note. The wedge-map base locus is the diagonal of the two-plane intersection. No coordinate face is contained in it, because the two factors have no shared projective vertex. Hence the pushed-forward product form has no poles beyond the noncontracted coordinate facets. Its residues are the established K forms. Normality, rationality, and rational singularities of the Richardson image give uniqueness. Therefore \(K_{4,4}\) is a positive geometry for every positive eight-row configuration.

## Finite horizontal boundary classification

A facet of the fiber cyclic four-polytope is a tetrahedron supported on four rays forming two cyclic adjacent pairs in the ordering (3). Suppose t of those rays are tails. Exactly \(4-t\) exterior columns survive in the corresponding source cell, so its total support has at most

\[
q+4-t\leq8
\tag{5}
\]

labels. The positive boundary region is the compact image of the positroid closure obtained by setting all other w-coordinates to zero. Its dense cell has dimension \((q-1)+3=q+2\), as required. The classification is:

| Case | Closed boundary pair |
| --- | --- |
| Support has at most six labels | Algebraically isomorphic image of a positroid positive geometry, since the corresponding Z-rows are independent |
| q=3, t=0 | Seven-row \(3|4\) product image K |
| q=4, t=0 | Eight-row \(4|4\) product image \(K_{4,4}\) |
| q=4, t=1 | Seven-row three-block region \(R_A\) or \(R_B\) |

The final row has only the two stated possibilities. With three initial tail rays, selecting the middle tail alone cannot give two adjacent pairs: it has neither neighbor selected. Thus the selected tail is \(R_2\) or \(R_4\). Positive rescaling gives respectively \(R_2\equiv-u_1Z_1\) or \(R_4=u_4Z_4\), producing exactly the shared-endpoint product regions \(R_B\) or \(R_A\) on the seven surviving labels. The external labels may have gaps in the original ordering; after deleting the zero columns they form the same ordered seven-row problem. Their six-minors remain positive.

Every entry in the table is therefore a full positive geometry. This step uses the four-ray tetrahedral facet, rather than an arbitrary interior triangulation simplex; the latter can involve more labels and would not give this reduction.

## Vertical boundary classification

For \(n\geq7\), every base-coordinate facet has a full four-dimensional limiting fiber.

* At \(u_1=0\), retain the ray \(R_2/u_1\equiv-Z_1\); at \(u_q=0\), retain \(R_q/u_q=Z_q\). The limiting pair is \(F_{n,q-1}\) for the shorter endpoint interval, after twisted cyclic relabeling where necessary.
* At \(u_i=0\) with \(1<i<q\), positivity forces source column i to be zero. Two adjacent tail rays coalesce. After deleting that column, the limiting pair is \(F_{n-1,q-1}\) for the shortened interval in the reduced positive external matrix. The fiber has \(n-2\) distinct positive rays.

These are equalities of closed regions: the generic rank-one limits have the displayed parametrizations, while their full closures are the compact images of the corresponding interval positroid closures. Loop deletion persists under closure. The higher-incidence portions are already contained in those closures by (2) and the positroid closure theorem.

There are no other first boundaries. Over the open base the boundary is precisely the polytope boundary. A subset projecting to base codimension at least two has dimension at most \(q+1\), whereas a boundary divisor has dimension \(q+2\). The incidence resolution has no exceptional divisors. Thus simultaneous base degeneration and higher incidence cannot contribute another codimension-one boundary.

The case \(n=6\) is used as an established base case instead of applying this classification: Z is invertible and the pair is a positroid positive geometry. In particular, when an internal base degeneration at \(n=6\) leaves only four fiber rays, the fiber loses dimension and is not a new boundary divisor. The induction below never invokes an undefined five-row \(m=4\) amplituhedron.

## Uniform vertical-pole lemma

The remaining issue in (1) is to rule out a pole over a noncoordinate complex divisor in the base. This can be done uniformly for arbitrary n and every positive Z.

Choose any four rays from (3), of which t are tails at indices \(a_1<\cdots<a_t\). Dependence of these four quotient rays is equivalent to

\[
\ell\wedge R_{a_1}\wedge\cdots\wedge R_{a_t}
\wedge Z_{j_1}\wedge\cdots\wedge Z_{j_{4-t}}=0.
\tag{6}
\]

Replace the nested tails by disjoint block sums. The first \(t+1\) vectors become

\[
H_s=\sum_{i\in B_s}u_iZ_i,
\]

where the nonempty consecutive blocks \(B_0,\ldots,B_t\) partition \([1,q]\). Modulo the \((4-t)\)-dimensional span of the selected exterior rows, they lie in a space of dimension \(t+2\). Every singleton block supplies just its coordinate factor \(u_i\). After removing those factors, the following list exhausts the possibilities because \(q\leq4\):

1. **t=0.** There is one linear block sum. If q≥2 its projection modulo four exterior rows has rank two, because any two inside rows together with those four rows are independent. Its component linear forms have no common divisor. For q=1 only the coordinate factor occurs.
2. **t=1 with a singleton block.** After removing the singleton factor, the variable block projects modulo the singleton row and three exterior rows. If its size is at least two the projection has rank two, again by independence of every six original rows. The component linear forms have no common divisor. A second singleton leaves a nonzero constant wedge.
3. **t=1 with block sizes 2 and 2.** Modulo three exterior rows, the two projected two-planes are distinct planes in a three-space, meeting in a line. Each projection has rank two and their sum has rank three; both facts follow from the same six-row independence. Choose coordinates in which the two vectors are \(ae_1+be_2\) and \(ce_2+de_3\). Their wedge has components \(ac,ad,bd\), whose greatest common divisor is one. The changes from each pair of u-coordinates to its two displayed coefficients are invertible.
4. **t=2.** Apart from singleton factors, at most one block has size two. Modulo the two singleton rows and two exterior rows its projection has rank two, because these six rows are independent. Thus its component linear forms have no common divisor. With three singleton blocks the remaining wedge is a nonzero constant.
5. **t=3.** All four blocks are singletons; after their coordinate factors the wedge of five distinct Z-rows is nonzero and constant.

Consequently the components of (6) have no common irreducible factor except coordinate factors \(u_i\). Equivalently, no four quotient rays become dependent at the generic point of a noncoordinate prime divisor in the base. This conclusion requires no transversality assumption beyond the six-row independence already implied by positivity.

Compute the fiber form by any fixed cyclic triangulation into four-simplices. In each simplex form, the denominator factors are its five four-ray facet brackets, and its five-ray determinant occurs to the fourth power in the numerator. The lemma shows that none of those facet brackets vanishes identically in the fiber variable over a noncoordinate base divisor. A vanishing five-ray determinant alone gives a numerator zero, not a pole. Thus there is no noncoordinate vertical pole. Spurious horizontal triangulation poles cancel over the function field of the base, because they cancel for every positive base point and the corresponding rational identity extends algebraically.

At an endpoint coordinate divisor choose the rescaled nonzero rays described above. The limiting configuration remains strictly positive, so the fiber form is regular in the base normal parameter. At an interior coordinate divisor exactly two neighboring vertices coalesce, and the remaining distinct configuration is strictly positive. A fixed triangulation has a finite limit: a simplex containing both colliding vertices has determinant of order one, four numerator powers, and at most three denominator factors of order one, hence its form tends to zero. The surviving nondegenerate simplices triangulate the limiting polytope and sum to its canonical form. Their interiors cannot overlap in the limit, since any common interior point would persist in both original simplices for sufficiently small positive parameter. Thus the fiber form has no pole at any coordinate divisor either, and its limiting form is exactly the one claimed in the vertical-boundary classification.

It follows that (1) has only the simple poles of the base form and the horizontal polytope facets. Since the incidence morphism is small, the same is true as a rational form on \(X_I\).

## Unit residue and induction

The source positroid form on the dense cell, in the gauge \(u_1=b_n=1\), is

\[
\bigwedge_{i=2}^{q}\frac{du_i}{u_i}
\wedge\bigwedge_{a=2}^{q}\frac{dd_a}{d_a}
\wedge\bigwedge_{j=q+1}^{n-1}\frac{db_j}{b_j}.
\tag{7}
\]

This follows from the positive \(\operatorname{Gr}(2,q+1)\) cyclic-minor formula after contracting the exterior parallel block: its coordinate Jacobian is \(\prod u_i\), its cyclic-minor denominator is \(\prod u_i^2\prod d_a\), and successive-difference coordinates have determinant one. Restoring the parallel-column ratios gives the remaining logarithmic factors, equivalently by consecutive positroid residues.

A horizontal fiber residue of (1) is the base simplex form wedged with the tetrahedron form on its four surviving coefficients. It is also the unit iterated w-coordinate residue of (7). For a support of at most six labels, the map is an actual ambient isomorphism, so this is the canonical boundary form. For seven-row R and K, and eight-row \(K_{4,4}\), it is exactly the product form used in their proofs. Hence every horizontal residue is the canonical form of its entire closed boundary pair, with unit normalization.

At an endpoint base facet, the residue of the base simplex form and the strictly positive limiting fiber give (1) for \(F_{n,q-1}\). At an interior base facet, the coalescence limit gives (1) for \(F_{n-1,q-1}\). Both statements use the induced orientations. They identify rational forms on the full boundary varieties by equality on their dense incidence charts.

For n=6 the theorem is the established positroid theorem under an invertible external map. For q=1 and every n≥6 it is the cyclic four-polytope on the remaining n−1 signed external rays. Now induct on q, simultaneously for all n≥7. Every vertical boundary has smaller q, with n or n−1≥6; every horizontal boundary is one of the independently established finite-support geometries. The form (1) has precisely their simple poles and canonical residues. It is nonzero because an endpoint residue is nonzero. The absence of regular top forms on the normal rational Schubert variety gives uniqueness. All first-boundary pairs are already full positive geometries, so their recursive residues continue to the oriented values \(\pm1\). This completes the proof.

## Scope

The theorem resolves all consecutive-four facets for rank two, uniformly in n. It also supplies their complete interval boundary family. It does not assert that arbitrary noninterval incidence intersections have the same compactification. The accompanying [strict gluing theorem](rank-two-gluing.md) handles separated-pair facets for generic external data; [ambient extension](facet-extension.md) then supplies the top form. Their assembled conclusion is the [rank-two theorem](../output/rank-two-theorem.md).
