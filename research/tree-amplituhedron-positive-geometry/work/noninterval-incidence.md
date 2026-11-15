# Noninterval incidence and positive contact

The five-plane rank condition for a separated adjacent pair and three-label block is not determined by the source positroid cell. This failure occurs even after imposing both physical divisors and their common three-plane incidence, and persists for every \(k\geq2,\ n\geq k+5\).

For \((k,n)=(2,7)\), however, the complete positive reach can be described. The six-dimensional component \(B=\operatorname{Gr}(2,H)\) meets the amplituhedron in its usual positive Grassmannian plus a four-dimensional appendage. The appendage can lie outside that positive Grassmannian, but disappears on taking the regularized positive part. The complex five-dimensional contact between the two divisor components has positive reach of dimension only four and is not a recursive codimension-one boundary of \(B\).

Status: explicit derivation for all positive external matrices in the rank-two corank-one case, plus a uniform counterexample to source-cell rank control. Recorded 2026-11-15; deductions await independent review, with no novelty claim.

## Configuration

Take

\[
I=\{1,2,4,5\},\quad J=\{1,2,5,6\},\quad
S=\operatorname{span}(Z_1,Z_2,Z_5),\quad
H=\operatorname{span}(Z_1,Z_2,Z_4,Z_5,Z_6).
\]

For \(k=2,n=7\), the two components of \(D_I\cap D_J\) are

\[
A=\{Y:Y\cap S\ne0\},\qquad B=\operatorname{Gr}(2,H).
\]

Their complex contact is

\[
F=A\cap B=\{Y\subset H:Y\cap S\ne0\},
\qquad \dim_{\mathbb C}F=5.
\]

Use the kernel normalization

\[
\ker(Z^{\mathsf T})
=\mathbb R\lambda,\qquad
\lambda=(\kappa_1,-\kappa_2,\kappa_3,-\kappa_4,\kappa_5,-\kappa_6,1),
\quad \kappa_i>0.
\tag{1}
\]

The alternating signs follow by the maximal-minor formula for the kernel. The five rows spanning \(H\) are independent.

## Rank change inside one source cell

Consider the nonnegative source matrix

\[
C=
\begin{pmatrix}
1&b&0&0&0&0&0\\
0&c&a_3&a_4&a_5&a_6&a_7
\end{pmatrix},
\qquad b,c,a_3,a_4,a_5,a_6,a_7>0.
\tag{2}
\]

Its nonzero Plücker coordinates are exactly those involving label 1 or 2, so varying the positive parameters stays in one positroid cell. The first row gives a line in \(S\), and hence every image lies in both physical divisors \(D_I,D_J\). The source incidence dimension \(\dim(V\cap E_{\{1,2,4,5,6\}})\) is always one.

Projecting to the one-dimensional quotient \(E/H\), equation (1) gives

\[
[Z_7]=-\kappa_3[Z_3].
\]

Thus

\[
\dim(Y\cap H)=
\begin{cases}
2,&a_3=\kappa_3a_7,\\
1,&a_3\ne\kappa_3a_7.
\end{cases}
\tag{3}
\]

In particular the rank-two contact condition cuts through the interior of a source positroid cell. It cannot be characterized solely by the source basis set, even with both physical equations and the common-\(S\) incidence imposed. This is an explicit counterexample to the interval formula when the interval hypothesis is dropped.

For moment-curve rows \(Z_i=(1,i,\ldots,i^5)\), the kernel is

\[
(1,-6,15,-20,15,-6,1),
\]

so the rank-change equation is \(a_3=15a_7\).

## Full positive reach of the six-dimensional component

Let \(P\subset B\) be the image of \(\operatorname{Gr}_{\geq0}(2,5)\) on the ordered labels \(1,2,4,5,6\), embedded in the seven-label source by zero columns at 3 and 7. Let

\[
R=\{Y\subset H:Y\cap\operatorname{span}(Z_1,Z_2)\ne0\},
\qquad \dim_{\mathbb C}R=4.
\]

There is a closed semialgebraic set \(\mathcal E\subset R\) such that

\[
B(\mathbb R)\cap\mathcal A_{7,2,4}(Z)=P\cup\mathcal E.
\tag{4}
\]

