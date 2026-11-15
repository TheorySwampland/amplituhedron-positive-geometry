# Closure of the consecutive facet for k=2, n=7

Status: complete proof by the current derivation, 2026-11-15; **independent review pending**. This note proves the positive-geometry statement for the consecutive-four facet in the seven-point rank-two case, including its recursive boundary. It does not establish the general research proposition. The construction builds on [consecutive-facet.md](consecutive-facet.md), [interval-incidence.md](interval-incidence.md), and the established positive geometry of positroid varieties and projective polytopes.

## Statement

Fix positive external data \(Z\in\mathbb R^{7\times6}\), write \(\mathcal A=\mathcal A_{7,2,4}(Z)\), and, for \(1\leq q\leq4\), put

\[
L_q=\operatorname{span}(Z_1,\ldots,Z_q),\qquad
X_q=\{Y\in\operatorname{Gr}_{\mathbb C}(2,6):Y\cap L_q\ne0\},
\qquad S_q=\mathcal A\cap X_q(\mathbb R).
\]

**Theorem.** Each pair \((X_q,S_q)\) is a positive geometry. The same statement holds after a twisted cyclic relabeling. In particular, \((D_{1234},\mathcal A\cap D_{1234})\) is a positive geometry.

The canonical form, on the rank-one incidence chart, is

\[
\omega_q=\Omega_{\Delta^{q-1}}(u)\wedge\Omega_{P_q(u)}(v),
\tag{1}
\]

where \(P_q(u)\) is the cyclic four-polytope with six rays described below. The wedge uses any lift of the relative fiber form; changing the lift by a base differential does not change (1).

## Incidence closure

Consider the smooth incidence variety

\[
E_q=\{(\ell,Y):\ell\subset L_q,\ \ell\subset Y\}
\longrightarrow X_q.
\]

It is a \(\mathbb P^4\)-bundle over \(\mathbb P^{q-1}\), of dimension \(q+3\). The map is an isomorphism where \(\dim(Y\cap L_q)=1\). Its exceptional locus lies over \(Y\subset L_q\), and has dimension \(2q-3\) when \(q\geq2\), hence codimension \(6-q\geq2\) in \(E_q\). For \(q=1\) there is no exceptional locus. Thus every prime divisor of \(X_q\) is seen on this incidence model.

The interval-incidence lemma gives

\[
\dim(CZ\cap L_q)=\dim(\operatorname{rowspan}(C)\cap\mathbb R^{[1,q]}).
\tag{2}
\]

Consequently the nonnegative inverse image of \(S_q\) is exactly the rank-two positroid closure whose exterior columns \(q+1,\ldots,7\) have rank at most one. Its dense cell has all columns nonzero, singleton parallel classes \(1,\ldots,q\), and one exterior parallel class. This is a single cyclic-interval rank condition. The usual positroid closure theorem therefore makes this nonnegative inverse image the closure of that cell. The amplituhedron map is continuous on the compact nonnegative Grassmannian, so \(S_q\) is the closure of the image of the dense cell. There are no additional lower-dimensional components to append.

On the dense cell choose rows

\[
C=\begin{pmatrix}
u_1&\cdots&u_q&0&\cdots&0\\
0&u_2s_2&\cdots&u_qs_q&b_{q+1}&\cdots&b_7
\end{pmatrix},
\]

with \(u_i>0\), \(s_1=0\), successive differences \(d_a=s_a-s_{a-1}>0\), and exterior \(b_j>0\). The two row scalings make \(u\in\mathbb P^{q-1}_{>0}\) and

\[
w=(d_2,\ldots,d_q,b_{q+1},\ldots,b_7)\in\mathbb P^5_{>0}.
\]

For fixed u the image of the second row modulo \(\ell=\sum_{i=1}^qu_iZ_i\) is the positive span of

\[
Q_q(u)=(R_2,\ldots,R_q,Z_{q+1},\ldots,Z_7),
\qquad R_a=\sum_{i=a}^qu_iZ_i.
\tag{3}
\]

There are six rays in the five-dimensional quotient. All ordered five-minors are positive, by the nested-tail wedge argument in the preceding note. Thus their projective convex hull \(P_q(u)\) is a cyclic four-polytope. Its interior has strictly positive coefficient representatives w, and (2) makes every such image a rank-one incidence point. Conversely every interior image on this chart has this description. The incidence lift of \(S_q\) is the compact closure of this family in \(E_q\).

## Smooth interior and regular closure

The technical real-region hypotheses of the positive-geometry definition hold for the pairs used here. Each region is compact and semialgebraic, and is the closure of the explicitly parametrized open region: for \(S_q\) this follows from the source positroid closure, for K from its compact positive product, and for R from the compact closure of its graph.

