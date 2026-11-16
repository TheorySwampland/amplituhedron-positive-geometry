# Residual component of the six-label triple intersection

Research date: 2026-11-15. Status: complete complex component and normality argument for model 7, independent review pending. Models 6 and 8 are summarized at the end. These statements concern the complex image varieties; the actual positive region remains the compact source image specified by its positroid.

The model numbering and source dimensions come from [rank-four/separated-model.json](rank-four/separated-model.json). No source enumeration is used here.

## Two component decomposition

Work in E of dimension eight and write

\[
H=L_{123456}=P\oplus Q\oplus R,
\qquad P=L_{12},\ Q=L_{34},\ R=L_{56},
\]

where each summand has dimension two. Positive external data guarantee independence of these six rows. Put

\[
A=P\oplus Q,\qquad B=P\oplus R,\qquad C=Q\oplus R,
\]

and consider the scheme

\[
X=D_A\cap D_B\cap D_C
=D_{1234}\cap D_{1256}\cap D_{3456}
\subset\operatorname{Gr}(4,E).
\tag{1}
\]

There are exactly two irreducible components, both of dimension thirteen:

\[
S=\{Y:\dim(Y\cap H)\geq3\},
\tag{2}
\]

and

\[
M=\overline{\{Y\in X:\dim(Y\cap H)=2\}}.
\tag{3}
\]

The first is an ordinary codimension-three Schubert variety. If \(\dim(Y\cap H)\geq3\), that intersection meets every four-plane A,B,C in H, so S lies in X.

Every four-plane Y meets H in dimension at least two. On the open locus where this dimension is exactly two, put \(U=Y\cap H\). Then

\[
Y\in X\iff U\cap A,U\cap B,U\cap C\ne0
\iff\Delta_{12}(U)=\Delta_{34}(U)=\Delta_{56}(U)=0.
\tag{4}
\]

The three equations on the right define the rank-two positroid variety T in \(\operatorname{Gr}(2,H)\) with parallel pairs 12,34,56. Its dimension is five. For a direct irreducibility argument, its framed matrix locus is the full-rank open part of the product of three rank-at-most-one \(2\times2\) determinantal varieties; dividing by the row-frame group preserves irreducibility and gives dimension \(3\cdot3-4=5\).

Choose a complement F to H in E. For fixed U, a plane Y with \(Y\cap H=U\) is exactly the inverse image of the graph of a linear map

\[
F\longrightarrow H/U.
\]

Thus the open locus in (3) is an affine-space bundle of relative dimension eight over T. It is irreducible of dimension thirteen. Since every point of X either belongs to this locus or to S, equations (2)–(3) exhaust the components.

They are distinct. For example, choose bases \(p_1,p_2\) of P, \(q_1,q_2\) of Q, and \(r_1,r_2\) of R, and set

\[
W=\langle p_1+q_1,\ p_2+r_1,\ q_2+r_2\rangle\subset H.
\]

The intersections of W with A,B,C are respectively the three independent displayed lines. Therefore no two-plane in W meets all three. Taking \(Y=W+\langle f\rangle\), with \(f\notin H\), gives a point of S outside M: the proper incidence choosing a two-plane U satisfying (4) shows that every point of M has such a U contained in \(Y\cap H\).

## Reduced complete intersection

The support of (1) has pure dimension thirteen inside the smooth sixteen-dimensional Grassmannian. The three local equations consequently form a regular sequence. Thus X is a Cohen–Macaulay complete intersection, with no embedded associated component.

It is generically reduced along M. On the open locus \(\dim(Y\cap H)=2\), the bundle description identifies the equations with the three minors in (4). In the framed matrix space their derivatives are independent at a point where each two-column block has rank exactly one: the three determinants use disjoint matrix blocks, and each individual determinant has nonzero differential at rank one. Passing to the Grassmannian frame quotient and then taking the affine-space bundle preserves smoothness at such a generic point.

It is also generically reduced along S. Use the point Y constructed above and write its three witness lines as \(\ell_A,\ell_B,\ell_C\). They are independent and \(Y\cap A,Y\cap B,Y\cap C\) have dimension one. At a smooth point of a Schubert divisor D_A, its tangent equation on

\[
T_Y\operatorname{Gr}(4,E)=\operatorname{Hom}(Y,E/Y)
\]

has the form \(\phi\mapsto\lambda_A(\phi(v_A))\), where \(0\ne v_A\in\ell_A\) and \(\lambda_A\) annihilates \((Y+A)/Y\). Here \(Y+A=Y+B=Y+C=Y+H\), so the three nonzero covectors \(\lambda_A,\lambda_B,\lambda_C\) may be chosen equal. Their evaluations at the three independent witness vectors are independent linear functionals of \(\phi\). Hence the three equations meet transversely at this point of S.

A Cohen–Macaulay scheme with no embedded component that is generically reduced on every component is reduced. Therefore

\[
X=S\cup M
\]

scheme-theoretically, with both components appearing with multiplicity one.

## Linkage and normality of the residual component

Locally in the smooth Grassmannian, let I be the complete-intersection ideal of X and let \(I_S,I_M\) be the prime ideals of its two components. Reducedness gives

\[
I=I_S\cap I_M,
\qquad I:I_S=I_M.
\tag{5}
\]

