# Rank-three interval boundary reduction

Status: complete interval theorem after the linked horizontal-family and endpoint-inheritance proofs, 2026-11-15; independent review pending. This note records the closed source, first-boundary reduction, and vertical form control. The independent horizontal theorems and the final assembly are cited below.

The U family is completed by [the closure catalog](rank-three-closure-catalog.md), H₁ by [the five-label gluing theorem](fiber-one-gluing.md), and H₂–H₄ by [the endpoint-height theorem](endpoint-height-gluing.md). [Endpoint inheritance](interval-endpoint-inheritance.md) treats every mixed and wrapping shorter-interval horizontal pair as an actual boundary of an independently proved pair, then completes the ascending q-induction. Thus every interval pair in this note, including the consecutive physical facet, is a positive geometry for every positive external matrix.

## Region and closed source

Let \(Z\in\mathbb R^{8\times7}\) have positive ordered seven-minors. For a cyclic interval I of size \(q\leq4\), set

\[
L_I=\operatorname{span}\{Z_i:i\in I\},\qquad
X_I=\{Y\in\operatorname{Gr}_{\mathbb C}(3,7):Y\cap L_I\ne0\},
\qquad S_I=\mathcal A_{8,3,4}(Z)\cap X_I(\mathbb R).
\]

Reduce to \(I=[1,q]\) by the rank-three twisted cyclic action, which has no column sign in this case. The interval-incidence lemma gives

\[
\dim(Y\cap L_I)=\dim(V\cap\mathbb R^I)
\quad\text{for every nonnegative source }V.
\tag{1}
\]

The nonnegative inverse image of \(S_I\) is consequently the single positroid closure with exterior-column rank at most two. Its dense cell has rank exactly two on the exterior block and a supported line with all q coordinates positive. The usual positroid closure theorem and compactness of the amplituhedron map imply that \(S_I\) is the closure of the image of this cell. This is an exact closed-source description, not an assumption that every raw incidence lift is positive.

The incidence resolution

\[
E_I=\{(\ell,Y):\ell\subset L_I,\ \ell\subset Y\}\longrightarrow X_I
\]

is a \(\operatorname{Gr}(2,6)\)-bundle over \(\mathbb P^{q-1}\), of dimension \(q+7\). The rank-two incidence locus in \(X_I\) has dimension \(2q\); its inverse image has dimension \(2q+1\), hence codimension \(6-q\geq2\) in \(E_I\). The higher rank-three locus has still larger codimension. Thus the resolution is small. The ambient \(X_I\) is a normal rational Schubert variety with rational singularities, so top-form uniqueness is available.

## Dense lower-rank fiber

Write the source rows as

\[
C=\begin{pmatrix}
u_1&\cdots&u_q&0&\cdots&0\\
B_1&\cdots&B_q&B_{q+1}&\cdots&B_8
\end{pmatrix},
\qquad u_i>0,
\]

where each \(B_i\) is a two-vector. Set \(B_1=0\) by row operations and put

\[
d_a=B_a/u_a-B_{a-1}/u_{a-1},\qquad
W=(d_2,\ldots,d_q,B_{q+1},\ldots,B_8).
\]

When the exterior block has rank two, the source equivalence proved in [consecutive-facet.md](consecutive-facet.md) gives

\[
C\geq0\iff W\in\operatorname{Gr}_{\geq0}(2,7).
\tag{2}
\]

In the quotient by \(\ell=\sum u_iZ_i\), the external data are

\[
Q(u)=(R_2,\ldots,R_q,Z_{q+1},\ldots,Z_8),
\qquad R_a=\sum_{i=a}^{q}u_iZ_i.
\tag{3}
\]

All ordered six-minors are positive by the cumulative-block wedge expansion. Therefore the dense rank-one incidence region is the positive simplex base with fiber \(\mathcal A_{7,2,4}(Q(u))\), whose full positive geometry for every positive Q is established in the seven-point theorem.

The positive closure of this family in \(E_I\) is the correct lifted region. It need not equal all pairs consisting of Y and an arbitrarily chosen positive line in \(Y\cap L_I\). The rank-three counterexample in the earlier consecutive-facet note shows that this larger incidence set can contain lines whose reduced W is not nonnegative when the exterior source rank is zero. No conclusion below replaces the closure by that larger set.