For \(S_q\), its interior is exactly the rank-one incidence locus with all \(u_i>0\) and v in the fiber-polytope interior. On rank-one incidence the recovered line is regular; changing a zero u-coordinate slightly to the negative side excludes a base-boundary point from the interior. At an interior base point the analogous assertion is the ordinary boundary property of the full-dimensional fiber polytope. A higher-incidence point \(Y\subset L_q\) is also not interior: every real two-plane in the q coordinate directions contains a line \(\ell\) having both positive and negative coordinates. Write \(Y=\operatorname{span}(\ell,w)\) and perturb it to \(Y_t=\operatorname{span}(\ell,w+tz)\) with \(z\notin L_q\). Then \(Y_t\cap L_q=\ell\), so \(Y_t\notin S_q\), since a nonnegative source rank-one supported line has coordinates of a common weak sign. Thus points outside \(S_q\) occur arbitrarily close to Y. The stated interior is smooth on the incidence chart and orientable: a positive five-ray frame and its positive circuit coefficients give a continuous trivialization of the fiber polytope over the contractible simplex interior.

For K the two recovered input lines remain unique on the entire closed positive product, so the image interior is exactly the product interior; small sign changes of a zero coordinate exclude its boundary points from the interior. For \(R_A,R_B\), the same argument applies wherever the recovered lines are distinct. The remaining positive points lie among planes containing the shared vertex \(Z_i\): source incidence ranks show that failure of either unique line, as well as a limit from the product base locus, has this property. Such a point is not interior either. To see this, write a nearby such plane as \(\operatorname{span}(Z_i,w)\) with \(w\notin A\cup B\), where A and B are the two four-plane spans. Decompose \(w=b-a\), with \(a\in A,b\in B\). Adding the same vector \(\lambda x\), for \(x\in(A\cap B)\setminus\mathbb R Z_i\), to a and b preserves w and allows one nonshared A-coordinate of a to be negative. The planes \(\operatorname{span}(Z_i+ta,Z_i+tb)\) then tend to the chosen plane, have distinct uniquely recovered lines for nonzero sufficiently small t, and are outside R because the first recovered line has a negative coordinate. Approximation of w handles \(w\in A\cup B\) as well. Therefore the R interior is precisely its positive product interior, which is smooth and oriented by the regular inverse. These arguments identify the actual interiors, rather than merely exhibiting a smooth dense open subset.

## A product-image lemma

The proof needs two auxiliary positive regions, so the following elementary pole argument is recorded explicitly.

Let T be a product of projective spaces, equipped with its product of standard simplex regions and canonical form \(\Omega_T\). If a divisorial valuation has a pole on \(\Omega_T\), its center on T is a coordinate face. Indeed, at the generic point of a center of codimension c, let r be the number of coordinate boundary divisors through it. If the center is a proper subvariety of their intersection, then \(c-r\geq1\). Choose r boundary coordinates and \(c-r\) further vanishing regular parameters. On a smooth model with local uniformizer t, writing each parameter as a power of t times a unit gives

\[
\operatorname{ord}_t(\Omega_T)
\geq\sum_{\text{additional regular parameters }y}\operatorname{ord}_t(y)-1\geq0.
\tag{4}
\]

The estimate follows because at most one differential factor can supply \(dt/t\); the boundary-coordinate powers cancel their logarithmic denominators. Hence a pole center cannot be a proper subvariety of a coordinate face.

Apply this to the rational wedge map

\[
f:\mathbb P(A)\times\mathbb P(B)\dashrightarrow\operatorname{Gr}(2,6),
\qquad(a,b)\longmapsto\operatorname{span}(a,b),
\tag{5}
\]

where the simplex vertices in each factor are independent. The indeterminacy locus is the diagonal copy of \(\mathbb P(A\cap B)\). A whole coordinate face of the product can lie in that locus only when both factors of the face are points representing the same projective vertex.

Suppose f is birational onto a normal d-dimensional image. Every divisorial pole of \(f_*\Omega_T\) therefore comes either from a noncontracted coordinate facet, or from a valuation centered at one of these shared-vertex points. Any limit plane above a shared vertex \(Z_i\) contains \(Z_i\), because it is the limit of planes containing the first input line. The space of planes containing \(Z_i\) is \(\mathbb P^4\). For \(d\geq6\) such a set cannot be a divisor. If there is no shared vertex, the second possibility does not arise at all.

