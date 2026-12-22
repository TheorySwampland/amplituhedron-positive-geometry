# Rank-three eight-dimensional image

Date: 2026-11-15. Scope: the eight connected five-direction, one-three-point-line models in the balanced $(3,8)$ closure catalog. Status: five adapted-basis positroid proofs and the residual complete-intersection proof for ID 18683 are complete below; the linked-intersection and flag-collapse proofs for IDs 19071 and 23092 are recorded in [five-direction-model.md](five-direction-model.md). Independent review remains pending.

## Result and input

Let $Z$ be positive of size $8\times7$, let $L_J=\operatorname{span}\{Z_j:j\in J\}$, and write $D_J=\{Y:Y\cap L_J\ne0\}$ for four-element J. The target is $X=\operatorname{Gr}(3,7)$, of dimension twelve. All eight reduced complex image closures below are normal; the proofs establish Cohen–Macaulayness or a stronger condition, then use the already proved $R_1$ theorem when necessary.

The IDs, source ranks and image dimensions come from the exact [closure catalog](rank-three/closure-catalog.json). Each model has source and image dimension eight. No new source enumeration or numerical verification is used here. The frontier, unit residue and uniqueness results are inherited from [the U closure theorem](rank-three-u-closure.md); this note addresses the remaining algebraic normality condition only.

| ID | Parallel class of size at least two | Additional rank-two flat | Algebraic image proof |
| ---: | --- | --- | --- |
| 19061 | $34,678$ | $345678$ | Flag Schubert variety |
| 18413 | $34,678$ | $12678$ | Positroid component in an adapted basis |
| 18427 | $34,678$ | $15678$ | Positroid component in an adapted basis |
| 11349 | $34,678$ | $1234$ | Positroid component in an adapted basis |
| 21008 | $34,678$ | $2345$ | Positroid component in an adapted basis |
| 18683 | $34,56,78$ | $1278$ | Complete-intersection linkage to a Cohen–Macaulay union |
| 19071 | $34,56,78$ | $345678$ | Intersection of linked Cohen–Macaulay components; Gorenstein |
| 23092 | $34,56,78$ | $23456$ | Explicit flag-collapse calculation |

All geometric arguments below use only nonvanishing of the ordered seven-row minors and positivity when distinguishing the desired residual component. They require no further genericity of Z.

## Five adapted-basis model

Put $F=L_{125}$ and $E=L_{12345}$, of dimensions three and five. The parent source with parallel classes $34,678$ has the nine-dimensional flag Schubert image

$$
\mathcal F=\{Y:\dim(Y\cap E)\geq2,\ \dim(Y\cap F)\geq1\}.
$$

