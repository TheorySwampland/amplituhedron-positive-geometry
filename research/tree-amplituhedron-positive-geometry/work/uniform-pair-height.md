# Uniform pair-support height theorem

For \(n=k+5\), choose \(k-1\) disjoint cyclic supports, each of size one or two. Their closed rank-\(k\) amplituhedron incidence image is a positive geometry for every positive external matrix. If \(p\) supports are pairs, then \(0\leq p\leq6\), the image has dimension \(p+4\), and its dense form is the product of \(p\) segment forms and a cyclic four-polytope form.

The complete recursion has \(2p\) endpoint boundaries and nine tetrahedral boundaries. Every nonloop tetrahedron has a dual rank-three core on four parallel classes, so all its descendants are covered by dual-laminar normality. The six-pair case requires one complex base blowup, whose exceptional image has codimension two and no positive points.

Status: complete current derivation, 2026-11-15; independent review pending. This is a uniform closed family in every rank, not the full higher-rank amplituhedron theorem. It does not replace or extend the separate [one-three-label-support theorem](rank-four-three-block-recursion.md).

## Statement

Let \(Z:\mathbb R^{k+5}\to E=\mathbb R^{k+4}\) have positive ordered maximal minors. Choose pairwise disjoint cyclic intervals

\[
I_1,\ldots,I_{k-1},\qquad |I_j|\in\{1,2\}.
\]

For \(k=1\), the list is empty. Put

\[
p=\#\{j:|I_j|=2\},\qquad
\Sigma=\{V\in\operatorname{Gr}(k,k+5):V\cap E_{I_j}\ne0\text{ for all }j\},
\]

\[
X=\{Y\in\operatorname{Gr}(k,E):Y\cap L_{I_j}\ne0\text{ for all }j\},
\qquad L_I=\operatorname{span}Z_I.
\tag{1}
\]

The theorem concerns reduced varieties. Then

\[
Q=\Sigma_{\geq0}Z
=\mathcal A_{k+5,k,4}(Z)\cap X
\tag{2}
\]

and \((X,Q)\) is a positive geometry. It has dimension \(p+4\) and exactly \(2p+9\) first boundary pairs. On the unique-witness chart its canonical form is

\[
\Omega_Q=
\bigwedge_{j=1}^{p}\Omega_{\Delta^1}(a_j)
\wedge\Omega_{C_{6,4}(a)}.
\tag{3}
\]

The orientation is induced from the positive source. Every residue has the recursively required unit normalization.

There can be at most six pairs: the supports use \(k-1+p\) of the \(k+5\) labels. The proof reduces the theorem to the seven core cases \(p=0,\ldots,6\).

## Singleton contraction

Let \(S\) be the union of the singleton supports. Its cardinality is \(k-1-p\). Every source contains the coordinate space \(E_S\), and every target contains \(L_S\).