To prove this, write the source columns as \(c_i\in\mathbb R^2\). The condition \(CZ\subset H\) is precisely

\[
c_3=\kappa_3c_7.
\tag{5}
\]

If both columns vanish, the image belongs to \(P\). Otherwise they are positive multiples of the same vector. For \(j=4,5,6\), nonnegativity gives

\[
\det(c_3,c_j)\geq0,\qquad \det(c_j,c_7)\geq0.
\]

These determinants are opposite positive multiples, so both vanish. Thus all five columns \(c_3,\ldots,c_7\) are parallel, and the source plane contains a nonzero vector supported on \(\{1,2\}\). Its image belongs to \(R\).

After an orientation-preserving row change, every such source has the form

\[
C=
\begin{pmatrix}
x_1&x_2&0&0&0&0&0\\
u&v&\kappa_3\beta&a_4&a_5&a_6&\beta
\end{pmatrix},
\tag{6}
\]

where

\[
x_1,x_2,\beta,a_4,a_5,a_6\geq0,\quad
(x_1,x_2)\ne(0,0),\quad
x_1v-x_2u\geq0,
\]

and the matrix has rank two. Indeed, at least one of \(x_1,x_2\) is positive, which forces the remaining parallel-column coefficients to be nonnegative. Conversely these conditions make every ordered two-minor nonnegative. Allowing \(\beta=0\) includes the closure.

Subtracting \(\beta\lambda\) from the second row does not change \(CZ\). Hence \(\mathcal E\) is exactly the set of planes represented in the \(H\)-basis \(Z_1,Z_2,Z_4,Z_5,Z_6\) by

\[
\begin{pmatrix}
x_1&x_2&0&0&0\\
u-\kappa_1\beta&v+\kappa_2\beta&
a_4+\kappa_4\beta&a_5-\kappa_5\beta&a_6+\kappa_6\beta
\end{pmatrix}
\tag{7}
\]

with the conditions in (6). Its closedness also follows by describing it as the image of the compact nonnegative source subset defined by (5) and \(\operatorname{rank}(c_3,\ldots,c_7)\leq1\).

For a generic point of \(R\), one can equivalently use the nonnegative witness \((x_1,x_2)\), the tail coefficients \(d_4,d_5,d_6\), and \(p_{12}\), its minor on labels 1,2. The criterion is the existence of \(\beta\geq0\) such that

\[
\begin{aligned}
p_{12}&\geq(\kappa_2x_1+\kappa_1x_2)\beta,\\
d_4&\geq\kappa_4\beta,\qquad
d_5\geq-\kappa_5\beta,\qquad
d_6\geq\kappa_6\beta.
\end{aligned}
\tag{8}
\]

These are invariant under adding the witness row to the second row, and transform homogeneously under positive row scalings. They exhibit \(\mathcal E\) as a four-dimensional region in \(R\).

## An appendage outside the ordinary positive region

The appendage is not always contained in \(P\). Use the canonical external matrix

\[
Z_1=e_1,\ldots,Z_6=e_6,\qquad
Z_7=(-1,1,-1,1,-1,1).
\]

Every ordered maximal minor is 1 and the kernel coefficients in (1) are all 1. In (2), choose

\[
b=c=a_3=a_4=a_6=a_7=1,\qquad a_5=\tfrac12.
\]

The source is nonnegative and lies in \(B\). Its matrix in the ordered \(H\)-basis is

\[
\begin{pmatrix}
1&1&0&0&0\\
-1&2&2&-\tfrac12&2
\end{pmatrix}.
\]

The minors on labels \(1,4\) and \(1,6\) are positive, but the minor on labels \(1,5\) is negative. No global orientation change makes all these minors nonnegative, so the image is outside \(P\). Since \(P\) is closed, this point is also outside its closure.

Nevertheless, \(\mathcal E\subset R\) has dimension four while \(B\) has dimension six. Therefore

\[
\overline{\operatorname{int}_{B(\mathbb R)}
\bigl(B(\mathbb R)\cap\mathcal A\bigr)}=P.
\tag{9}
\]

Thus the regularized positive part is the ordinary positive Grassmannian, even though the unregularized intersection has additional points. Equation (9) concerns the regularization inside \(B\); identifying a recursively defined boundary region still requires the appropriate parent boundary pair.

