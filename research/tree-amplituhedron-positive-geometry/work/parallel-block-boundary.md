# A nonlinear fiber on the three-pair boundary

Date: 2026-11-15. Status: exact construction for every positive \(9\times7\) external matrix; independent review pending. This gives an obstruction to extending the open three-pair linear-fiber argument to every positive boundary point. It does not obstruct positive geometry of the image.

## Statement

Let

\[
\Pi=\{C\in\operatorname{Gr}(3,9):
r(C_{12}),r(C_{34}),r(C_{56})\leq1\}.
\]

For every positive external matrix Z, there is a positive point in the generic facet

\[
\Pi' =\Pi\cap\{r(C_{123456})\leq2\}
\]

whose entire ordinary complex fiber in \(\Pi\) is a parabola in the fixed-target affine coordinates. An open real arc of that parabola belongs to the same positive cell of \(\Pi'\). Thus neither complex-fiber linearity nor convexity of the positive fiber holds on this generic boundary stratum. The additional interval-rank constraint defining \(\Pi'\) is preserved along the whole parabola.

## Positive source construction

Write a basis of \(\ker Z^{\mathsf T}\) as a \(9\times2\) matrix A with rows

\[
a_i=(-1)^i\alpha_i(1,s_i),
\qquad \alpha_i>0,\quad s_1<\cdots<s_9.
\tag{1}
\]

Such a frame exists by twisted positive Grassmannian duality. For \(r=1,2,3\), put

\[
d_r=s_{2r}-s_{2r-1}>0,
\qquad
\sigma_r=(s_{2r-1}+s_{2r})/2,
\]

and define the first six source columns by

\[
C_i=\alpha_i\frac{d_r}{2}(1,\sigma_r,0)^{\mathsf T},
\qquad i=2r-1,2r.
\tag{2}
\]

Choose any \(\sigma_3<t_7<t_8<t_9\) and set

\[
C_j=(1,t_j,(t_j-\sigma_3)^2)^{\mathsf T},
\qquad j=7,8,9.
\tag{3}
\]

This is a nonnegative rank-three matrix. Its only zero ordered three-minors are those forced by a repeated pair direction or by taking all three columns from the first six labels. Indeed two distinct early directions and a late column give a positive minor, while one early direction and two late columns give a positive minor by strict convexity of the height function on the late interval. Explicitly, for an early slope \(\sigma\leq\sigma_3\), the function

\[
\frac{(t-\sigma_3)^2}{t-\sigma}
\]

is strictly increasing for \(t>\sigma_3\), proving the latter assertion. Three late columns give a positive Vandermonde determinant. Thus (2)–(3) lies in the indicated generic facet cell and does not impose any further positroid boundary condition.

## Exact fiber calculation

Fix the target basis \(CZ\). Every ordinary source lift has the unique form

\[
C+UA^{\mathsf T},\qquad U\in\operatorname{Mat}_{3\times2}.
\tag{4}
\]

For the r-th pair let \(u_r=(1,\sigma_r,0)^{\mathsf T}\) and \(b_r=(-\sigma_r,1)\). Equation (2) is exactly

\[
C_{\{2r-1,2r\}}=u_rb_r A_{\{2r-1,2r\}}^{\mathsf T}.
\]

The two-row kernel block is invertible. Hence the three pair conditions in (4) are

\[
\operatorname{rank}(U+u_rb_r)\leq1,
\qquad r=1,2,3.
\tag{5}
\]

The difference of the first two matrices in (5) is \(u_1b_1-u_2b_2\). It has rank two and column span

\[
H=\operatorname{span}(e_1,e_2).
\]

Indeed its upper \(2\times2\) determinant is \(- (\sigma_1-\sigma_2)^2\). Since both matrices in (5) have rank at most one, their two column lines span exactly H. It follows that \(\operatorname{im}U\subset H\).

Write the upper block of U as

\[
X=\begin{pmatrix}x&y\\z&w\end{pmatrix},
\qquad h=\det X.
\]

The remaining three determinant equations are the evaluations, at the distinct values \(\sigma_1,\sigma_2,\sigma_3\), of

\[
y\sigma^2+(x-w)\sigma+h-z=0.
\tag{6}
\]

The quadratic polynomial is identically zero. Therefore \(y=0\), \(w=x\), and \(z=h=x^2\). The entire ordinary complex fiber is consequently

\[
U_\lambda=
\begin{pmatrix}
\lambda&0\\
\lambda^2&\lambda\\
0&0
\end{pmatrix},
\qquad \lambda\in\mathbb C.
\tag{7}
\]

There are no additional rank-drop restrictions: \((C+U_\lambda A^{\mathsf T})Z=CZ\) has rank three for every \(\lambda\).

For the first six columns, (7) gives the explicit factorization

\[
(C+U_\lambda A^{\mathsf T})_i
=\alpha_i\left(\frac{d_r}{2}+(-1)^i\lambda\right)
(1,\sigma_r+\lambda,0)^{\mathsf T}.
\tag{8}
\]

For sufficiently small real \(|\lambda|\), all pair weights are positive, their direction order is unchanged, and every previously positive ordered minor remains positive by continuity. All previously vanishing minors remain zero. Hence an open arc of (7) lies in the same positive facet cell.

In particular the positive fiber is not convex in the fixed-target affine coordinates: the midpoint of \(U_\varepsilon\) and \(U_{-\varepsilon}\) has upper block \(\left(\begin{smallmatrix}0&0\\\varepsilon^2&0\end{smallmatrix}\right)\), which does not satisfy (6).

## Geometric meaning

On the independent-direction open cell, two recovered pair spans can intersect in a distinguished source line and force the update to vanish. On the present facet, all three pair directions lie in H, so these recovered spans coincide. The remaining pair equations retain their common determinant term and leave the curve (7). There is no additional generic interval-rank condition available to remove it: the construction lies in the open cell of \(\Pi'\), and (8) preserves its rank-six-interval constraint identically.

The image of this facet lies in the codimension-two Schubert locus

\[
\{Y\in\operatorname{Gr}(3,7):
Y\cap\operatorname{span}(Z_7,Z_8,Z_9)\ne0\}.
\]

The source row annihilating H gives the required nonzero supported line. The eleven-dimensional source facet has a one-dimensional fiber at the constructed point, consistent with a ten-dimensional contracted image. This identifies a concrete boundary obstruction to an all-stratum linear-fiber proof; it does not settle the closed geometry of that contracted image.