Put the coloop rows \(e_s\), ordered increasingly, first in a source basis, and write \(C'\) for the remaining rows after deleting the \(S\)-columns. For \(i\notin S\), define

\[
\sigma_i=(-1)^{|\{s\in S:s>i\}|},\qquad
C^-_i=\sigma_iC'_i,\qquad
Z^-_i=\sigma_i[Z_i]\in E/L_S.
\tag{4}
\]

The product of these signs cancels the sorting sign obtained by prepending the indices \(S\). Hence \(C^-\) is nonnegative, and \(Z^-\) has strictly positive ordered maximal minors. The two sign factors cancel in the matrix product.

This identifies the original closed pair with the core problem

\[
(k,n)=(p+1,p+6),\qquad \dim E=p+5,
\tag{5}
\]

with \(p\) paired supports and \(6-p\) exterior labels. Removing singletons does not break adjacency of any pair. The source and external cyclic twists both have sign \((-1)^p\), so a simultaneous twisted cyclic rotation handles a pair crossing the chosen cut.

Contraction is an algebraic isomorphism on the fixed-coloop locus and preserves canonical forms with the induced orientation. It is therefore enough to prove the core theorem.

## Core source and height cone

Choose a cyclic cut outside pair interiors and order the pairs \(I_1<\cdots<I_p\). When \(p=6\), every label belongs to a pair, but a cut between pairs is still available.

Choose a nonnegative witness \(a_q\) on each pair, normalized by \(a_{q,L}+a_{q,R}=1\). The source has rows \(a_1,\ldots,a_p,h\). Define

\[
\epsilon_q=(-1)^{p+q},\qquad
F_q=\epsilon_q(-a_{q,R}e_{q,L}+a_{q,L}e_{q,R}).
\tag{6}
\]

For an exterior label \(i\), let \(g(i)\) be the number of preceding pairs and set

\[
F_i=(-1)^{p-g(i)}e_i.
\tag{7}
\]

There are six height rays in total. Order them along the source labels, placing a paired ray at its pair's second label.

Every potentially nonzero maximal source minor selects one label from each pair and one additional label. If the additional label is exterior, its inequality is

\[
(-1)^{p-g(i)}h_i\geq0.
\]

If a pair is doubled, the inequality is

\[
\epsilon_q(a_{q,L}h_{q,R}-a_{q,R}h_{q,L})\geq0.
\tag{8}
\]

The other selected witness coefficients are nonnegative factors. Thus all source minors are nonnegative exactly when

\[
h\equiv\sum_{j=1}^6\kappa_jF_j
\pmod{\operatorname{span}(a_1,\ldots,a_p)},
\qquad \kappa_j\geq0.
\tag{9}
\]

For a pair,

\[
\kappa_q=
\frac{\epsilon_q(a_{q,L}h_{q,R}-a_{q,R}h_{q,L})}
{a_{q,L}^2+a_{q,R}^2}.
\]

The six ray classes are a basis of the six-dimensional source quotient at every closed positive base point. Hence

\[
[0,1]^p\times\Delta^5\longrightarrow\Sigma_{\geq0}
\tag{10}
\]

is a continuous rank-\((p+1)\) map. It is surjective: a unique supported line on an adjacent pair has coefficients of one sign; if the whole pair plane lies in a source, any nonnegative line in it may be chosen. The minor calculation then supplies (9).

The interior of (10) parametrizes the dense positroid cell. Its compact image is the full closed source. The source is an irreducible positroid variety: the pair incidences are cyclic interval rank conditions, and their independent-witness incidence in the source is a projective bundle over \((\mathbb P^1)^p\). Its dimension is \(p+5\).

## Six positive quotient rays

Let

\[
\lambda_i=(-1)^{i-1}\Delta_{[p+6]\setminus i}(Z)
\tag{11}
\]

span the external kernel. Its coefficient modulo the witnesses on a pair ray is

\[
c_q=
\frac{\epsilon_q(a_{q,L}\lambda_{q,R}-a_{q,R}\lambda_{q,L})}
{a_{q,L}^2+a_{q,R}^2},
\tag{12}
\]

and on an exterior ray it is \(c_i=(-1)^{p-g(i)}\lambda_i\). Adjacent kernel entries have opposite signs, so no coefficient vanishes on the closed positive base.

At ray position \(j\),

\[
\operatorname{sgn}(c_j)=(-1)^{p+j-1}.
\tag{13}
\]

The source basis \(S=(a_1,\ldots,a_p,F_1,\ldots,F_6)\) has determinant

\[
\det S=\prod_{q=1}^p(a_{q,L}^2+a_{q,R}^2)>0.
\]

For a pair, its local determinant sign \((-1)^{p+q}\) cancels the row-order sign \((-1)^{p-q}\). The exterior sign in (7) cancels its row-order sign in the same way.

Whenever the target witness span \(T\) has dimension \(p\), cofactor expansion gives

\[
M_{\widehat j}=(-1)^{p+j-1}\det(S)c_j>0
\tag{14}
\]

for the ordered quotient five-minor omitting ray \(j\). Thus every closed positive fiber is \(C_{6,4}\).

### A fixed positive fiber model

There is a useful global real trivialization. In the source let \(H_0\) be spanned by the kernel restriction \(\lambda|_{I_q}\) on each pair and by every exterior coordinate vector. These are six independent vectors, and \(K=\ker Z\subset H_0\). Therefore

\[
S_0=ZH_0\subset E
\]

is a fixed five-plane.

A nonnegative pair witness is independent of its alternating-sign kernel restriction. Consequently

\[
\mathbb R^{p+6}
=\operatorname{span}(a_1,\ldots,a_p)\oplus H_0,
\qquad E=T\oplus S_0
\tag{15}
\]

at every closed positive base point. The six height rays project to fixed projective points of \(\mathbb P(S_0)\), with positive base-dependent scalings. Their convex hull is one fixed \(C_{6,4}\).

Thus the full positive incidence model is \([0,1]^p\times C_{6,4}\), mapped by

\[
(a,\ell)\longmapsto Y=T(a)\oplus\ell.
\tag{16}
\]

A pair witness is nonunique precisely at the corresponding pair-vertex of the fiber polytope. At that vertex the relevant segment coordinate collapses. All other base coordinates remain recoverable. These exceptional images have dimension \(p-1\), hence codimension five in the \(p+4\)-dimensional image.

## Complex geometry for at most five pairs

For \(p\leq5\), the \(2p\) selected external rows are independent. The witness span map on \(B=(\mathbb P^1)^p\) is everywhere defined. Its tautological rank-\(p\) bundle gives a smooth rational resolution

\[
\mathbb P_B(E/\mathcal T)\longrightarrow X
\tag{17}
\]

with fiber \(\mathbb P^4\). It is generically one-to-one. The only nonunique-witness images have dimension at most \(p-1\), as a doubled pair plane and the other \(p-1\) lines already determine \(Y\).

Every plane meeting all pair spaces has independent witnesses, so (17) covers the entire incidence locus \(X\), not just one component.

## The sixth pair

For \(p=6\), the core source vector space has dimension twelve and the external target vector space has dimension eleven. Let \(K_q\) be the source kernel restriction on pair \(q\), and put \(k_q=ZK_q\). Then

\[
k_1+\cdots+k_6=0,\qquad
S_0=\operatorname{span}(k_1,\ldots,k_6),\quad\dim S_0=5.
\tag{18}
\]

Any five \(k_q\) are independent. The complex witness span drops rank only at the single base point

\[
P=([K_1],\ldots,[K_6])\in(\mathbb P^1)^6.
\]

This point is outside the closed positive base.

Choose pair complements \(N_q\), write the local witnesses as \(K_q+t_qN_q\), and choose a target decomposition \(E=S_0\oplus\operatorname{span}(n_1,\ldots,n_6)\), where \(n_q=ZN_q\). The witness matrix is

\[
[K_0\mid\operatorname{diag}(t_1,\ldots,t_6)],
\tag{19}
\]

where \(K_0\) has rank five and every five-row minor is nonzero. The maximal minor using all five \(S_0\)-columns and the \(n_q\)-column is a nonzero multiple of \(t_q\). Hence the Plücker base ideal is exactly \((t_1,\ldots,t_6)\).

It follows that \(\operatorname{Bl}_P B\) resolves the span map. Its exceptional \(\mathbb P^5\) parametrizes exactly the six-planes

\[
S_0+\mathbb C\left(\sum_qt_qn_q\right).
\]

The resulting \(\mathbb P^4\)-bundle is a smooth rational resolution of the target. Its exceptional divisor maps onto

\[
C=\{Y\in\operatorname{Gr}(7,11):S_0\subset Y\}
\cong\operatorname{Gr}(2,6),
\tag{20}
\]

which has dimension eight, versus target dimension ten. Its generic fiber is \(\mathbb P^1\).

This also proves that the entire raw incidence locus is the image closure. If its six witness lines are independent, the ordinary incidence model applies. If they are dependent, they are exactly the kernel-restriction lines, so \(Y\supset S_0\); choosing a six-plane between \(S_0\) and \(Y\) gives a point of the exceptional resolution.

The whole center (20) avoids the amplituhedron. If \(Y=VZ\) were positive and contained \(S_0\), exact pair-incidence preservation would lift each \(k_q\) uniquely to \(K_q\in V\cap E_{I_q}\). Then \(\lambda=\sum_qK_q\in V\), contradicting rank preservation of the positive amplituhedron map.

Other complex incidence ambiguities cannot create a first divisor. If two pair planes lie in \(Y\), the preimage \(Z^{-1}Y\) has dimension eight and is forced to be their four-dimensional sum plus the other four witness lines; containing \(K\) forces those four witnesses to be the kernel restrictions. Thus \(Y\) lies in (20). Outside that center, at most one pair is doubled. The other five lines determine a family of dimension at most five; their simultaneous kernel value adds only a four-dimensional family. These loci have codimension at least five.

## Normality and real boundary

For every \(p\), the source pair-incidence conditions are disjoint supported-intersection bounds. The [dual-laminar image theorem](dual-laminar-image.md) therefore proves normality and rational singularities of the complex image. The preceding incidence arguments identify that image with all of \(X\). The rational resolutions (17)–(20) give

\[
H^0(X,\omega_X)=0.
\tag{21}
\]

Equality (2) follows from exact interval-incidence preservation.

The positive map (16) is injective and immersive away from the pair-vertex loci. To see immersion, a variation of witness \(q\) gives a nonzero multiple of \(k_q\) modulo the height line. Its tangent map is evaluated on that witness summand, independently of the other witnesses. It vanishes only if the height line is \([k_q]\). Fiber variations have the separate height-line domain. This also describes the only positive contractions.

The image interior is exactly the product of the open cube and the polytope interior. Base endpoints and polytope facets have nearby outside perturbations. At a doubled pair choose a mixed-sign line in that pair plane and perturb the remaining direction while retaining all other witnesses. The nearby unique-witness planes cannot be positive. Thus the lower-dimensional contractions are not extra interior.

Every first boundary is one of:

* \(2p\) cube endpoint faces;
* nine tetrahedral fiber facets.

A base stratum of codimension at least two has incidence dimension at most \(p+2\), below first-boundary dimension \(p+3\). The nonunique positive images have codimension five. For \(p=6\), the additional complex exceptional image has codimension two and no positive points. All listed first pairs are generically distinct and noncontracted.

At an endpoint the source contains one fixed coordinate line. Contracting it by (4) yields exactly the \(p-1\) core: the unused member of that pair becomes an exterior label. This identifies the entire closed vertical pair and its orientation.

## Uniform tetrahedral recursion

A tetrahedral facet omits two ray positions of opposite parity.

If an omitted ray is exterior, that original column is a loop throughout the closed face. At most \(p+5\) rows survive, and their external map is invertible. This is a complete positroid positive geometry.

Otherwise the omitted rays are pair hinges \(A,B\). Subtracting their supported rows from the height row gives

\[
V=U_A\oplus U_B\oplus M_R,
\qquad
\dim U_A=\dim U_B=1,\quad
\dim M_R=p-1,\quad |R|=p+2.
\tag{22}
\]

The remaining \(p-2\) pairs each contain a line of \(M_R\). Its dual

\[
N=M_R^\perp\in\operatorname{Gr}(3,R)
\]

has rank at most one on each remaining pair. The exterior labels are singleton classes. Thus there are exactly

\[
(p-2)+(6-p)=4
\tag{23}
\]

generic nonzero parallel classes, and the simplified rank-three matroid is \(U_{3,4}\). This includes \(p=2\), with four singleton classes, and \(p=6\), with four paired classes.

The whole dual source is

\[
\operatorname{Gr}(1,A)\times\operatorname{Gr}(1,B)\times\Sigma_N.
\tag{24}
\]

Every descendant of (24) has a laminar presentation. One proof uses the projective uniqueness of four points in general position in \(\mathbb P^2\): \(\Sigma_N\) is a single torus-orbit closure, and positroid descendants correspond to faces of its matroid polytope. That polytope is

\[
x_e\geq0,\qquad x(G_j)\leq1,\qquad\sum_e x_e=3.
\tag{25}
\]

A face deletes coordinates and saturates class sums. Saturated classes become rank-one direct summands; the residual factor is again a truncated partition matroid. Its total-rank bound and rank-one class bounds are laminar. The two rank-one pair factors and all loop constraints preserve this property.

The dual-laminar theorem therefore proves normality, with rational singularities, for the original image of every source descendant.

The projection is injective on the entire closed positive source face. Write an adjacent pair as \(C_A=(xa,ya)\), with \(x,y\geq0\) and \((x,y)\ne(0,0)\). Two normalized lifts differ by \(v\lambda\). Preserving its rank one implies

\[
(x\lambda_{a_2}-y\lambda_{a_1})a\wedge v=0.
\]

The scalar is nonzero because adjacent kernel entries have opposite signs. Thus \(v\in\mathbb Ca\). The independent pair \(B\) gives \(v\in\mathbb Cb\), forcing \(v=0\). This argument includes pair endpoints and every descendant. It also proves generic complex birationality.

The [uniform normal-image recursion](twist-fiber-rigidity.md) now proves full positive geometry for every closed nonloop tetrahedron, with the transported source form and all unit residues. Its scope includes all descendants, not just the parent four-class model.

## Unit form and pole support

The source normalization is uniform. Begin with \(p\) fixed coloops and the rank-one height simplex on the other six columns. If \(\epsilon_q=1\), start the coloop at the left pair member and add \(t\) times that column to the right. If \(\epsilon_q=-1\), reverse the bridge. Each disjoint adjacent positive bridge contributes its unit \(d\log t\).

Changing to any positive height-ray normalization introduces only base-dependent rescalings. Their logarithmic differentials disappear after wedging the full base form. Hence

\[
\Omega_\Sigma=
\left(\bigwedge_{q=1}^{p}\frac{du_q}{u_q(1-u_q)}\right)
\wedge\Omega_{\Delta^5}
\tag{26}
\]

with coefficient one. Taking two coefficient residues gives the source form of the corresponding tetrahedron. Its four quotient rays are independent, so its image form agrees with the horizontal residue of (3).

At an endpoint, (14) gives a strictly positive six-ray limit. The vertical residue is therefore the canonical form of the complete \(p-1\) child, with coefficient one. No collapsed five-ray endpoint occurs in this pair-only family.

There are no additional divisorial poles. Away from coordinate base divisors, use ordinary prefix or suffix gauges. A pair kernel coefficient has one adjacent-difference zero, depending only on that pair parameter; exterior coefficients are nonzero constants. Two distinct kernel coordinates can vanish only in base codimension at least two. Four height rays can be dependent only if both omitted kernel coordinates vanish. Thus a simplex denominator cannot acquire a noncoordinate vertical divisor. A vanishing five-ray determinant appears in its numerator instead.

The fiber triangulation cancels its spurious horizontal poles over the base function field. At coordinate endpoints the six-ray configuration stays strictly positive, so the only vertical poles are the simple segment poles. For \(p=6\), the exceptional base point has been resolved, and its exceptional image has codimension two; it cannot create a target prime-divisor pole.

## Complete induction

For \(p=0\), the pair is the ordinary \(C_{6,4}\) positive geometry. Assume the theorem for \(p-1\).

Every vertical boundary is the complete \(p-1\) family by singleton contraction. Every horizontal boundary is an invertible loop image or a completed four-class dual-laminar image. Formula (3) has exactly these simple poles and their unit canonical residues. An endpoint residue proves nonvanishing for \(p>0\). Equation (21) gives uniqueness. Compactness, regular closure, and the smooth oriented interior were established above.

This proves the theorem through \(p=6\). Reinsert the contracted singleton supports using (4) to obtain the statement for every \(k\).

The six-pair core \((k,n)=(7,12)\) has dimension ten, twelve endpoint first pairs, and nine nonloop tetrahedral first pairs. Its exceptional complex base point contributes no positive stratum and no additional divisor. All higher-rank instances with six pairs and additional singleton supports are obtained from this core by fixed-coloop insertion.

The result is a closed uniform family with complete recursion. It does not claim that larger support blocks, or arbitrary boundary descendants of a general physical facet, reduce to pair supports.