## A useful extension of the source equivalence

For rank three, (2) also holds when the exterior block has rank one, as long as it is nonzero. Only q=4 needs an argument. All two-minors of W except \(\det(d_2,d_4)\) are already nonnegative from source minors. If \(d_3\) is not parallel to the exterior direction, the Plücker argument from the preceding note applies. If it is parallel, choose a nonzero exterior vector e. If \(e=\lambda d_3\) with \(\lambda>0\), positivity of \(\det(d_4,e)\), together with \(\det(d_3,d_4)\geq0\), forces \(\det(d_3,d_4)=0\); the source minor on 134 then forces \(\det(d_2,d_4)\geq0\). If \(\lambda<0\), the same argument uses \(\det(d_2,d_3)=0\) and the source minor on 124. If \(d_3=0\), either source sum directly gives the conclusion.

Thus the known failure of fixed-line positivity is confined here to exterior rank zero. It does not create a first divisor: the resulting rank-three incidence locus lies deep in the exceptional set. It remains relevant to closures of child boundary pairs and must not be discarded from their later analysis.

## Vertical first boundary

The endpoint base facets \(u_1=0\) and \(u_q=0\), after retaining respectively the projective rays \(R_2/u_1\equiv-Z_1\) and \(R_q/u_q=Z_q\), are the regularized closed regions \(S_{[2,q]}\) and \(S_{[1,q-1]}\). In the first case the lower-rank cyclic twist changes the retained \(-Z_1\) to \(Z_1\) upon moving it to the last quotient position; this agrees with the sign-free parent rank-three cyclic relabeling.

At an interior base facet \(u_i=0\), take a generic point with exterior rank two. For an inside label \(a<i\), an inside label \(b>i\), and an exterior label j, source positivity gives

\[
u_a\det(B_i,B_j)\geq0,
\qquad -u_b\det(B_i,B_j)\geq0.
\]

Since the exterior vectors span two dimensions, \(B_i=0\). Therefore source column i is a loop. The actual vertical boundary pair, defined by closing this full-dimensional part, is the isomorphic image of the minimal seven-row interval positroid pair \(\mathcal A_{7,3,4}\cap X_{I\setminus\{i\}}\). Its full positive geometry is known because the seven-row external map is invertible. A raw lower-dimensional incidence appendage, if present, is not substituted for this regularized boundary pair.

There is a new feature absent from the rank-two proof. At \(u_i=0\) two adjacent rows of the lower Q coincide. The degenerate lower projection is undefined at the nonnegative coordinate two-plane on those two labels. Indeed, any nonnegative two-plane containing their kernel difference must be that coordinate plane: minors with a column outside the adjacent pair force the latter column to vanish. Any additional limiting image plane contains their common quotient ray, hence belongs to a space of dimension at most four. Such limits cannot form a first divisor in the parent fiber. They explain why one must use regularized first boundaries, not naive evaluation of the degenerate data on every source point.

The case q=1 is completely known: \(S_{\{i\}}\) is the positive \((2,7,4)\) amplituhedron in \(\operatorname{Gr}(2,\mathbb R^7/Z_i)\). Hence endpoint induction begins with a genuine positive geometry.

## Candidate form and vertical pole control

Define the rational form on the incidence chart by

\[
\omega_q=\Omega_{\Delta^{q-1}}(u)\wedge
\Omega_{\mathcal A_{7,2,4}(Q(u))}.
\tag{4}
\]

Its horizontal residues are the base form wedged with the established closed lower-rank facet forms. The following argument controls every vertical prime divisor of (4).

All positive eight-row parent matrices are equivalent by positive row scaling and a target linear transformation. Normalize every ordered seven-minor to one. For q=4, use the quotient rays

\[
(-Z_1,\ u_3Z_3+u_4Z_4,\ Z_4,Z_5,Z_6,Z_7,Z_8).
\]

Their seven ordered six-minors are

\[
u_3(u_1+u_2),\quad u_2+u_3,\quad u_2(u_3+u_4),\quad
u_2u_3,\quad u_2u_3,\quad u_2u_3,\quad u_2u_3.
\tag{5}
\]

