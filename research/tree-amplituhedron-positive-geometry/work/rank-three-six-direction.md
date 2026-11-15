# Six-direction rank-three image normality

Date: 2026-11-15. Status: complete derivation of normality and Cohen–Macaulayness for the four eight-dimensional image orbits 10780, 19055, 21018, and 21002; independent review pending. These are the three six-direction \(3,4\)-line models and the six-direction three-line whirl model in the U closure catalog.

Throughout, \(E=\mathbb C^7\), \(X=\operatorname{Gr}(3,E)\), and \(L_I=\operatorname{span}\{Z_i:i\in I\}\). External \(Z\) has positive ordered seven-minors. In particular any seven rows are independent, and all positive external matrices are equivalent by positive row rescaling and a target basis change.

The [completed-graph theorem](corank-one-normality-route.md) already proves \(R_1\) for every source image considered here. It therefore suffices to prove Cohen–Macaulayness, which supplies \(S_2\). Image dimensions and the precise source matroids are fixed by the exact catalog.

## Source and image model

Every source retains the marked parallel-pair conditions
\(\operatorname{rank}C_{34}\leq1\) and
\(\operatorname{rank}C_{78}\leq1\).

| Source ID | Additional rank-two source flats | Image description proved below |
| ---: | --- | --- |
| 10780 | \(12345,\ 5678\) | Meet \(L_{678}\), \(L_{1234}\), and \(L_{1256}\) |
| 19055 | \(1278,\ 345678\) | Meet \(L_{12}\) and \(L_{3456}\) |
| 21018 | \(15678,\ 2345\) | Meet \(L_{234}\), \(L_{1678}\), and \(L_{1256}\) |
| 21002 | \(1278,\ 2345,\ 5678\) | The component outside \(\operatorname{Gr}(3,L_{123456})\) of the four-divisor intersection \(D_{1234}\cap D_{1256}\cap D_{3456}\cap D_{1678}\) |

All four images have dimension eight and are birational source images. The first three descriptions are full irreducible incidence loci, with their reduced schemes; the final description specifies one component.

## The two-subspace model for 19055

The source condition \(\operatorname{rank}C_{345678}\leq2\) gives a supported source line on \(12\). The condition \(\operatorname{rank}C_{1278}\leq2\) gives a supported line on \(3456\). Hence the image lies in

\[
W=\{Y:Y\cap L_{12}\ne0,\quad Y\cap L_{3456}\ne0\}.
\tag{1}
\]

These fixed subspaces have dimensions two and four and intersect trivially. Choose one line in each and then a three-plane containing their direct sum. This is a projective bundle with dimension

\[
1+3+4=8.
\]

Its map onto (1) is generically one-to-one, and its image is the entire incidence locus. Thus \(W\) is irreducible of dimension eight. The catalog's eight-dimensional source image equals it.

A common basis makes \(L_{12}\) and \(L_{3456}\) coordinate intervals. The incidence conditions are cyclic-interval rank conditions. An irreducible such locus is a positroid variety in that basis, hence normal and Cohen–Macaulay. This proves the required result for 19055.

## A disjoint-incidence divisor lemma

Let \(A,B\subset E\) have dimensions three and four, with \(E=A\oplus B\). Let \(M\subset E\) be a four-plane such that

\[
\dim(M\cap A)=1,\qquad \dim(M\cap B)=2.
\tag{2}
\]

Then

\[
W(A,B;M)=
\{Y:Y\cap A\ne0,\quad Y\cap B\ne0,\quad Y\cap M\ne0\}
\tag{3}
\]

is an irreducible, reduced, Cohen–Macaulay variety of dimension eight.

First put \(Z(A,B)=\{Y:Y\cap A\ne0,\ Y\cap B\ne0\}\). Its incidence resolution chooses lines \(\ell_A\subset A\), \(\ell_B\subset B\), followed by a three-plane containing \(U=\ell_A\oplus\ell_B\). The base is \(\mathbb P^2\times\mathbb P^3\), and the fiber is \(\mathbb P(E/U)\cong\mathbb P^4\). The map is generically one-to-one, so \(Z(A,B)\) is irreducible of dimension nine. A common interval basis makes it a positroid variety, hence normal and Cohen–Macaulay.

The condition \(Y\cap M\ne0\) is the restriction of the Plücker hyperplane divisor \(D_M\). Over the line-pair base, it cuts a nonzero linear equation in the \(\mathbb P^4\) fiber unless \(U\cap M\ne0\). On the latter locus, the entire fiber satisfies the equation.

The exceptional line-pair locus has dimension three, not four. To see this, put \(S=M\cap A\), \(T=M\cap B\), and choose a fourth generator \(a+b\) of \(M\), with \(a\in A\setminus S\) and \(b\in B\setminus T\). A line pair meets \(M\) precisely in the union of

