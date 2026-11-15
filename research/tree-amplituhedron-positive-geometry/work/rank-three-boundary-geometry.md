# Rank three boundary geometry

For \((k,n)=(3,8)\), the balanced facet with support \(1256\) has a small dual-incidence resolution whose positive main region is a quadrilateral family of positive Grassmannians \(\operatorname{Gr}_{\geq0}(3,6)\). This gives four vertical and six horizontal first boundary regions. The unbalanced support \(1245\) has an explicit eight-component boundary dictionary in its seven-row positroid model.

The complex varieties of all these first boundaries are normal and have rational singularities. Their actual positive regions and their recursive forms are separate data: the vertical balanced faces and all unbalanced faces are established positroid images, while the six balanced horizontal regions are being treated through the consecutive-facet construction.

Status: constructive geometry and dense height-cone derivation, 2026-11-15; independent review pending. The full higher-rank proposition is not asserted here.

Subsequent update: [rank-three-balanced-theorem.md](rank-three-balanced-theorem.md) now completes the balanced facet and all its U boundary recursion; [fiber-one-gluing.md](fiber-one-gluing.md) proves the five-label H₁ family. The remaining endpoint-block height families are still open. This note retains the incidence construction used by those later proofs.

## Small incidence resolution

Let \(E=\mathbb C^7\), \(L\subset E\) have dimension four, and

\[
D_L=\{Y\in\operatorname{Gr}(3,E):Y\cap L\ne0\}.
\]

Besides the line-incidence resolution, there is a dual resolution

\[
\widetilde D_L^\vee=
\{(H,Y):L\subset H\subset E,\ \dim H=6,\ Y\subset H\}
\longrightarrow D_L.
\tag{1}
\]

Its base is \(\mathbb P((E/L)^*)\cong\mathbb P^2\), and its fiber is \(\operatorname{Gr}(3,6)\). It is smooth of dimension \(2+9=11\). When \(\dim(Y\cap L)=1\), the unique hyperplane is \(H=Y+L\).

At incidence rank two, \(Y+L\) has dimension five, so the fiber is \(\mathbb P^1\). That target locus has dimension eight, giving an exceptional inverse image of dimension nine. At rank three, \(Y\subset L\); the target is \(\operatorname{Gr}(3,4)\) of dimension three and the fiber is \(\mathbb P^2\). Thus (1) has no exceptional divisors. All first boundary divisors and all divisorial poles on \(D_L\) are visible on this smooth model.

For another physical four-plane \(M\), the first-boundary complex candidates are the components of \(D_L\cap D_M\). When \(s=\dim(L\cap M)\leq2\), this intersection is irreducible of dimension ten. When \(s=3\), it has the two Schubert components

\[
A_{L\cap M}=\{Y:\dim(Y\cap(L\cap M))\geq1\},
\qquad
B_{L+M}=\{Y:\dim(Y\cap(L+M))\geq2\}.
\tag{2}
\]

Normality and rational singularities follow from [two-divisor geometry](two-divisor-geometry.md). Positivity still determines which component is an actual boundary and what its regularized region is.

## Balanced facet and quadrilateral base

Set \(L=\operatorname{span}(Z_1,Z_2,Z_5,Z_6)\), with all ordered seven-minors of \(Z\in\mathbb R^{8\times7}\) positive. The full-dimensional separated source region has

\[
\operatorname{rank}(c_3,c_4)\leq1,\qquad
\operatorname{rank}(c_7,c_8)\leq1.
\tag{3}
\]

Its dense positroid cell is obtained by splitting two columns of a positive core matrix on the six ordered labels

\[
(1,2,g,5,6,h).
\]

The two positive splitting ratios select \(g\in\Delta(Z_3,Z_4)\) and \(h\in\Delta(Z_7,Z_8)\). The source allocation argument identifying this region with the actual regularized facet is recorded in the separated-facet route.

Project external rows to \(Q=E/L\), a three-dimensional space. The four rows \(q_3,q_4,q_7,q_8\) have positive ordered three-minors. Their unique circuit can be normalized as