For q=3 they are \(u_1+u_2,u_2+u_3,u_2,u_2,u_2,u_2,u_2\); for q=2 they are \(u_1+u_2,u_2,u_2,u_2,u_2,u_2,u_2\). Thus at a generic noncoordinate base divisor exactly one maximal minor vanishes.

Here is a direct no-pole check for that degeneration. Cyclically move the vanishing minor to the first position and normalize the lower matrix to

\[
Q=[I_6;(-\alpha_1,\alpha_2,-\alpha_3,\alpha_4,-\alpha_5,\alpha_6)],
\qquad \alpha_1\longrightarrow0,
\]

with all other \(\alpha_i\) finite and nonzero. Relative to the normalized seven-point form, the diagonal target pullback has Grassmannian Jacobian of order \(\alpha_1^4\), and scales the first-row chart coordinates \((a,b,c,d)\) by \(\alpha_1\), with \((e,f,g,h)\) finite. Each of the six exact terms has order \(\alpha_1^{-4}\): for terms indexed by \(i7\), the denominator has four first-order factors and the normal determinant is a unit; for terms indexed by two labels among 2 through 6, the fourth-power numerator has order four, while the denominator has three order-two and two order-one determinants, of total order eight. After the Jacobian all six terms are regular. The cyclic identity of the established seven-point form makes this argument apply to any one vanishing maximal minor. This excludes every noncoordinate vertical pole in (5).

At endpoint base divisors a nonzero rescaled configuration remains strictly positive, so the lower canonical form has the ordinary smaller-interval limit. At an interior base divisor, [rank-two-collision.md](rank-two-collision.md) proves the exact adjacent-duplicate limit

\[
\Omega_{\mathcal A_{7,2,4}(Q(u))}
\longrightarrow\Omega_{\operatorname{Gr}_{\geq0}(2,6)}
\]

with no pole in the collision parameter. In this family all relevant vanishing maximal minors are linear in \(u_i\) with positive leading coefficient, so the required transverse collision hypothesis holds. Therefore the only vertical poles of (4) are simple base-simplex poles, and their residues are the endpoint candidates or the known seven-row loop boundary forms.

The last normalization can also be checked wholly on the source. The minimal interval positroid pair has a dense chart obtained from \(\operatorname{Gr}_{>0}(2,6)\) by inserting a supported first row and applying successive adjacent positive bridges. Starting with first column \(e_1\), scale the reduced difference columns by \(u_i\), then add \((u_i/u_{i-1})\) times column \(i-1\) to column i. This produces exactly the cumulative-difference matrix above. Each bridge contributes its standard unit \(d\log(u_i/u_{i-1})\); the triangular logarithmic change to the u-coordinates has determinant one. Positive column scalings preserve the Grassmannian canonical form, and their base differentials disappear after wedging the full base form. Hence the source canonical form is the base simplex form wedged with \(\Omega_{\operatorname{Gr}_{\geq0}(2,6)}\), as in the collision limit.

## Fourteen horizontal components

Over every positive interior u, the lower \((2,7,4)\) amplituhedron has fourteen irreducible facet pairs. Their closures give fourteen horizontal first-boundary components of \(S_I\). Different components remain distinct because their restrictions to each generic fiber are different. Base strata of codimension at least two, and the exceptional incidence locus, cannot create another first divisor. Thus \(S_{[1,4]}\) has eighteen first-boundary components: fourteen horizontal and four vertical. The exact rank-three catalog independently gives eighteen maximal ten-dimensional positive image candidates; the argument here explains their roles.

Put \(Q=(R_2,R_3,R_4,Z_5,Z_6,Z_7,Z_8)\) for q=4. The following table identifies all fourteen horizontal regions. Subscripts in the first column refer to the seven quotient labels; parent row labels occur in the other columns.