\[
\{\ell_A=S\}\times\mathbb P(B),\qquad
\mathbb P(A)\times\mathbb P(T),\qquad
\mathbb P(S+\mathbb Ca)\times\mathbb P(T+\mathbb Cb).
\tag{4}
\]

Each member has dimension three. Outside (4), the hyperplane fibers form an irreducible \(\mathbb P^3\)-bundle over a dense open subset of the five-dimensional base. Over (4), the total dimension is only \(3+4=7\). The pulled-back Cartier divisor on the smooth nine-dimensional incidence bundle is pure of dimension eight, so it has no additional component supported over (4). Its support is irreducible.

The proper incidence map is onto (3), hence (3) is irreducible. Its defining hyperplane section on the Cohen–Macaulay \(Z(A,B)\) is a nonzerodivisor and is therefore Cohen–Macaulay and unmixed. At a generic point the line-pair resolution is an isomorphism and the fiber hyperplane is smooth, so the section is generically reduced. Unmixedness then makes it reduced. This proves the lemma as a statement about the required scheme, not only its set of generic points.

## Application to 10780 and 21018

For 10780, take

\[
A=L_{678},\qquad B=L_{1234},\qquad M=L_{1256}.
\]

The first two subspaces are complementary. Their intersections with \(M\) are \(L_6\) and \(L_{12}\), respectively, so (2) holds. The two source rank-two flats give the supported lines in \(A\) and \(B\); the balanced physical equation gives incidence with \(M\). The source image therefore lies in (3). Both have dimension eight, so they are equal. The lemma proves Cohen–Macaulayness, and the image's established \(R_1\) proves normality.

For 21018, take

\[
A=L_{234},\qquad B=L_{1678},\qquad M=L_{1256}.
\]

Again \(A\oplus B=E\), and the two intersections in (2) are \(L_2\) and \(L_{16}\). The source flats \(15678\) and \(2345\) give the required supported lines. The same argument proves normality.

These arguments use every rank-degenerate point of the incidence divisor. They do not remove a lower-dimensional locus and infer \(S_2\) from codimension alone.

## The whirl model inside the known ninefold

Put

\[
H=L_{123456},\qquad C=L_{1678},\qquad S=H\cap C.
\]

