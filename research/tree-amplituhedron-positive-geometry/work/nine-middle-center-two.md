# Center-two incidence image

Date: 2026-11-15. Status: complete intrinsic normality and top-form vanishing proof; independent review pending. No rational-singularity conclusion for the final eightfold is inferred. The theorem applies to the two center-weight-two reflection orbits in the nine-point middle recursion for every positive external matrix.

## Incidence theorem

Let E have dimension seven. Suppose

$$
\dim A=3,\quad \dim B=\dim C=4,\quad
A\oplus B=E,\quad
\dim(A\cap C)=\dim(B\cap C)=1.
\tag{1}
$$

Then

$$
X=\{Y\in\operatorname{Gr}(3,E):
Y\cap A\ne0,\quad Y\cap B\ne0,\quad Y\cap C\ne0\}
\tag{2}
$$

is reduced, irreducible, Cohen–Macaulay and normal of dimension eight. Its dualizing sheaf has no global sections:

$$
H^0(X,\omega_X)=0.
\tag{3}
$$

All intersections in (2) carry their natural determinantal scheme structure. The proof establishes their expected dimensions, rather than taking one component of an unspecified excess intersection.

## Dimension and depth

Write $X_A=\{Y:Y\cap A\ne0\}$, the normal Cohen–Macaulay ten-dimensional Schubert variety. The intersection $R=X_A\cap D_B$ is irreducible of dimension nine: choose lines $a\subset A$, $b\subset B$, necessarily independent, and then a three-plane containing their sum. The parameter count is $2+3+4=9$, and generic intersection lines are unique. The incidence is proper and covers the whole locus. The equation of $D_B$ is nonzero on $X_A$, as witnessed by $Y=A$, so R is a Cartier section of $X_A$. It is generically smooth and thus reduced and Cohen–Macaulay.

The further equation $D_C$ is nonzero on R. In the quotient $E/C$, the image of A has dimension two and the image of B is the whole three-dimensional quotient. Choose $a\in A$ and $b\in B$ with independent quotient images, and complete them by a third vector whose quotient is independent. Their span belongs to R and avoids C. Therefore $R\cap D_C$ is pure Cohen–Macaulay of dimension eight.

The independent-witness locus is the image of the open set of independent lines in $\mathbb P(A)\times\mathbb P(B)\times\mathbb P(C)$; it is irreducible of dimension $2+3+3=8$. Generic Y recovers all three lines and is smooth. All dependent-witness loci have dimension at most seven. Coincidence of the A and C lines fixes the line $A\cap C$ and gives at most $3+4=7$ parameters; coincidence of the B and C lines gives at most $2+4=6$. The A and B lines cannot coincide.

For three distinct dependent lines, the C line has nonzero A and B components under $E=A\oplus B$, which uniquely determine the other two lines. Thus their two-dimensional span P varies in dimension at most three. Extending P to Y adds four parameters, again giving at most seven. Every point has witness lines, so the independent locus supplies the unique eight-dimensional component. Generic smoothness and Cohen–Macaulayness imply reducedness and irreducibility of X.

## Codimension-one regularity

First discard higher incidence. The locus $\dim(Y\cap A)\geq2$ has dimension at most six even before imposing the other equations. A point with $\dim(Y\cap B)\geq2$ and $Y\cap A\ne0$ has the form $Y=P_B+a$, with $P_B\in\operatorname{Gr}(2,B)$ and $a\in\mathbb P(A)$, so its dimension is at most $4+2=6$.

When the A and B intersections are unique lines a,b, put $P=a+b$. If $\dim(Y\cap C)\geq2$, then $P\cap C\ne0$. The family of such P has dimension at most three: a mixed line in C determines a,b by its A/B projections; a pure A line is the fixed $A\cap C$ and permits three parameters for b; the pure B case permits two. If $P\cap C$ is a line, the allowed extension $Y/P$ lies in the projectivized three-dimensional image of C, adding two parameters. If $P\subset C$, then $P=(A\cap C)+(B\cap C)$ is fixed and the extension adds four. Hence this higher-C-incidence locus has dimension at most five, outside the previously discarded sets.