The equality on the right follows because the distinct equal-height primes do not contain one another. Thus M is precisely the residual scheme of S in X.

The Schubert variety S is Cohen–Macaulay. The Peskine–Szpiro linkage theorem therefore makes M Cohen–Macaulay as well. The exact version needed is: inside a Gorenstein scheme, the residual of a pure codimension-zero Cohen–Macaulay subscheme is Cohen–Macaulay and the linkage is mutual. [Franco–Kleiman–Lascu, *Gherardelli linkage and complete intersections*, Proposition 2.1](https://arxiv.org/abs/math/0003075).

After the source identification in the next section, the established [corank-one image theorem](corank-one-normality-route.md#projective-fiber-and-global-rank-bound) supplies \(R_1\) for M. Cohen–Macaulayness supplies \(S_2\), so Serre's criterion proves that M is normal. No rational-singularity conclusion is inferred from linkage alone.

## Identification of the cataloged source image

Model 7 has source key `6-7-4-10-8-12-9-11-14`, dimension thirteen, and generic fiber dimension zero. Its exact source conditions are

\[
r_C(34)\leq1,\qquad r_C(789)\leq2,
\qquad r_C(12789)\leq3,\qquad r_C(56789)\leq3.
\tag{6}
\]

Its cataloged physical zeros are precisely the three supports in (1). Hence its irreducible thirteen-dimensional image lies in X. To determine the component, it suffices to show that a generic image has \(\dim(Y\cap H)=2\).

Diagonal coordinate scaling preserves the source and carries any full-support kernel to the line spanned by \((1,\ldots,1)\). Normalize the external map in these coordinates as

\[
Z=\begin{pmatrix}I_8\\-1\ -1\ \cdots\ -1\end{pmatrix}.
\]

Then H is spanned by the first six target coordinates. The projection of \(Y=CZ\) to E/H is represented by the two columns

\[
C_7-C_9,\qquad C_8-C_9.
\tag{7}
\]

On the dense source cell, the three columns \(C_7,C_8,C_9\) have rank two. Write their unique relation as

\[
\gamma_7C_7+\gamma_8C_8+\gamma_9C_9=0.
\]

The columns in (7) are independent exactly when \(\gamma_7+\gamma_8+\gamma_9\ne0\). This inequality holds generically: independently rescaling source columns preserves the positroid, and changes the nonzero relation coefficients inversely, so their sum is not identically zero on that torus orbit.

It follows that \(\operatorname{rank}(Y\to E/H)=2\), hence \(\dim(Y\cap H)=2\) generically. The source image therefore equals M, not S. Together with (5) and the completed-graph \(R_1\) result, this proves normality of the actual model-7 complex image for every full-support kernel, including every positive \(9\times8\) external matrix.

## Component overlap

On the dense stratum of S with \(\dim(Y\cap H)=3\), let \(W=Y\cap H\). The condition \(Y\in M\) is that W contain a two-plane in T. Thus the component overlap is controlled there by the Chow–Lam locus of the three-parallel-pair positroid in \(\operatorname{Gr}(3,H)\). It is the quadratic condition

\[
p_{123}(W)p_{456}(W)-p_{124}(W)p_{356}(W)=0.
\]

This published formula is [Pratt–Sturmfels, *The Chow-Lam Form*, Example 4.1](https://arxiv.org/html/2401.10795v2#S4). It gives a concrete codimension-one overlap inside S, rather than identifying the entire Schubert component with the source image.

## Other two support patterns

For model 6, write E as the direct sum of the two-planes on 12,34,56,78. Its three four-planes are \(P+Q,P+R,R+S\). Independent three-line witnesses give one irreducible incidence of dimension \(9+4=13\). Coincident witnesses give image dimension at most twelve. Three distinct dependent witnesses force the first line into P and the third into R, giving image dimension at most ten. Hence the triple intersection is irreducible. The auxiliary block order \((Q,P,R,S)\) makes all three supports consecutive; their scheme intersection is reduced and its unique component is a normal positroid variety. The cataloged thirteen-dimensional image equals this component.

For model 8, write \(P=L_{12},R=L_{56},T=L_{89},U=L_{78}\), with \(T\cap U=\langle Z_8\rangle\). Its four-planes are \(P+R,P+T,R+U\). Independent witnesses again give an irreducible thirteen-dimensional incidence. Coincident witness cases have image dimensions at most twelve, twelve, and eleven. For three distinct dependent witnesses, their components outside \(P+R\) must cancel along \(Z_8\). When these components are nonzero, normalize the latter two witness vectors as \(p+Z_8,r+Z_8\), giving at most four parameters for their span; a four-plane containing that two-plane contributes eight more. The zero-component case is smaller. Thus no second thirteen-dimensional component occurs.

At a generic independent-witness point of model 8, each individual incidence is rank one and the three divisor differentials are independent because they evaluate tangent maps on independent witness vectors. Its triple scheme is therefore an irreducible reduced complete intersection of dimension thirteen. It is Cohen–Macaulay, and equals the cataloged image by dimension. The established image \(R_1\) theorem proves normality. This argument makes no assertion about the whole triple intersection for model 7, which has the additional Schubert component (2).