This proves that the pushed-forward form has no unwanted divisorial poles in the cases below. At a noncontracted coordinate facet the map is generically an isomorphism, so its residue is the pushforward of the product-face canonical form with coefficient one. This argument uses a birational function-field identification and the local order estimate (4), rather than an assumed general pushforward conjecture.

## Auxiliary region with two blocks

Partition the seven cyclic labels into consecutive blocks of lengths three and four. Give the wrapping block the usual twisted cyclic signs when necessary. Form the positive region of planes spanned by one nonnegative line in each block's span. Denote it by K.

The source region is \(\Delta^2\times\Delta^3\). Its two linear spans have dimensions three and four and meet in one line, since every six Z-rows are independent. The complex image is the Richardson variety of planes meeting both spans. To see this, extend these two subspaces to opposite flags; their intersection dimension is the minimal value \(3+4-6=1\). The image is irreducible, normal, rational, and has rational singularities, of dimension five.

On the entire closed positive product, the map is regular and injective. The corresponding source two-plane is the direct sum of its lines on the two coordinate blocks. Equation (2), applied to each cyclic block, shows that its image meets each target block span in precisely one line. Thus the two input lines are recovered uniquely and regularly wherever these ranks are one. In particular they cannot coincide. The image is homeomorphic to the positive product, and its boundary facets are precisely the distinct images of its coordinate facets.

Every such coordinate facet removes one of the seven original labels. On that facet the amplituhedron projection is an algebraic isomorphism: the remaining six external rows are independent. Its image pair is therefore a known positroid positive geometry, in fact the image of the appropriate product of simplices. There is no shared vertex between the two product factors. The product-image lemma proves that \(f_*\Omega_{\Delta^2\times\Delta^3}\) has exactly these simple boundary poles and their canonical residues. Their nonzero residues imply a nonzero form. Uniqueness follows from normality, rational singularities, and rationality of the Richardson image, which imply the absence of regular top forms. Thus K is a positive geometry, including its complete boundary recursion.

## Auxiliary region with three blocks

The only additional regions needed, up to cyclic relabeling, are

\[
R_A=\overline{\{\operatorname{span}(\ell,v):
\ell\in\Delta(Z_1,Z_2,Z_3,Z_4)^{\circ},\quad
v\in\Delta(Z_4,Z_5,Z_6,Z_7)^{\circ}\}},
\tag{6}
\]

and

\[
R_B=\overline{\{\operatorname{span}(\ell,v):
\ell\in\Delta(Z_1,Z_2,Z_3,Z_4)^{\circ},\quad
v\in\Delta(-Z_1,Z_5,Z_6,Z_7)^{\circ}\}}.
\tag{7}
\]

The closures include all limits in the Grassmannian. Their complex ambient varieties are respectively \(D_{1234}\cap D_{4567}\) and \(D_{1234}\cap D_{1567}\). In each case the two four-dimensional spans meet in dimension two. These are the six-dimensional Richardson intersections for opposite flags, hence normal and rational with rational singularities.

Both source products are \(\Delta^3\times\Delta^3\). For (6), the source matrix has three parallel classes \((123)|(4)|(567)\); for (7), they are \((1)|(234)|(567)\), with the displayed cyclic sign. The incidence-rank lemma applied to both four-supports shows that on the positive product interior, and at the generic point of every coordinate facet, the image intersects each four-plane in exactly one line. These two recovered lines give the regular inverse. Thus there is no folding, and each coordinate facet has a distinct image which is an actual boundary facet.

There are eight such facets. Six remove a label that appears in only one factor, so their image pairs are isomorphic to positroid positive geometries after deleting that label. The remaining two are precisely two-block regions K: in (6) remove the occurrence of label 4 from either factor, and in (7) remove one of the two occurrences of label 1. These regions have just been proved positive geometries.

For the six loop facets, the product-face form is the known source positroid form. One direct normalization check is useful: all nonzero Plücker coordinates of these three-class matrices are monomials in the column weights; ratios of weights are recovered as ratios of Plücker coordinates. Thus the product torus coordinates and the source positroid torus have inverse monomial maps, with lattice determinant \(\pm1\). Their logarithmic volume forms agree with unit normalization. For the two K facets the same agreement is the product form used in the preceding proof.

The only positive indeterminacy point of (6) is the shared vertex 4, and that of (7) is the shared projective vertex 1. More generally the complex base locus is the diagonal of the two-plane intersection; its noncoordinate centers give no poles by (4). Limits above the shared vertex lie in the four-dimensional space of planes containing that vertex. They therefore produce no new codimension-one boundary in these six-dimensional images. Taking the closure of the graph makes the limiting region compact. Every codimension-one boundary is already accounted for by a coordinate facet: away from the base locus the inverse is regular on the positive interior, while the basepoint-limit set has dimension at most four.