\[
\gamma_3q_3-\gamma_4q_4+\gamma_7q_7-\gamma_8q_8=0,
\qquad \gamma_i>0.
\tag{4}
\]

A hyperplane \(H\supset L\) corresponds to a covector \(\eta\in Q^*\), up to scale. The relevant closed base consists of the sign region

\[
\eta(q_3)\geq0,\quad
\eta(q_4)\leq0,\quad
\eta(q_7)\leq0,\quad
\eta(q_8)\geq0.
\]

Put

\[
a=\gamma_3\eta(q_3),\quad
b=-\gamma_4\eta(q_4),\quad
c=-\gamma_7\eta(q_7),\quad
d=\gamma_8\eta(q_8).
\]

Equation (4) gives \(a+b=c+d\). On this nonzero sign cone the common sum is positive; normalizing it to one identifies the base with the square

\[
a,b,c,d\geq0,\qquad a+b=c+d=1.
\tag{5}
\]

Thus it is a projective quadrilateral, not an additional conjectural geometry. Effective external rows can be chosen as

\[
g=\gamma_3b Z_3+\gamma_4a Z_4,\qquad
h=\gamma_7d Z_7+\gamma_8c Z_8,
\]

\[
W_H=(Z_1,Z_2,g,Z_5,Z_6,h).
\tag{6}
\]

They are independent throughout the entire closed square. Indeed, modulo \(L\), the positive projective edges \([q_3,q_4]\) and \([q_7,q_8]\) are disjoint edges of a convex quadrilateral; hence \(g,h\) project to distinct lines and span \(H/L\).

Over (5), the positive lift in (1) is exactly the image of

\[
\Delta^1\times\Delta^1\times\operatorname{Gr}_{\geq0}(3,6)
\]

under \(Y=\operatorname{rowspan}(C_{\mathrm{core}}W_H)\). In the incidence space the base hyperplane is retained, so this is an everywhere regular trivialization of the closed positive family. Its pushdown may identify points only at higher incidence.

## Actual interior of the balanced lift

The positive interior maps isomorphically to the locus where the base lies in the quadrilateral interior and the core plane is strictly positive. In particular the two core columns \(g,h\) are independent, so \(\dim(Y\cap L)=1\) and \(H=Y+L\) is recovered uniquely.

A higher-incidence point is not interior after pushdown. If \(\dim(Y\cap L)=2\), the hyperplanes containing \(Y+L\) form a projective line in the base \(\mathbb P^2\); if the rank is three, they form the whole \(\mathbb P^2\). Neither can be contained in the bounded quadrilateral (5). Choose one such hyperplane outside the quadrilateral and perturb \(Y\) within it to planes with incidence rank one. Their recovered hyperplane stays outside the positive base, so they lie outside the main region and approach \(Y\).

At rank-one incidence, a base-edge point or a core boundary point likewise has nearby points outside the region by the product description. Hence the main region is compact, semialgebraic, regular closed, and has precisely the smooth oriented product interior. There is one full-dimensional phase in this balanced rank-three model; no two-phase orientation matching is needed inside it.

## Ten balanced first boundary regions

The four quadrilateral edges give loop images:

| Source loop | Complex boundary variety |
| --- | --- |
| 3 | \(B_{\operatorname{span}Z_{12456}}\) |
| 4 | \(B_{\operatorname{span}Z_{12356}}\) |
| 7 | \(B_{\operatorname{span}Z_{12568}}\) |
| 8 | \(B_{\operatorname{span}Z_{12567}}\) |

Here \(B_H=\{Y:\dim(Y\cap H)\geq2\}\) for a five-plane \(H\). After deleting the indicated loop there are seven external rows, so the map is an ambient isomorphism. The remaining adjacent parallel pair defines a positroid variety. These closed positive boundary pairs are therefore established positive geometries, including their recursion.

The six cyclic-minor facets of the core \(\operatorname{Gr}_{\geq0}(3,6)\) give:

| Vanishing core minor | Complex boundary variety |
| --- | --- |
| \(\Delta_{12g}\) | \(D_{1256}\cap D_{5678}\) |
| \(\Delta_{2g5}\) | \(D_{1256}\cap D_{1678}\) |
| \(\Delta_{g56}\) | \(D_{1256}\cap D_{1278}\) |
| \(\Delta_{56h}\) | \(D_{1256}\cap D_{1234}\) |
| \(\Delta_{6h1}\) | \(D_{1256}\cap D_{2345}\) |
| \(\Delta_{h12}\) | \(D_{1256}\cap D_{3456}\) |

For example, the first core equation means that \(Y\) meets \(\operatorname{span}(Z_5,Z_6,h)\), which is the generic intersection of \(\operatorname{span}(Z_5,Z_6,Z_7,Z_8)\) with \(H\). The remaining rows follow by the same complementary-minor calculation.

Each horizontal positive region is the compact image of the quadrilateral family of the corresponding core positroid facet. Its interior maps birationally to the listed ten-dimensional variety. All six four-planes overlap \(L\) in dimension two, so these intersections are irreducible.

These ten complex boundaries are distinct. The four vertical ones lie over four different lines in the dual base. A horizontal one dominates the base; its fiber is the Schubert divisor associated to \(M\cap H\), where \(M\) is its displayed four-plane. If two horizontal families were equal, \(M\cap H=N\cap H\) for generic \(H\supset L\). Varying \(H\) recovers \(M=N\), contradicted by independence of any five external rows.

There are no additional first boundaries: the product lift has precisely these four plus six divisorial boundaries, simultaneous degenerations have smaller dimension, and the image of its higher-incidence part has dimension at most eight. The latter cannot create a ten-dimensional boundary.

The six horizontal varieties are also first-boundary varieties of the consecutive-four facets with supports \(1234,2345,3456,5678,1678,1278\). Their positive-region matching is the bridge to the consecutive-facet closure calculation; their recursive positivity is not inferred solely from this complex identification.

## Unbalanced facet boundary dictionary

The regularized \(1245\) facet has the seven-row positroid model on

\[
(1,2,4,5,6,7,8),\qquad \Delta_{678}=0.
\]

The separated-facet source argument establishes this model; the following dictionary identifies its first boundary varieties. The six other cyclic three-minors of this seven-row source give four irreducible intersections and two intersections that split:

| Source complementary support | Boundary component in the original target |
| --- | --- |
| 5678 | \(D_{1245}\cap D_{5678}\) |
| 1678 | \(D_{1245}\cap D_{1678}\) |
| 1278 | \(D_{1245}\cap D_{1278}\) |
| 4567 | \(D_{1245}\cap D_{4567}\) |
| 1248 | \(A_{\operatorname{span}Z_{124}}\) and \(B_{\operatorname{span}Z_{12458}}\) |
| 2456 | \(A_{\operatorname{span}Z_{245}}\) and \(B_{\operatorname{span}Z_{12456}}\) |

All eight closed positive boundary pairs are images of source positroid boundary pairs under an invertible seven-row map. The supports 1248 and 2456 need not themselves be physical supports in the original eight-label ordering. Their split components nevertheless lie on original physical divisors:

\[
A_{124}\subset D_{1234},\quad
B_{12458}\subset D_{1458},\quad
A_{245}\subset D_{2345},\quad
B_{12456}\subset D_{1256}.
\]

These containments are immediate from the three-plane or five-plane incidence definitions. In particular \(B_{12456}\) has exactly the same loop-3 positive source description as the corresponding vertical boundary of the balanced facet. Likewise the \(A\)-components match the appropriate loop-3 interval boundary regions of the consecutive facets.

## A height-cone model for the cyclic five-plane branch

One new boundary of a consecutive facet is

\[
B_{12345}=\{Y:\dim(Y\cap\operatorname{span}Z_{12345})\geq2\}.
\]

The interval formula gives the exact source condition
\(\dim(V\cap E_{12345})\geq2\), equivalently \(\operatorname{rank}C_{678}\leq1\). On its dense positive locus choose the two supported rows

\[
U_i=u_i(1,t_i),\qquad u_i>0,\quad t_1<\cdots<t_5,
\]

