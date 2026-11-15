# Consecutive facet factorization

Status: constructive derivation, 2026-11-15; awaiting independent review. This gives an exact open incidence description of the consecutive-four physical facet for general $k$. The subsequent [closure proof](consecutive-facet-closure.md) establishes full recursive positive geometry for $(k,n)=(2,7)$; the higher-rank compactification remains unresolved.

## Result

Let \(I=\{1,2,3,4\}\), \(L=\operatorname{span}(Z_1,Z_2,Z_3,Z_4)\), and

\[
D_I=\{Y\in\operatorname{Gr}(k,k+4):\dim(Y\cap L)\geq1\}.
\]

On the open locus where \(Y\cap L\) is a line with all four coefficients positive, write that line uniquely as

\[
\ell=\mathbb R(u_1Z_1+u_2Z_2+u_3Z_3+u_4Z_4),\qquad u_i>0,\quad\sum_i u_i=1.
\]

The positive region on this open locus is a family, over the positive three-simplex in u, of open subsets of the smaller amplituhedron \(\mathcal A_{n-1,k-1,4}\). The external data of the smaller amplituhedron are explicit and positive. For \(k=2,n=7\), its fiber is the cyclic four-polytope with six vertices; excluding the locus where \(Y\subset L\) gives the actual rank-one incidence chart.

The construction uses the [incidence rank lemma](singular-boundary.md), which identifies \(\dim(Y\cap L)\) with the rank defect of the source columns outside I. The new content here is the exact positive reduction of the remaining source plane and the positivity of the quotient external data.

## Source coordinate

Put \(r=k-1\). Take a nonnegative source k-plane with \(\operatorname{rank} C_{\{5,\ldots,n\}}=r\). Its unique source line supported on I maps to \(\ell\). On the locus \(u_i>0\), choose rows

\[
C=
\begin{pmatrix}
u_1&u_2&u_3&u_4&0&\cdots&0\\
B_1&B_2&B_3&B_4&B_5&\cdots&B_n
\end{pmatrix},
\]

where each \(B_i\) is an r-vector. The row operation \(B_i\mapsto B_i-u_iB_1/u_1\) for \(i\leq4\) sets \(B_1=0\). Define

\[
d_2=B_2/u_2,\qquad
d_3=B_3/u_3-B_2/u_2,\qquad
d_4=B_4/u_4-B_3/u_3,
\]

and let

\[
W=(d_2,d_3,d_4,B_5,\ldots,B_n).
\]

**Source equivalence.** If the exterior block \((B_5,\ldots,B_n)\) has rank r, then

\[
C\in\operatorname{Gr}_{\geq0}(k,n)
\iff
W\in\operatorname{Gr}_{\geq0}(r,n-1).
\tag{1}
\]

The reverse implication holds even without the exterior-rank assumption, provided W has rank r. The first column of C then guarantees that C has rank \(r+1\).

### Proof of the reverse implication

Choose a maximal minor of C. If its selected columns are all exterior, it vanishes. Otherwise, let the selected first-block indices be \(a_1<\cdots<a_s\). Divide these columns by the positive numbers \(u_{a_i}\), subtract the first such column from the others, and expand along the first row. The bottom differences are sums of consecutive d-vectors over disjoint, increasingly ordered intervals. The resulting determinant is a nonnegative linear combination of ordered maximal minors of W, times \(\prod_i u_{a_i}\). Thus it is nonnegative.

### Proof of the forward implication

The maximal minors of W with no d-column are source minors using column 1. Those with one d-column come from source minors using the corresponding adjacent pair among \(1,2,3,4\). Those with both \((d_2,d_3)\), or both \((d_3,d_4)\), come from source minors using \((1,2,3)\) or \((2,3,4)\). Those using all three d-columns come from source minors using \((1,2,3,4)\). All are nonnegative.

Only a minor involving \(d_2,d_4\), excluding \(d_3\), remains. Fix its \(r-2\) exterior columns J. If they are dependent, the minor is zero. Otherwise quotient by their span and write the induced two-dimensional determinants as