This parent identification was proved for ID 18409 in [the nine-dimensional theorem](rank-three-u-closure.md#nine-dimensional-normality-theorem). Each of the first five sources adds a rank-two flat, hence gives a supported target line in its complementary label span.

For cyclic interval coordinate spaces, these are cyclic interval-rank conditions on Y. Their common locus is a union of positroid varieties. Thus any maximal-dimensional irreducible component identified by the incidence count is a positroid variety in the chosen basis, and is normal and Cohen–Macaulay. This uses the interval-rank description and normality theorem of [Knutson–Lam–Speyer](https://arxiv.org/abs/1111.3660). The basis change is complex algebraic and need not preserve the standard positive Grassmannian: it is used only to prove normality of the complex closure.

### Shorter flag

For ID 19061, the extra supported line lies in $L_{12}\subset F$. Its image is

$$
\{Y:\dim(Y\cap E)\geq2,\ \dim(Y\cap L_{12})\geq1\}.
$$

This is the irreducible flag Schubert variety with index $(2,5,7)$, of dimension eight. The source image is contained in it and has the same dimension, so they agree.

### Two three-planes inside the five-plane

For ID 18413 take $G=L_{345}$; for ID 18427 take $G=L_{234}$. In both cases $G\subset E$, $\dim G=3$, $\dim(F\cap G)=1$, and $F+G=E$. The target image is the eight-dimensional component of

$$
\{Y:\dim(Y\cap E)\geq2,\ Y\cap F\ne0,\ Y\cap G\ne0\}.
\tag{1}
$$

Choose a basis with $F=\langle e_1,e_2,e_3\rangle$, $G=\langle e_3,e_4,e_5\rangle$, and $E=\langle e_1,\ldots,e_5\rangle$. All three subspaces are cyclic coordinate intervals.

The largest incidence stratum has $P=Y\cap E$ a two-plane spanned by distinct lines in F and G. Choosing those lines gives dimension $2+2=4$; extending P to a Y not contained in E gives a four-dimensional open subset of $\mathbb P(\mathbb C^7/P)$. This stratum is irreducible of dimension eight. If both selected lines coincide, they are the fixed line $F\cap G$; the P-family then has dimension three and the Y-family has dimension at most seven. The locus $Y\subset E$ has dimension at most six. Thus (1) has a unique eight-dimensional component. The source image equals that component and is consequently a normal Cohen–Macaulay positroid variety in this basis.

### A four-plane crossing the flag

For ID 11349 take $L=L_{5678}$; for ID 21008 take $L=L_{1678}$. Here

$$
\dim(E\cap L)=2,\qquad \dim(F\cap L)=1.
$$

Write $K=E\cap L$. The eight-dimensional target component is contained in $\mathcal F\cap D_L$. There is an adapted basis with

$$
F=\langle e_1,e_2,e_3\rangle,\quad
E=\langle e_1,\ldots,e_5\rangle,\quad
L=\langle e_5,e_6,e_7,e_1\rangle.
\tag{2}
$$

Again all defining spaces are cyclic intervals.

For generic $P=Y\cap E$, the condition $P\cap F\ne0$ describes an irreducible five-dimensional Schubert divisor in $\operatorname{Gr}(2,E)$. When $P\cap K=0$, choosing the extension line of Y inside the image of L in $\mathbb C^7/P$ gives a three-dimensional open subset of $\mathbb P^3$. Thus there is one irreducible eight-dimensional stratum. If $P\cap K\ne0$, a P meeting both F and K has dimension at most three: distinct lines contribute $2+1=3$, and the common-line case contributes three as well. Extending P gives total dimension at most seven. The locus $Y\subset E$ has dimension at most six. Therefore the unique eight-dimensional component is the source image and is a normal Cohen–Macaulay positroid component in the basis (2).

## Residual model 18683

Put $L=L_{12}$, $A=L_{34}$, $B=L_{56}$, $C=L_{78}$ and $E=L_{123456}=L+A+B$. The [nine-dimensional linkage theorem](rank-three-u-closure.md#residual-component-linked-to-x_12) gives a reduced complete intersection

$$
D_{1256}\cap D_{1234}\cap D_{1278}
=W_9\cup X_L,
\qquad X_L=\{Y:Y\cap L\ne0\},
\tag{3}
$$

with both components normal and Cohen–Macaulay. The source of $W_9$ has the three parallel classes $34,56,78$.

Consider the four-divisor intersection

$$
T=D_{1256}\cap D_{1234}\cap D_{1278}\cap D_{3456}.
\tag{4}
$$

It has exactly three eight-dimensional irreducible components:

$$
W_{18683},\qquad
S=X_L\cap D_{3456},\qquad
R=\operatorname{Gr}(3,E)\cap D_{1278}.
\tag{5}
$$

The next argument proves this component statement, generic reducedness and the Cohen–Macaulayness needed for linkage.

### Component count

Outside $X_L$, projection along L identifies Y with a three-plane $P\subset Q=\mathbb C^7/L$ and a graph map $f:P\to L$. The images of A, B and C in Q are two-planes, pairwise disjoint, spanning Q of dimension five. Their six spanning vectors have one relation, whose part in each block is nonzero. Write its three block directions as $a_0,b_0,c_0$, with $a_0+b_0+c_0=0$.

The first three divisor equations say that P meets all three block planes. On the dense stratum, these three intersection lines are independent and determine P. The P-family is thus an open subset of $(\mathbb P^1)^3$, of dimension three, and the graph map contributes six dimensions.

The complement of this dense P-stratum has dimension at most two. If the three intersection lines are distinct but dependent, their directions must be $a_0,b_0,c_0$; P then contains their fixed two-plane and varies in $\mathbb P^2$. If P contains an entire block plane, its two other intersection conditions determine P uniquely. These bounds also cover their overlaps.

Choose the quotient splitting so A and B lift into E. On the dense stratum, write the intersection lines as $g_A,g_B,g_C$. If $g_C\not\subset A+B$ in Q, then $P\cap(A+B)=g_A+g_B$ and the fourth equation is

$$
\det\bigl(f|_{g_A+g_B}\bigr)=0.
\tag{6}
$$

This is an irreducible determinant hypersurface in the six affine graph coordinates. Its closure is one irreducible eight-dimensional component. Its generic source lift has $\operatorname{rank}C_{1278}\leq2$, so dimension and the source catalog identify it as $W_{18683}$.

The other dense-base possibility is $g_C=c_0\subset A+B$. Then $P\subset A+B$ and every graph has $Y\subset E$; the fourth divisor vanishes automatically. This is the component R in (5). It is distinct from (6), since a generic graph still has nonzero determinant on $g_A+g_B$.

No additional eight-dimensional component comes from the exceptional P-stratum. If $P\not\subset A+B$, (6) imposes one nonzero determinant condition on a six-dimensional graph space, giving dimension at most $2+5=7$. If $P\subset A+B$, the family of exceptional P is at most one-dimensional, giving dimension at most $1+6=7$. The entire contribution from $X_L$ in (3) is S. Since L and $L_{3456}$ are disjoint, S is the irreducible eight-dimensional incidence variety parametrized generically by its two distinct intersection lines and one further vector. This proves (5) and the expected dimension of (4).

### Reducedness

The four Cartier equations in (4) have height four in the smooth twelve-fold X, hence form a local regular sequence. The resulting scheme is Cohen–Macaulay with no embedded components. It is generically reduced on $W_{18683}$ by the rank-one determinant locus (6).

It is generically reduced on S because the first three divisor equations are transverse on a dense open subset of $X_L$, and $D_{3456}$ cuts S transversely there. This open subset meets S: the three normal directions in (3) depend only on the quotient two-plane $(Y+L)/L$, while the graph lift can be chosen to meet $L_{3456}$ without changing them.

For R there is an explicit transverse point. Complex changes of basis and nonzero external row scalings reduce any full-support circuit to $Z_1=e_1,\ldots,Z_7=e_7$, $Z_8=e_1+\cdots+e_7$. Let Y in E be represented by the three-by-six matrix whose blocks $12|34|56$ are

$$
(e_2,e_3)\mid(e_1,e_3)\mid(e_1,e_2).
$$

The sum of its rows is $(1,1,1,1,1,1)$, so Y meets $L_{1278}\cap E=L_{12}+\langle e_3+e_4+e_5+e_6\rangle$ in a line. It does not meet $L_{12}$. The normal differentials of $D_{1256},D_{1234},D_{3456}$ along $\operatorname{Gr}(3,E)$ evaluate on three independent coordinate lines in Y, hence are independent. The remaining divisor $D_{1278}$ is smooth inside that Grassmannian at the chosen point. Thus all four divisor equations are transverse there. This proves generic reducedness on R, and therefore T is reduced.

### Cohen–Macaulay residual linkage

Both S and R are normal Cohen–Macaulay varieties. S is a common-basis positroid incidence variety for the disjoint spaces $L_{12},L_{3456}$. R is the Schubert divisor in $\operatorname{Gr}(3,E)$ defined by meeting the three-plane $L_{1278}\cap E$.

Their scheme intersection is exactly

$$
S\cap R=\{Y\subset E:Y\cap L_{12}\ne0\},
\tag{7}
$$

a seven-dimensional Schubert variety. Scheme-theoretically, $D_{3456}$ vanishes identically on $\operatorname{Gr}(3,E)$, and $D_{1278}$ vanishes identically on $X_L$; thus their added equations disappear in the sum of the two ideals, leaving the usual reduced Schubert ideal of (7).

The standard exact sequence for the union

$$
0\longrightarrow\mathcal O_{S\cup R}
\longrightarrow\mathcal O_S\oplus\mathcal O_R
\longrightarrow\mathcal O_{S\cap R}\longrightarrow0
$$

and the depth lemma make $S\cup R$ Cohen–Macaulay of pure dimension eight. In the reduced complete intersection T, the ideal of $W_{18683}$ is the residual colon ideal to this union, and conversely. Complete-intersection linkage in the smooth ambient Grassmannian preserves Cohen–Macaulayness. Therefore $W_{18683}$ is Cohen–Macaulay. The general image $R_1$ theorem proves it normal.

## Linked intersection 19071 and flag collapse 23092

The separate [five-direction model note](five-direction-model.md) records the remaining two proofs with their own algebraic input. ID 19071 is the reduced irreducible intersection $W_9\cap X_L$ of the two components in (3). Geometric linkage makes this intersection Gorenstein; the quotient determinant calculation establishes irreducibility and generic reducedness. The image $R_1$ property then gives normality.

For ID 23092, the independent flag-collapse argument addresses the same source model directly. Its construction and finite cohomology calculation are kept in that note rather than inferred from the other seven cases. No full positive-geometry claim follows from normality of these eight images alone: their remaining lower image closures must satisfy the same normality condition in the established recursive theorem.