The product-image lemma now gives a rational six-form with precisely these simple poles and the canonical forms of the eight established facet pairs as residues. Uniqueness follows from the Richardson properties stated above. Hence both \(R_A\) and \(R_B\) are positive geometries, with their complete recursive boundary structure. The proof does not merely use a homeomorphism on their interiors.

## Boundary of the incidence family

Over an interior base point, a cyclic four-polytope with six ordered vertices has nine tetrahedral facets. The complementary two labels of each facet have opposite parity. Therefore the horizontal boundary components of \(S_q\) are indexed by setting two coefficient coordinates of w to zero, one of each parity. The closure of each horizontal component is irreducible, since generically it is a projective hyperplane bundle over the irreducible base.

If at least one of the two zero coefficients is an exterior \(b_j\), its source has a loop at j. The corresponding positive face is the compact image of a positroid closure with that loop, hence is isomorphic to that known positive geometry. The loop persists under closure. The only exceptions are:

* For \(q=3\), both tail coefficients vanish. The image is K for the partition \((123)|(4567)\).
* For \(q=4\), the tail pairs \((d_2,d_3)\) or \((d_3,d_4)\) vanish. The images are respectively \(R_A\) and \(R_B\).

There is no nonloop horizontal exception for \(q=1,2\).

The vertical boundary is over the coordinate facets \(u_i=0\) of the base simplex. At a generic interior-index facet \(1<i<q\), positivity forces source column i to vanish: its first entry is zero, and its minors with the positive neighboring u-columns force its second entry to be both nonnegative and nonpositive. Thus this boundary is again an isomorphic loop-positroid image.

At either endpoint \(u_1=0\) or \(u_q=0\), the limiting pair is \(S_{q-1}\) for the smaller consecutive interval. The projective ray that appears to vanish must be rescaled before taking the limit. At the first endpoint,

\[
R_2\equiv-u_1Z_1\pmod\ell,
\]

so its limiting ray is \(-Z_1\), retained as the new exterior label after twisted cyclic reordering. At the other endpoint use \(R_q/u_q=Z_q\). The other rays become the tails and exterior rows for the smaller interval. This identifies the entire generic endpoint face, including its full cyclic-polytope fiber. Taking compact closures gives exactly \(S_{q-1}\), by the positroid-closure description above. Higher-incidence points are already included by that closure.

These exhaust the first boundary. Indeed, over the open base the fiber has exactly its nine polytope facets. A divisor projecting into the base boundary must project onto a base facet: over codimension at least two its dimension is at most \((q-3)+4=q+1\), below the required \(q+2\). The exceptional locus of \(E_q\to X_q\) also has codimension at least two. There is therefore no additional first boundary from an exceptional incidence fiber or from simultaneous base degeneration.

For \(q\geq2\), the first boundary has nine horizontal components and q vertical components. This count is derived on the incidence model, not inferred from the original physical vanishing patterns.

## Rational form and its poles

Define (1) first over the open base. The fiber form is the ordinary canonical form of a projective polytope, computed for example by its three-simplex triangulation. Its coefficients are rational in u. It therefore defines a rational relative four-form on \(E_q\), and wedging with the simplex base form gives a global rational top form.

For generic u, the only fiber poles are its nine facet hyperplanes. Spurious simplex hyperplanes cancel as rational identities over the function field of the base. It remains to exclude unwanted vertical poles.

Use the corank-one normalization of Z from [corank-one-route.md](corank-one-route.md), so every ordered six-minor is one. Positive row scalings and target linear changes preserve the pairs under discussion. For q=4 use the rescaled rays

\[
(-Z_1,\ u_3Z_3+u_4Z_4,\ Z_4,Z_5,Z_6,Z_7).
\]

Their six ordered five-minors are

\[
u_3(u_1+u_2),\quad u_2+u_3,\quad u_2(u_3+u_4),\quad
u_2u_3,\quad u_2u_3,\quad u_2u_3.
\tag{8}
\]

For q=3 use \((-Z_1,Z_3,Z_4,Z_5,Z_6,Z_7)\); the minors are

\[
u_1+u_2,\quad u_2+u_3,\quad u_2,\quad u_2,\quad u_2,\quad u_2.
\tag{9}
\]

For q=2 the same displayed rays have minors

\[
u_1+u_2,\quad u_2,\quad u_2,\quad u_2,\quad u_2,\quad u_2.
\tag{10}
\]

