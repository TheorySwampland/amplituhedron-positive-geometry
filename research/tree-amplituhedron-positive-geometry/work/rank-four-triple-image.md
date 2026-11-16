# Rank-four triple image

Date: 2026-11-15. Status: complete component classification and normality proof for all eight thirteen-dimensional image models in the first crossing layer; independent review pending. Six ambient triple intersections are irreducible reduced complete intersections and are intrinsically normal by the strengthened three-divisor theorem. The other two have a known Schubert component and the actual source image as its residual component. Linkage supplies Cohen–Macaulayness for the residual components; the established corank-one \(R_1\) theorem proves their normality.

These eight models represent the sixteen previously unmatched second-level source cells of the balanced separated \((4,9)\) facet. No full Grassmannian enumeration or primary-decomposition computation is used. The result closes this normality layer; it does not prove the full facet recursion in deeper codimension.

## Complete intersection table

Write \(E=\mathbb C^8\), \(L_I=\operatorname{span}\{Z_i:i\in I\}\), and

\[
D_I=\{Y\in\operatorname{Gr}(4,E):Y\cap L_I\ne0\}.
\]

Every eight external rows are independent. Consequently all dimensions in the following table follow from the label overlaps, except that a nine-label union spans E. The model order is the frozen order in [separated-model.json](rank-four/separated-model.json). The three pair dimensions are in the order AB, AC, BC.

| Model | Three physical supports A, B, C | Pair intersection dimension | Triple intersection dimension | Total span dimension | Number of components |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | 1256, 3456, 6789 | 2, 1, 1 | 1 | 8 | 1 |
| 2 | 1256, 2345, 6789 | 2, 1, 0 | 0 | 8 | 1 |
| 3 | 1256, 1289, 6789 | 2, 1, 2 | 0 | 7 | 1 |
| 4 | 1256, 3456, 5678 | 2, 2, 2 | 2 | 8 | 2 |
| 5 | 1256, 2345, 5678 | 2, 2, 1 | 1 | 8 | 1 |
| 6 | 1234, 1256, 5678 | 2, 0, 2 | 0 | 8 | 1 |
| 7 | 1234, 1256, 3456 | 2, 2, 2 | 0 | 6 | 2 |
| 8 | 1256, 1289, 5678 | 2, 2, 1 | 0 | 7 | 1 |

All components have dimension thirteen, and every triple scheme is reduced and a complete intersection. There is no model here with only two physical zeros and an unidentified extra boundary equation.

The exact source-to-model mapping, support dimensions, component descriptions, and proof references are retained in [triple-image.json](rank-four/triple-image.json). Its [short generator](rank-four/triple-image.py) reads the frozen support data and computes only this table.

## Six irreducible triples

Models 1, 2, 3, 5, 6, and 8 satisfy

\[
\dim(A\cap B),\dim(A\cap C),\dim(B\cap C)\leq2,
\qquad\dim(A\cap B\cap C)\leq1,
\qquad\dim(A+B+C)\geq7.
\tag{1}
\]

The [three-divisor irreducibility criterion](three-divisor-irreducibility.md) therefore applies. Here is its dimension argument in the present rank, to make the component assertion explicit.

Choose one witness line in each fixed four-plane. Independent triples form an irreducible open subset of \((\mathbb P^3)^3\), of dimension nine. Four-planes Y containing their three-dimensional span form \(\mathbb P^4\), giving one thirteen-dimensional incidence family.

Every dependent-witness case has image dimension at most twelve. If exactly two lines coincide, choose that line in the corresponding pair intersection and the third line in the remaining four-plane; then choose Y containing their two-plane. The dimension is at most

\[
(2-1)+3+\dim\operatorname{Gr}(2,6)=12.
\]

If all lines coincide, the bound is \(0+\dim\operatorname{Gr}(3,7)=12\). For three distinct dependent lines, their unique relation gives a point of

\[
\mathbb P\ker(A\oplus B\oplus C\longrightarrow E),
\]

of dimension \(11-\dim(A+B+C)\leq4\). Their two-plane is then contained in an eight-dimensional family of four-planes, again giving at most twelve dimensions.

A component of three equations in the sixteen-dimensional Grassmannian has dimension at least thirteen. Thus none of the dependent-witness images supplies another component, and the entire triple intersection has irreducible support of dimension thirteen.