## Exact contact reach and additional physical vanishing

Inside \(P\), the contact equation is \(\Delta_{46}=0\), corresponding to positions 3 and 5 in the five-label order. This is a noncyclic minor. Its positive zero set has dimension at most four, as follows directly from rank-two positivity:

* If column 4 or column 6 is zero, the source is a nonnegative two-plane on four labels, a four-dimensional region.
* If columns 4 and 6 are nonzero positive multiples, positivity forces columns 4,5,6 to be parallel. The image lies in \(R\), of dimension four.
* If columns 4 and 6 are nonzero negative multiples, positivity forces columns 1,2 to be parallel to them. The source plane contains the coordinate vector at label 5, giving a three-dimensional region.

Let \(P_4,P_6\subset P\) denote the two zero-column regions, and let \(Q_5\subset P\) denote the region whose source plane contains the coordinate vector at label 5. Since \(\mathcal E\) contains \(P\cap R\), equations (4) and the preceding classification give the exact decomposition

\[
F(\mathbb R)\cap\mathcal A
=P_4\cup P_6\cup Q_5\cup\mathcal E.
\tag{10}
\]

Consequently its real dimension is exactly four. The complex five-dimensional contact \(F\) is not Zariski densely reached by the positive region and does not supply a five-dimensional boundary component of the regularized pair \((B,P)\).

Moreover every point of this contact lies on an additional physical divisor:

\[
F(\mathbb R)\cap\mathcal A
\subset D_{1234}\cup D_{1267}\cup D_{3456}.
\tag{11}
\]

Indeed \(P_4\subset D_{1267}\), since a two-plane in \(\operatorname{span}(Z_1,Z_2,Z_5,Z_6)\) meets its three-plane \(\operatorname{span}(Z_1,Z_2,Z_6)\). Likewise \(P_6\subset D_{1234}\). Both \(P\cap R\) and \(\mathcal E\) meet \(\operatorname{span}(Z_1,Z_2)\), hence belong to \(D_{1234}\). Finally \(Q_5\) contains \(Z_5\), hence belongs to \(D_{3456}\).

This separated-support contact therefore behaves differently from the consecutive-support contact in [the rank-two experiment](rank-two-experiment.md). The latter is a genuine five-dimensional cyclic boundary; the present contact has only lower-dimensional positive reach.

## Uniform failure of source-cell rank control

The counterexample (2)–(3) extends to all \(k\geq2,\ n\geq k+5\), for every positive external matrix. Add coordinate coloops at labels \(8,\ldots,k+5\), and put loops at any remaining labels. The source is the direct sum of the seven-label nonnegative two-plane and these \(k-2\) coordinate directions, so its nonzero maximal minors are the corresponding nonnegative two-minors.

Let \(W=\operatorname{span}(Z_8,\ldots,Z_{k+5})\). Projecting \(E\) modulo \(W\) produces a six-dimensional space in which the first seven external rows form a positive corank-one configuration: every ordered six-minor is proportional, with fixed sign, to the maximal minor obtained by appending the coloop rows. Apply the rank-two construction to that configuration.

Since \(W\cap H=0\), and the target plane contains \(W\), projection identifies its intersection with \(H\) with the corresponding rank-two intersection in \(E/W\). The source intersection with the five-label coordinate subspace remains one-dimensional, while the target intersection jumps from one to two on a positive equation inside the same positroid cell. The common line in \(\operatorname{span}(Z_1,Z_2)\) continues to impose both original physical divisors.

This proves a uniform failure of the proposed noninterval rank formula. It does not classify the full positive contact for higher \(k\). The rank-two regularization argument uses proportionality of two-dimensional source columns and does not automatically extend to larger rank.

## Consequence for the exploration

A recursive description must allow incidence conditions that cut through source positroid cells. At the same time, merely meeting a complex contact variety is insufficient to make it a boundary variety: lower-dimensional appendages and non-dense real contact must be removed by the boundary definition's regularization.

For this concrete rank-two configuration, the missing reach question is resolved by (4)–(11). For higher rank, the exact contact region and its appropriate regularization remain open, despite the uniform counterexample to a basis-only criterion.