Away from the coordinate base divisors, no four of the six rays become dependent along a divisor. Such dependence would force both five-minors obtained by adjoining either omitted ray to vanish. In (8)–(10), any pair of noncoordinate vanishing conditions has codimension at least two; all repeated common factors are coordinate factors. A simplex canonical form has its determinant to the fourth power in the numerator and the five facet determinants in the denominator. Thus a divisor where only a five-ray simplex determinant vanishes gives a zero, not a pole, at the generic fiber point. These formulas exclude every noncoordinate vertical pole.

At a generic endpoint base divisor use the nonvanishing rescaled rays above; the limiting six-ray configuration is strictly positive. At a generic interior-index divisor, exactly two neighboring projective rays coalesce and the other five distinct rays remain independent. In a common affine normalization, simplex canonical forms have a finite limit: a simplex containing both coalescing vertices has numerator of order four and at most three vanishing denominator factors, so its form tends to zero; the remaining simplices give the canonical form of the limiting four-simplex. Consequently the fiber form has no pole in the base normal parameter, and its limit is exactly the appropriate smaller polytope form.

For q=2 at \(u_2=0\), replace \(-Z_1\) by the positively proportional ray \(Z_2\) before taking the limit. This is again the strictly positive six-ray endpoint configuration. Thus the only vertical poles of (1) are the simple poles of the base simplex form itself.

The incidence morphism is small, so pushing (1) to \(X_q\) introduces no other prime-divisor poles. The normal Schubert variety \(X_q\) is rational with rational singularities; in particular it has no nonzero regular reflexive top forms. This supplies uniqueness once the residues are identified.

## Residue normalization

For a horizontal boundary, the fiber residue is its tetrahedral canonical form. The resulting residue of (1) is

\[
\Omega_{\Delta^{q-1}}(u)\wedge\Omega_{\Delta^3}(w_{\mathrm{remaining}}).
\tag{11}
\]

This is the canonical form of the corresponding loop image, K, or R region established above. For the loop case, the normalization can be read directly from the source positroid form, without assuming positivity of a projected tile. On the dense source cell, fix \(u_1=b_7=1\). Its canonical form is, up to the common orientation,

\[
\bigwedge_{i=2}^{q}\frac{du_i}{u_i}
\wedge\bigwedge_{a=2}^{q}\frac{dd_a}{d_a}
\wedge\bigwedge_{j=q+1}^{6}\frac{db_j}{b_j}.
\tag{12}
\]

For completeness, contract the parallel exterior columns to one column \((0,1)^T\). On the resulting positive \(\operatorname{Gr}(2,q+1)\), use columns \((1,0)^T\), \((u_i,u_is_i)^T\), and \((0,1)^T\). The coordinate Jacobian contributes \(\prod_{i=2}^qu_i\), while the cyclic-minor denominator contributes \(\prod_{i=2}^qu_i^2\prod_{a=2}^qd_a\). The change from s to its successive differences has determinant one. The exterior parallel-column ratios supply the remaining \(d\log b_j\) factors, equivalently by consecutive positroid residues. This proves (12) with unit normalization. Taking the two w-coordinate residues gives (11). A loop makes its image an actual algebraic isomorphism, preserving this identity through every boundary.

For the nonloop exceptions, (11) is precisely the product form used to prove K or R positive. At a vertical endpoint, the residue of the base form and the strictly positive six-ray limit give the same expression (1) for the smaller \(S_{q-1}\), with its induced orientation. At an interior-index vertical boundary the fiber limit is a four-simplex. Its product with the lower-dimensional base form is the canonical form of the loop positroid image, by the same calculation (12) after deleting the loop label.

Every first-boundary residue is therefore the canonical form of its **entire closed positive boundary pair**, not just its dense interior chart. Each such pair has already been proved positive, either by the induction, the auxiliary product-image arguments, or its algebraic isomorphism to a positroid positive geometry. Their recursive residues consequently continue to the prescribed oriented values \(\pm1\).

## Completion of the induction

For q=1 the pair is the cyclic four-polytope on the six remaining signed external rays, so the theorem holds. Assume it holds for q−1. The first-boundary classification expresses every boundary pair of \(S_q\) as an endpoint copy of \(S_{q-1}\), an isomorphic loop-positroid region, K, or R. All are positive geometries. Formula (1) has only the simple poles just classified and their canonical residues. It is nonzero because an endpoint residue is nonzero. The absence of regular top forms on \(X_q\) gives uniqueness. This is exactly the recursive positive-geometry axiom, completing the induction through q=4.

The proof accounts for the full compactified pair via the source positroid closure and the small incidence model. It does not claim that a dense polytope bundle alone implies positive geometry, nor that component-specific recursive boundaries are recoverable from physical zero signatures alone.