\[
p_{ab}=\det(d_a,d_b,B_J),\qquad
p_{ae}=\det(d_a,B_e,B_J),
\]

where \(a,b\in\{2,3,4\}\) and e is an exterior index outside J. We already know \(p_{23},p_{34}\geq0\). For each e, the three numbers \(p_{2e},p_{3e},p_{4e}\) have the same weak sign: the sign needed to move e into its increasing position among J is common to all three, and the corresponding ordered W minors are known nonnegative.

If \(d_3\) is nonzero in the quotient, the full exterior-rank assumption provides e with \(p_{3e}\ne0\). The rank-two Plücker relation gives

\[
p_{24}p_{3e}=p_{23}p_{4e}+p_{2e}p_{34}.
\]

Both terms on the right have the weak sign of \(p_{3e}\); hence \(p_{24}\geq0\). If \(d_3\) vanishes in the quotient, the source minor on \((1,2,4,J)\), after positive rescaling, equals \(p_{23}+p_{24}=p_{24}\), and is nonnegative. This proves (1). For \(r=1\), there is no two-d-column case and no exterior-rank condition is needed for the forward implication.

## Quotient external data

In \(\mathbb R^{k+4}/\ell\), define the ordered row configuration

\[
Q(u)=(R_2,R_3,R_4,Z_5,\ldots,Z_n),
\qquad R_a=\sum_{i=a}^{4}u_iZ_i.
\tag{2}
\]

This is an \((n-1)\times(k+3)\) positive matrix, after choosing an orientation of the quotient. To prove it, compute an ordered maximal minor by prepending \(\ell\). If the selected R-vectors are \(R_{a_1},\ldots,R_{a_t}\), their nested-tail structure gives

\[
\ell\wedge R_{a_1}\wedge\cdots\wedge R_{a_t}
=H_0\wedge H_1\wedge\cdots\wedge H_t,
\]

where the \(H_j\) are positive combinations of the original Z-rows in the nonempty consecutive blocks

\[
[1,a_1-1],\ [a_1,a_2-1],\ldots,[a_t,4].
\]

Expanding and appending the selected exterior Z-rows gives a nonempty positive sum of ordered maximal minors of Z. This proves strict positivity, for every positive Z and every \(u_i>0\).

The bottom rows satisfy

\[
BZ=d_2R_2+d_3R_3+d_4R_4+\sum_{j=5}^{n}B_jZ_j,
\]

so the induced \((k-1)\)-plane \(Y/\ell\) is exactly the image of W under Q(u).

Consequently the construction is surjective onto the positive rank-one incidence locus with \(u_i>0\): starting from any such Y and any nonnegative preimage C, the incidence rank lemma supplies the exterior rank r and the supported line u, and (1) supplies a nonnegative W. Conversely every nonnegative W with exterior rank r reconstructs a nonnegative C and hence such a Y. The excluded lower-rank W map to the higher-incidence locus. This is a description of an open chart, not a claimed trivialization of its compactification.

## Six-ray fiber for k=2, n=7

Here W is one row. Its first three entries are \(t_2,t_3,t_4\geq0\), and the remaining entries are \(b_5,b_6,b_7\geq0\). Thus

\[
B_1=0,\quad B_2=u_2t_2,\quad
B_3=u_3(t_2+t_3),\quad
B_4=u_4(t_2+t_3+t_4).
\]

For fixed interior u, the fiber is exactly the projective convex hull of the six rays in (2), a positive \(\mathcal A_{6,1,4}\). Source positivity is equivalent to these six coefficients being nonnegative. This remains valid when the exterior coefficients all vanish, so the entire polytope is available in the incidence resolution, including its locus over \(Y\subset L\).

Write \(\Delta_{abcdef}=\det(Z_a,Z_b,Z_c,Z_d,Z_e,Z_f)>0\) for increasing indices. A convenient rescaling of the six rays is