The dimensions are six, four, and three. In the [nine-dimensional normality theorem](rank-three-u-closure.md#nine-dimensional-normality-theorem), the reduced triple complete intersection

\[
D_{1234}\cap D_{1256}\cap D_{3456}
\]

has exactly two nine-dimensional components:

\[
G=\operatorname{Gr}(3,H),\qquad W_9.
\]

The second component \(W_9\), the image of source 18403, is already proved normal and Cohen–Macaulay. We use that result without rechecking its linkage proof.

On \(W_9\setminus G\), the intersection \(T=Y\cap H\) is a two-plane in the five-dimensional positroid variety

\[
\Pi_0=\{T\in\operatorname{Gr}(2,H):
\operatorname{rank}T_{12}\leq1,\
\operatorname{rank}T_{34}\leq1,\
\operatorname{rank}T_{56}\leq1\}.
\tag{5}
\]

Conversely every such \(T\), and every extension \(Y\not\subset H\), lies in this open component. Over \(T\), the extensions form an affine four-space.

Choose the outside coordinate vector in \(C\setminus H\), so an extension can be written as \(Y=T+\mathbb C(e_7+x)\), with \(x\in H/T\). If \(T\cap S=0\), the condition \(Y\cap C\ne0\) is one nonzero affine-linear equation on this four-space and has an affine three-space fiber. If \(T\cap S\ne0\), every extension satisfies it.

Thus the question is whether the bad locus

\[
\mathcal B=\{T\in\Pi_0:T\cap S\ne0\}
\tag{6}
\]

is a divisor. The following explicit calculation proves \(\dim\mathcal B\leq3\), so it has codimension at least two.

## Bound for the bad two-plane locus

Normalize the positive external circuit by row scalings. In the basis \(e_i=Z_i\), \(1\leq i\leq6\), of \(H\), this gives

\[
S=\operatorname{span}(e_1,e_6,v),
\qquad
v=e_2-e_3+e_4-e_5.
\tag{7}
\]

The argument only needs all four middle coefficients of \(v\) to be nonzero; the normalization is convenient for the later explicit point.

Resolve \(\Pi_0\) by choosing lines \(\ell_{12}\), \(\ell_{34}\), \(\ell_{56}\) in the three disjoint coordinate pairs and then a two-plane \(T\) in their direct sum \(U\). This is a \(\mathbb P^2\)-bundle over \((\mathbb P^1)^3\), proper and surjective over \(\Pi_0\), including zero-pair degenerations.

Write

\[
\ell_{12}=(\alpha_1,\alpha_2),\quad
\ell_{34}=(\beta_3,\beta_4),\quad
\ell_{56}=(\gamma_5,\gamma_6).
\]

For \(v=(0,v_2,v_3,v_4,v_5,0)\), the determinant condition \(S\cap U\ne0\) is, up to a nonzero scalar,

\[
\alpha_2\gamma_5(\beta_3v_4-\beta_4v_3)=0.
\tag{8}
\]

When \(S\cap U\) is one-dimensional, its base locus has dimension at most two; requiring \(T\) to contain that line leaves a \(\mathbb P^1\) inside the \(\mathbb P^2\) fiber. The total dimension is at most three.

The only two-dimensional \(S\cap U\) occurs when \(\alpha_2=\gamma_5=0\). Then \(S\cap U=\operatorname{span}(e_1,e_6)\); the base has dimension one, and every two-plane \(T\subset U\) meets it. This again gives total dimension \(1+2=3\). There is no three-dimensional intersection because \(v_2,v_5\ne0\).

Projecting this proper incidence locus to \(\Pi_0\) proves the bound in (6). In particular, the part of \(W_9\cap D_C\) outside \(G\) has exactly one eight-dimensional component: an affine-three-space family over the good part of \(\Pi_0\). The bad locus contributes dimension at most \(3+4=7\).

## No eight-dimensional component is hidden inside G

Inside \(G\), the fourth physical equation is the irreducible Schubert divisor

\[
R=\{Y\in\operatorname{Gr}(3,H):Y\cap S\ne0\},
\qquad\dim R=8.
\tag{9}
\]

It is not contained in \(W_9\). Here is an explicit witness using (7):

\[
Y_0=\operatorname{span}
\bigl(v,\ e_1+e_3+e_5,\ e_2+e_4+e_6\bigr).
\tag{10}
\]

It belongs to \(R\) because it contains \(v\). To test membership in \(W_9\cap G\), note that this intersection consists precisely of the three-planes containing a two-plane \(T\in\Pi_0\): necessity follows by properness of the \(T\)-incidence, and sufficiency by extending \(T\) slightly outside \(H\).

At \(Y_0\), all three coordinate-pair blocks have rank two. A two-plane in \(Y_0\) that reduces all three pair ranks must have annihilator line in the intersection of their three column planes. Normals to these planes are

\[
(1,0,-1),\qquad(1,1,-1),\qquad(1,1,0).
\]

Their determinant is one. The intersection is zero, so no such \(T\) exists and \(Y_0\notin W_9\).

Therefore \(R\cap W_9\) has dimension at most seven. Any component of \(W_9\cap D_C\) lying in \(G\) has dimension at most seven as well.

## Completion for 21002

The divisor \(D_C\) does not contain \(W_9\), since over a good \(T\) it imposes a proper affine hyperplane on the extension space. Its restriction to the Cohen–Macaulay ninefold \(W_9\) is a Cartier nonzerodivisor. Hence the scheme \(W_9\cap D_C\) is Cohen–Macaulay and pure of dimension eight.

The preceding two sections show that its support is irreducible: it has one eight-dimensional component outside \(G\), and no eight-dimensional component inside \(G\). A generic point is smooth, because the good \(T\)-locus is smooth in the positroid base and the extension equation is a nonzero linear equation. The Cartier section is therefore generically reduced; Cohen–Macaulay unmixedness makes it reduced everywhere.

The image of source 21002 lies in this section. It is not contained in \(G\): its columns 7 and 8 are nonzero positive multiples, and the two external rows have the same nonzero sign modulo \(H\), so their contribution cannot cancel. The image has dimension eight, so it equals this irreducible reduced Cartier section.

Consequently its image is Cohen–Macaulay. The established \(R_1\) theorem proves normality. Equivalently, the four physical divisors form a reduced complete intersection whose other component is (9); linkage to that Cohen–Macaulay residual component gives the same \(S_2\) conclusion. The direct Cartier-section argument above does not require a new linkage theorem.

## Scope

All four six-direction eight-dimensional normality obligations in the U catalog are settled for every positive \(Z\). The seven-dimensional child images are now normal by the two-line theorem and its complete chart certificates, so the [completed catalog induction](rank-three-closure-catalog.md#completed-normality-target) also proves their full positive geometries. This conclusion uses the lower boundary results in addition to the normality proved here.

The proofs give normality and Cohen–Macaulayness. Rational singularities are not needed for the U induction and are not asserted for the Cartier-section models solely from the arguments here.