It remains to examine points with three unique intersection lines. At such a point the conormal contribution of $X_A$ is

$$
a\otimes (Y+A)^\perp,
$$

of dimension two. Those of $D_B,D_C$ are $b\otimes\beta$ and $c\otimes\gamma$, where $\beta,\gamma$ annihilate $Y+B,Y+C$, respectively. Independent a,b,c plainly give four independent equations.

If a,b,c are distinct and dependent, rescale so $c=a+b$. A nontrivial conormal relation would force $\beta$ and $\gamma$ proportional and $\gamma\in(Y+A)^\perp$. Their common hyperplane would then contain both A and B, contradicting $A+B=E$.

If $a=c$, failure of independence requires $\gamma\in(Y+A)^\perp$, equivalently $Y\subset A+C$, a six-space. Such a Y contains the fixed line $A\cap C$ and meets the three-space $B\cap(A+C)$, so this exceptional locus has dimension at most five. If $b=c$, dependence would force $Y+B=Y+C$, impossible because $B+C=E$. Thus every singular point lies in a subset of dimension at most six. Since $\dim X=8$, X satisfies $R_1$. Together with Cohen–Macaulayness this proves normality.

## Top-form vanishing

There is a direct dualizing calculation, with no purity assumption about an auxiliary four-divisor intersection. Resolve $X_A$ by retaining its line in A:

$$
\widetilde X_A=\{(a,Y):a\subset A,\ a\subset Y\}
\longrightarrow\mathbb P(A)=\mathbb P^2.
$$

The fiber is $\operatorname{Gr}(2,6)$. Let h be the base hyperplane class and L the relative Plücker class. The target Plücker class is $H=h+L$, and the canonical class is

$$
K_{\widetilde X_A}=-5h-6L=-6H+h.
$$

For $j=1,2$, the restriction of $\omega_{\widetilde X_A}(jH)$ to a Grassmannian fiber is $\mathcal O(j-6)$, hence acyclic. Indeed it is $K_{\operatorname{Gr}(2,6)}\otimes\mathcal O(j)$, so Kodaira vanishing removes all higher cohomology, while its negative ample degree excludes global sections. The relative fiber cohomology therefore gives complete acyclicity. The untwisted canonical sheaf has cohomology only in degree ten, since this smooth Grassmann bundle is rational with vanishing higher structure-sheaf cohomology.

Schubert rational singularities transfer these assertions to $\omega_{X_A}(jH)$. The two Cartier equations $D_B,D_C$ form a regular sequence on $X_A$ and on its canonical module. Adjunction and the dualizing Koszul complex give

$$
0\longrightarrow\omega_{X_A}
\longrightarrow\omega_{X_A}(H)^{\oplus2}
\longrightarrow\omega_{X_A}(2H)
\longrightarrow\omega_X\longrightarrow0.
$$

The preceding cohomology vanishings imply (3). Because X is normal and Cohen–Macaulay, this is precisely the vanishing of regular reflexive top forms needed by the birational positive-geometry criterion.

## Nine-point source identification

The two representative core masks are 446591 and 522348, each with center weight two and arm weights $(1,2)\mid(1,3)$. Their supports in (1) are:

| Core mask | A | B | C |
| ---: | --- | --- | --- |
| 446591 | $L_{234}$ | $L_{1789}$ | $L_{1256}$ |
| 522348 | $L_{234}$ | $L_{6789}$ | $L_{1256}$ |

The two rank-two source flats give the supported lines in A and B. The original middle source gives incidence with C. Independence of every seven external rows proves (1) for these supports. The retained source maps have image dimension eight, so their image closures equal (2). Reflection covers the other two cells.

Thus all four center-two images are normal and have no regular top forms for **every positive** external matrix. Their actual interiors are controlled by [nine-middle-fiber-admissibility.md](nine-middle-fiber-admissibility.md). Full positive geometry follows when their noncollapsed lower image pairs are completed; no rational-singularity claim is needed for these four top images.