\[
(q_1,q_2,q_3,q_4,q_5,q_6)
=(-Z_1,\ u_3Z_3+u_4Z_4,\ Z_4,\ Z_5,Z_6,Z_7)
\pmod\ell.
\tag{3}
\]

This uses \(R_2\equiv-u_1Z_1\) and \(R_4=u_4Z_4\), so it is a positive rescaling on the interior. Its ordered five-minors, with \(M_a\) denoting omission of \(q_a\), are

\[
\begin{aligned}
M_1&=u_3(u_1\Delta_{134567}+u_2\Delta_{234567}),\\
M_2&=u_2\Delta_{124567}+u_3\Delta_{134567},\\
M_3&=u_2(u_3\Delta_{123567}+u_4\Delta_{124567}),\\
M_4&=u_2u_3\Delta_{123467},\\
M_5&=u_2u_3\Delta_{123457},\\
M_6&=u_2u_3\Delta_{123456}.
\end{aligned}
\tag{4}
\]

All are strictly positive. These formulas also locate the first degeneration accurately:

* At a generic point of \(u_1=0\) or \(u_4=0\), the rescaled six-ray configuration remains strictly positive, and the limiting fiber remains a six-vertex cyclic four-polytope.
* At a generic point of \(u_2=0\), rays \(q_1,q_2\) coincide projectively. At \(u_3=0\), rays \(q_2,q_3\) coincide. The limiting fiber is a four-simplex.

These are actual limits of the interior family, not an assertion about every deeper boundary branch. In particular, simply discarding an original R-vector when it becomes zero gives an incorrect compactification. At \(u_1=0\), \(R_2\) is zero in the quotient but \(R_2/u_1\equiv-Z_1\) has a nonzero projective limit. The original gauge \(B_1=0\) also ceases to be available when \(u_1=0\).

The incidence variety

\[
\widetilde D_I=\{(\ell,Y):\ell\subset L,\ \ell\subset Y\}
\longrightarrow D_I
\]

is a \(\mathbb P^4\)-bundle over \(\mathbb P^3\). Its map to the Schubert divisor is an isomorphism over rank-one incidence. Above \(Y\subset L\), its fiber is \(\mathbb P^1\); the exceptional locus has dimension five inside the seven-dimensional resolution, hence codimension two. This is useful for rational forms, but by itself does not identify all real boundary pairs of the lifted region.

## Failure at singular source rank for general k

The exterior-rank hypothesis in the forward direction of (1) is substantive. For \(k=3\), take the following first four columns and make every exterior column zero:

\[
C=
\begin{pmatrix}
1&1&1&1&0&\cdots\\
0&1&1&1/2&0&\cdots\\
0&0&1&9/10&0&\cdots
\end{pmatrix}.
\]

Its four potentially nonzero ordered maximal minors, on \(123,124,134,234\), are respectively \(1,9/10,2/5,1/2\), so C is nonnegative. With \(u=(1,1,1,1)\), the reduced columns are

\[
d_2=(1,0),\qquad d_3=(0,1),\qquad d_4=(-1/2,-1/10).
\]

Their minor \(\det(d_2,d_4)=-1/10\) is negative. Thus an arbitrary positive supported line inside a singular source plane cannot be used in the claimed reduced positive Grassmannian. This example does not contradict the dense factorization, which requires exterior rank two. It prevents an unqualified extension of that factorization to all exceptional incidence fibers.

## Remaining requirement

The dense facet chart is now explicitly controlled, including positive lower-amplituhedron data for general k and an elementary polytope fiber for \((2,7)\). A full facet theorem still requires the closure of this chart, its induced orientations and recursive boundary pairs, and residue compatibility across the degenerating base and fiber faces. The codimension-one limits in (4) are a starting point; they do not settle the strata where several u-coordinates vanish or where the incidence rank increases. No positive-geometry conclusion is inferred solely from the interior fibration.