At a generic independent-witness point, each \(Y\cap A_i\) is a line. The three divisor differentials evaluate a tangent map \(\phi:Y\to E/Y\) on three independent witness vectors, so they are independent. Equivalently, recovering the three kernel lines identifies this open set scheme-theoretically with an open part of the smooth incidence bundle. The triple is generically reduced. The three equations have the expected codimension and form a regular sequence, so the scheme is Cohen–Macaulay without embedded components; generic reducedness therefore proves reducedness everywhere.

Each cataloged source image is irreducible of dimension thirteen and lies in its triple. It equals the whole triple intersection. The strengthened [three-divisor theorem](three-divisor-irreducibility.md) also bounds the entire codimension-one singular locus intrinsically, so all six intersections are normal without requiring a source-image presentation. The [global corank-one image theorem](corank-one-normality-route.md#projective-fiber-and-global-rank-bound) supplies an alternative \(R_1\) input in these particular applications.

## A generic coordinate-intersection lemma

The following observation identifies the source component in the two reducible cases. Let S be a coordinate support and J its complement in \([9]\). Suppose the generic source rank \(r_M(J)\) is smaller than \(|J|\). For any fixed full-support external kernel, the generic image satisfies

\[
\dim(Y\cap L_S)=4-r_M(J).
\tag{2}
\]

Indeed, modulo \(L_S\), the external map on \(\mathbb C^J\) has the one-dimensional full-support kernel obtained by restricting the external circuit. Its restriction to the source row space preserves rank unless that fixed kernel lies in the proper row space of \(C_J\). This exceptional condition is not identically satisfied: independent diagonal rescaling of the J-columns preserves the source positroid, while the inverse diagonal orbit of a full-support kernel is dense in \(\mathbb C^J\). It cannot stay inside a proper linear subspace. Thus the projected rank is generically \(r_M(J)\), proving (2).

This is a generic complex-source statement for every fixed full-support kernel. It makes no unwarranted pointwise claim at arbitrary complex rank-degenerate source matrices.

## Model 4: common two-plane

For model 4, put

\[
S=L_{56},\qquad P=L_{12},\qquad Q=L_{34},\qquad R=L_{78}.
\]

These are four independent two-dimensional summands of E. The triple is

\[
X_4=D_{S+P}\cap D_{S+Q}\cap D_{S+R}.
\]

The [common-two-plane linkage theorem](rank-four-crossing-linkage.md) proves the reduced decomposition

\[
X_4=B_4\cup M_4,
\qquad B_4=\{Y:Y\cap S\ne0\},
\tag{3}
\]

with exactly two thirteen-dimensional components. The Schubert component \(B_4\) is Cohen–Macaulay. The residual component \(M_4\) is Cohen–Macaulay by linkage in the reduced triple complete intersection. That proof includes all rank-degenerate strata and generic transversality of both components; it does not infer depth merely from a dense open parametrization.

The model-4 source has window

\[
[6,7,4,8,10,12,9,14,11]
\]

and conditions \(r_{34}\leq1\), \(r_{129}\leq2\), \(r_{789}\leq2\), \(r_{12789}\leq3\). Its restriction to \(J=1234789\) has rank four: for example, 1378 is a basis. Formula (2) shows that the generic target has \(Y\cap L_{56}=0\). Its thirteen-dimensional image is therefore \(M_4\), rather than the Schubert component. The image \(R_1\) theorem and linkage supply normality for this actual source image.

## Model 7: six-plane residual

Put

\[
H=L_{123456}=P\oplus Q\oplus R,
\qquad P=L_{12},\ Q=L_{34},\ R=L_{56}.
\]

The triple is

\[
X_7=D_{P+Q}\cap D_{P+R}\cap D_{Q+R}.
\tag{4}
\]

Its two components are

\[
B_7=\{Y:\dim(Y\cap H)\geq3\},
\qquad
M_7=\overline{\{Y\in X_7:\dim(Y\cap H)=2\}}.
\tag{5}
\]

The first is a codimension-three Schubert variety. Every four-plane Y meets H in dimension at least two. On the locus of intersection dimension two, let \(T=Y\cap H\). The three incidence equations are exactly

\[
\Delta_{12}(T)=\Delta_{34}(T)=\Delta_{56}(T)=0
\quad\text{in }\operatorname{Gr}(2,H).
\tag{6}
\]

This is the irreducible five-dimensional positroid with three parallel pairs. Choosing a complement F of H, an extension Y is specified by a linear map \(F\to H/T\). Thus the open part of \(M_7\) is an affine eight-space bundle over (6), irreducible of dimension thirteen. The alternative \(\dim(Y\cap H)\geq3\) gives precisely \(B_7\). This exhausts the components.

They are distinct. Choose bases \(p_1,p_2\), \(q_1,q_2\), \(r_1,r_2\) for the three summands and put

\[
T_3=\langle p_1+q_1,\ p_2+r_1,\ q_2+r_2\rangle.
\]

The intersections of \(T_3\) with \(P+Q,P+R,Q+R\) are the three independent displayed lines. No two-plane in \(T_3\) meets all three. Therefore \(Y=T_3+\langle f\rangle\), with \(f\notin H\), belongs to \(B_7\) but not \(M_7\), by properness of the incidence choosing T in (6).

The triple scheme is generically reduced along \(M_7\): on its open bundle chart the equations are the three disjoint pair determinants in (6), with independent derivatives at generic rank-one pair blocks. At the displayed point of \(B_7\), the three divisor covectors may be chosen equal because \(Y+(P+Q)=Y+(P+R)=Y+(Q+R)=Y+H\). Their evaluations on the three independent witness lines are nevertheless independent tangent functionals. Hence this component also appears with multiplicity one. The pure codimension-three complete intersection is therefore reduced.

Locally in the smooth Grassmannian,

\[
I_{X_7}=I_{B_7}\cap I_{M_7},
\qquad I_{X_7}:I_{B_7}=I_{M_7}.
\]

The components are geometrically linked by the regular sequence of the three divisor equations. Since \(B_7\) is Cohen–Macaulay, so is \(M_7\). This is the standard complete-intersection linkage theorem, applied locally; no arithmetical Cohen–Macaulay hypothesis on a projective embedding is needed. A primary formulation is [Franco–Kleiman–Lascu, *Gherardelli linkage and complete intersections*, Proposition 2.1](https://arxiv.org/abs/math/0003075). The complete direct argument is recorded in [rank-four-triple-support.md](rank-four-triple-support.md).

The model-7 source has window

\[
[6,7,4,10,8,12,9,11,14]
\]

and conditions \(r_{34}\leq1\), \(r_{789}\leq2\), \(r_{12789}\leq3\), \(r_{56789}\leq3\). Here \(r_M(789)=2\), so formula (2) gives \(\dim(Y\cap H)=2\) generically. Its thirteen-dimensional image is \(M_7\). The established \(R_1\) then proves normality.

## Duality of the two reducible types

There is also a direct explanation for the paired residual pictures. Choose a complement F of H in the model-7 arrangement. In the dual eight-space,

\[
(P+Q)^\perp=R^*\oplus F^*,\qquad
(P+R)^\perp=Q^*\oplus F^*,\qquad
(Q+R)^\perp=P^*\oplus F^*.
\]

These three four-planes have the common two-plane \(F^*\). Under \(Y\mapsto Y^\perp\), incidence with a four-plane is preserved, and

\[
\dim(Y\cap H)\geq3
\quad\Longleftrightarrow\quad
Y^\perp\cap F^*\ne0.
\]

Thus model 7 is the Grassmann-dual common-two-plane arrangement. The direct description (5)–(6) additionally identifies exactly which component is the cataloged source image. This is a complex geometric identification; it does not identify the two real positive regions or their orientations.

## Consequence for the local recursion

All eight complex source-image models, hence all sixteen represented crossing sources, are now normal and Cohen–Macaulay for every positive \(9\times8\) external matrix. Six are themselves reduced complete intersections; two are residual to the displayed Schubert components. Rational singularities are not inferred solely from these complete-intersection and linkage arguments.

Together with the earlier loop, disjoint-block, two-chain, laminar, and fixed-subspace incidence results, this proves ambient normality for all eleven first-level and all 63 second-level source images in [the local separated-boundary catalog](rank-four-separated-boundary.md). The actual positive pair in each case remains its compact positroid source image, not the entire real locus of the algebraic incidence variety.

The structural limitation is now later in the recursion: third and deeper noncollapsed source boundaries still require a closed normality argument. No claim here proves the full balanced rank-four separated facet or the general tree-amplituhedron proposition.