| Lower support | Parent boundary variety or source condition | Closed-region status |
| --- | --- | --- |
| 1234 | \(\dim(Y\cap L_{12345})\geq2\) | H₁, now proved in [the height-boundary theorem](rank-three-height-boundary.md) |
| 1237 | \(\dim(Y\cap L_{81234})\geq2\) | Cyclic H₁, now proved |
| 2345 | \(D_{1234}\cap D_{3456}\) | Endpoint-pair family H₂, proved |
| 1267 | \(D_{1234}\cap D_{1278}\) | Cyclic H₂, proved |
| 3456 | \(D_{1234}\cap D_{4567}\) | Endpoint-triple family H₃, proved |
| 1567 | \(D_{1234}\cap D_{1678}\) | Cyclic H₃, proved |
| 4567 | \(D_{1234}\cap D_{5678}\) | Two four-block family H₄, proved |
| 2367 | Parent parallel pairs 12 and 56, exterior 5678 of rank at most two | Separated-tail family U; ambient \(D_{1234}\cap D_{3478}\) |
| 1347 | Parent parallel pairs 23 and 67, exterior 5678 of rank at most two | U; ambient \(D_{1234}\cap D_{1458}\) |
| 1245 | Parent parallel pairs 34 and 78, exterior 5678 of rank at most two | U; ambient \(D_{1234}\cap D_{1256}\) |
| 2356 | Parent loop 5 | Known seven-row positroid image |
| 3467 | Parent loop 6 | Known seven-row positroid image |
| 1457 | Parent loop 7 | Known seven-row positroid image |
| 1256 | Parent loop 8 | Known seven-row positroid image |

For the final seven rows the lower separated facet has a source loop at its singleton gap and a parallel pair in its other gap. If that loop is exterior, it is a genuine parent loop and the ambient projection is invertible after deleting the label. If it is a tail \(d_a\), it imposes parent parallel columns \(a-1,a\) instead. The latter three cases cannot be replaced by loop-isomorphic regions.

The displayed H and U regions mean the closure of their full-dimensional positive source images, with the parent-induced orientation. They are not defined by blindly taking the raw intersection of their complex varieties with the entire amplituhedron. Their complex varieties are normal and rational with rational singularities: H₁ is Schubert, and the other entries are the two-divisor components covered by [two-divisor-geometry.md](two-divisor-geometry.md). Their previously separate real recursion and residue obligations are now supplied by the completed H and U theorems.

## Endpoint-block model for H

The seven consecutive lower-fiber facets organize into four types. Let \(a=1,2,3,4\), set \(M=a+4\), and cyclically order the supporting parent interval first. The source contains a distinguished supported two-plane T with:

* first a columns parallel;
* last a columns parallel;
* the \(4-a\) intervening columns singleton classes;
* all other parent columns zero in T.

The rank-two positroid base has dimension six. Its support intervals are respectively

\[
12345,\quad123456,\quad1234567,\quad12345678,
\]

and the cyclic left-end variants \(81234,781234,6781234\). At wrapped lower supports the supported lower line has the corresponding cyclic sign change. Rotate the **parent** rank-three ordering to put the displayed support first, and orient T using the minors with an exterior column; then T is nonnegative in this order. Treating all wrapped lower coefficients as positive in the original order would give the wrong base.

The dense T-base is recoverable from Y. For \(M\leq6\), it is the two-plane \(Z^{-1}(Y)\cap\mathbb R^{[1,M]}\). For \(M=7\), delete the exterior row, identify Y with its three-plane in these seven source coordinates, and take the span of the two kernel lines of restriction to the endpoint triples. For \(M=8\), recover the two lines \(Y\cap L_{1234}\) and \(Y\cap L_{5678}\), and pull each back in its four-label block. These constructions are rational and unique on the respective dense rank loci.

The residual third-row positivity is an exact cone of heights on an ordered rank-two configuration. In coordinates \(T_i=u_i(1,t_i)\), the endpoint slopes repeat a times and the middle slopes are strictly increasing. Modulo affine functions of t, the height cone has

\[
(a-1)\text{ prefix indicators}
\ +\ (4-a)\text{ interior hinges}
\ +\ (a-1)\text{ suffix indicators},
\]