and write the third supported-row entries as \(b_i=u_if_i\). Fix the common exterior column direction as the third coordinate. The ordered three-minors involving an exterior column give positivity of \(U\); those entirely in the five-label block give nonnegative second divided differences of \(f\).

Modulo adding an affine function of \(t\), the cone of such discrete convex functions is generated by the three hinges

\[
f_i^{(a)}=\max(t_i-t_a,0),\qquad a=2,3,4.
\]

Thus the dense region is a family over \(\operatorname{Gr}_{>0}(2,5)\), with fiber coefficients on these three weighted hinge rows and the three exterior rows \(Z_6,Z_7,Z_8\). The quotient by \(UZ\) has dimension five. Establishing its closed boundary behavior is more than the dense cone calculation; it is not claimed here.

The cone description extends to the endpoint-parallel base types appearing in the consecutive-facet analysis. Let \(M=a+4\), with \(a\) equal left endpoint slopes, \(a\) equal right endpoint slopes, and \(4-a\) distinct middle slopes. Three-minor nonnegativity is equivalent to:

* nonincreasing heights along the left endpoint block;
* nondecreasing heights along the right endpoint block;
* discrete convexity on the core sequence formed by the last left height, the middle heights, and the first right height.

For two equal left slopes, the determinant inequality is \(f_i\geq f_j\); for two equal right slopes, it is \(f_j\leq f_k\). In a triple of distinct slopes, raising a left or right endpoint height can only increase its determinant, so the extreme core heights give the strongest conditions. This proves the equivalence.

Modulo affine functions, the resulting simplicial cone has \(a-1\) prefix-indicator generators, \(4-a\) ordinary hinge generators, and \(a-1\) suffix-indicator generators: \(a+2=M-2\) in total. Adding the \(4-a\) exterior coefficients again gives six rays.

After the cyclic rotation putting the supported interval first, order these rays as

\[
L_1,\ldots,L_{a-1},\
H_{a+1},\ldots,H_4,\
R_5,\ldots,R_{M-1},\
Z_{M+1},\ldots,Z_8,
\]

where \(L_j\) is the weighted prefix indicator on labels at most \(j\), \(H_j\) is the weighted hinge at \(t_j\), and \(R_j\) is the weighted suffix indicator on labels greater than \(j\).

All ordered five-minors of the six quotient rays are positive. A finite exact symbolic certificate, retained in [rank-three-height-ray.py](rank-three-height-ray.py), proves this uniformly in the continuous base parameters. Stack the two supported coefficient rows with any five ray coefficient rows to obtain a \(7\times8\) matrix. Positive column weights \(u_i\) factor out of its minors. Translate the left endpoint slope to zero and express the distinct slopes as cumulative sums of positive gaps. For every \(a=1,2,3,4\), every five-ray selection, and every seven-column selection, the script expands the determinant and verifies that every nonzero coefficient is positive. There is at least one nonzero maximal minor for each ray selection.

The nonzero-minor counts, indexed by the omitted ray in the displayed order, are:

| \(a\) | Nonzero counts |
| --- | --- |
| 1 | \(3,3,3,1,1,1\) |
| 2 | \(2,3,3,2,1,1\) |
| 3 | \(2,2,3,2,2,1\) |
| 4 | \(2,2,2,2,2,2\) |

Cauchy–Binet against the positive ordered seven-minors of \(Z\) now makes every resulting seven-vector determinant strictly positive. Prepending the two supported rows identifies it with the corresponding quotient five-minor, up to one common positive orientation choice. Thus every dense fiber is the cyclic four-polytope \(C_{6,4}\). This certificate covers symbolic positive slope gaps, not just one numerical configuration. The full compactification over base positroid boundaries remains a separate obligation.

## Remaining geometric obligation

The small resolutions identify all first boundaries without introducing exceptional divisors, and the explicit closed product lift resolves the balanced facet's interior and regularization. The remaining task is full recursive positivity of its six horizontal pairs, together with the corresponding consecutive-facet boundary families. The eight unbalanced pairs and four balanced vertical pairs already have complete positroid models.