namely \(a+2\) generators. Together with the \(4-a\) exterior coefficients there are exactly six rays in the five-dimensional quotient by TZ. The derivation and exact symbolic coefficient certificate in [rank-three-boundary-geometry.md](rank-three-boundary-geometry.md) prove that all ordered five-minors of these six quotient rays are positive. Thus each H has a genuine dense cyclic-four-polytope fiber \(C_{6,4}\) over this six-dimensional base.

The base itself is a known positive geometry. For \(M\leq7\), the external map on its support is injective, so it is an isomorphic positroid image. For \(M=8\), it is the product image of positive lines on two four-label blocks in \(\operatorname{Gr}(2,7)\). The two four-spans meet in one line; the positive product has a regular recovered-line inverse. Every coordinate facet deletes a row and is an isomorphic product geometry. The product pole-center argument has no shared coordinate vertex and gives its full positive geometry, exactly as in the earlier two-block construction with ambient dimension adjusted to seven.

The **total** H₁ positive geometry is proved through all base degenerations and polytope-fiber boundaries in [rank-three-height-boundary.md](rank-three-height-boundary.md). The [endpoint-height theorem](endpoint-height-gluing.md) now completes H₂, H₃, and H₄. These proofs supply the entire closed recursive pairs; the dense height cones alone would not do so.

For shorter q, the nonwrapping endpoint-block cases have endpoint lengths

\[
a=q-t,\qquad b=4-t,
\qquad t\text{ intervening singleton classes},
\qquad M=q+4-t,
\quad0\leq t\leq q-1.
\tag{6}
\]

The base dimension is \(q+2\). There are \((a-1)+t+(b-1)=M-2\) height generators and \(8-M\) exterior coefficients, again totaling six. The four symmetric q=4 cases are certified as above. The analogous coefficient test also succeeds for the asymmetric cases in (6), but **this list is not exhaustive for q≤3**. The q=1 case is already a facet of the established lower-rank \((2,7)\) geometry.

### Correction: a wrapping base class

The original reduction incorrectly treated (6) as the complete shorter-q list. A wrapped lower interval can include exterior labels on both sides of the supported parent interval. For parent support 234, the quotient order is \((R_3,R_4,Z_5,Z_6,Z_7,Z_8,Z_1)\). Its consecutive support 7123 gives a supported two-plane T on labels 12345 with cyclic base condition \(\Delta_{15}(T)=0\). This is a parallel class wrapping across the endpoints of the five-label block; putting that class at one endpoint would move the exterior labels 678 between the other base labels. Consequently it is not the ordinary affine endpoint-parallel model (6) in the fixed parent ordering.

This is a correction to the finite auxiliary classification, not a counterexample to positive geometry. The q=4 list of seven consecutive horizontal components remains valid. The new cyclic base class has an exact height cone with three ordered slope gaps; its six quotient rays are strictly positive. The derivation and certificate are recorded in [rank-three-height-closure.md](rank-three-height-closure.md). It must be included when closing the smaller-q induction, together with any further classes generated by boundary operations.

## Completion

The source closure, vertical first boundaries, and vertical divisorial pole control for (4) were established above. The remaining obligations are now met as follows:

1. H₁–H₄ are full positive geometries, including base degenerations and polytope-fiber boundaries. The endpoint-inheritance theorem supplies every shorter-q horizontal pair, including wrapping cases, through actual boundary recursion rather than the incomplete list (6).
2. The U recursion is independently complete. This proves the three q=4 parallel-pair regions; their smaller-q counterparts inherit positive geometry by the same endpoint argument. The balanced facet is not used circularly to prove a boundary required by its own construction.
3. [Endpoint-height unit normalization](endpoint-height-unit.md) and the source-bridge comparison in [endpoint inheritance](interval-endpoint-inheritance.md) identify every q=4 horizontal canonical form with the residue of (4). Transverse endpoint residue commutation gives the corresponding unit forms for smaller q, with the induced orientation signs.

The ascending q-induction begins at the known \(S_{\{i\}}\). Every first residue of (4) is now canonical; the normal Schubert ambient and top-form uniqueness complete the interval theorem. In particular, every consecutive-four physical facet in the $(3,8)$ family is a positive geometry for every positive external matrix. [Rank-three assembly](rank-three-assembly.md) then combines all twenty facets into the ambient theorem.
