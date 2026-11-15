# A positive fiber jump in corank two

Research date: 2026-11-15. Status: exact construction and proof, with a reproducible rational certificate; independent review pending.

**Result.** For every positive external matrix with \(n=k+6,\ k\geq2\), one fixed eight-dimensional positroid cell contains points where the projection differential has rank seven and points where it has rank eight. Their positive fibers have dimension one and zero. The exceptional positive fiber is a parabola in fixed-target affine lift coordinates and is not convex. Moreover, an open source-cell point maps to the Euclidean boundary of its closed image.

Thus the cellwise fiber-rigidity and exact-interior mechanisms proved for corank one do **not** extend unchanged to corank two. This obstructs that proof route, not positive geometry of the amplituhedron. It already occurs for \(k=2,n=8\), whose full amplituhedron positive geometry is established in the existing work.

## Kernel and source cell

First take \(k=2,n=8\), with a positive \(8\times6\) external matrix Q. Let A span its two-dimensional kernel, so \(AQ=0\). Plücker duality says that changing alternate column signs gives a positive rank-two plane. After a row-basis change, write

\[
a_i=(-1)^i\alpha_i
\begin{pmatrix}1\\s_i\end{pmatrix},
\qquad \alpha_i>0,\qquad s_1<\cdots<s_8.
\tag{1}
\]

Such an affine chart exists because the positive rank-two column configuration lies in an open half-plane. A functional positive on every column supplies its first coordinate; the ordered two-minors give the strict ordering of its second coordinates.

Let S be the positroid cell with four parallel classes

\[
12\mid34\mid56\mid78.
\tag{2}
\]

Its bases are precisely the pairs from different classes. Its dimension is eight: eight positive column weights and four ordered projective directions, modulo the four-dimensional row-basis action.

Put

\[
d_j=s_{2j}-s_{2j-1}>0,\qquad
\sigma_j=\frac{s_{2j-1}+s_{2j}}2,
\qquad j=1,\ldots,4.
\]

The four midpoints are strictly ordered. Define a positive source point by

\[
c_i=\frac{\alpha_i d_j}{2}
\begin{pmatrix}1\\\sigma_j\end{pmatrix},
\qquad i=2j-1,2j.
\tag{3}
\]

All within-pair minors vanish and all cross-pair minors are positive. This construction works for **every** positive Q, not merely specially chosen external data.

## Exact exceptional fiber

Fix the target representative \(Y=CQ\). Every nonnegative source plane mapped to its row space has a unique representative whose product with Q is exactly Y, because the external map is injective on that source plane. Every such representative therefore has the form

\[
C+XA,\qquad X=\begin{pmatrix}x&y\\z&w\end{pmatrix}.
\tag{4}
\]

There is no remaining row-basis quotient in X. The jth parallel-pair equation, after division by the nonzero scalar \(\alpha_{2j-1}\alpha_{2j}d_j\), is

\[
z+(w-x)\sigma_j-y\sigma_j^2-\det X=0.
\tag{5}
\]

This identity follows by expanding
\(\det(c_{2j-1}+Xa_{2j-1},c_{2j}+Xa_{2j})\). Its left side is a polynomial of degree at most two in \(\sigma_j\). Four distinct roots force all three coefficients to vanish. Consequently the entire normalized complex fiber is the parabola

\[
y=0,\qquad w=x,\qquad z=x^2,
\qquad
\boxed{X(\lambda)=
\begin{pmatrix}\lambda&0\\\lambda^2&\lambda\end{pmatrix}.}
\tag{6}
\]

This computes an actual fiber, not only a tangent space. Its columns are

\[
c_i+X(\lambda)a_i
=\alpha_i\left(\frac{d_j}{2}+(-1)^i\lambda\right)
\begin{pmatrix}1\\\sigma_j+\lambda\end{pmatrix}.
\tag{7}
\]

Every pair direction shifts by the same amount. All cross-pair directions remain strictly ordered. The representative lies in the positive open cell precisely when

\[
|\lambda|<\frac12\min_jd_j.
\tag{8}
\]

Outside this interval, weights of odd and even columns acquire opposite signs and some cross-pair minor is negative. Thus the open-cell fiber is exactly an open interval; the closed positive fiber is the corresponding closed interval. In the affine coordinates (4), this follows a parabola and is not convex.

Linearizing (5) at zero gives four quadratic-evaluation equations of rank three. Their kernel consists of scalar matrices. Since S has dimension eight, its projection differential has rank seven, agreeing with the actual one-dimensional fiber.

## A singleton fiber in the same cell

Keep every weight in (3), but change only the direction of pair 2 from \(\sigma_2\) to \(\sigma_2+\varepsilon\), with \(\varepsilon\neq0\) small enough to preserve the ordering. The resulting \(C^\varepsilon\) remains in S.

For a target lift \(C^\varepsilon+XA\), the three unchanged pairs imply

\[
y=0,\qquad w=x,\qquad z=\det X.
\tag{9}
\]

The changed pair equation is

\[
z+w\sigma_2-x(\sigma_2+\varepsilon)
-y\sigma_2(\sigma_2+\varepsilon)-\det X=0.
\]

After (9), this is \(-\varepsilon x=0\). Hence \(X=0\). The normalized fiber is globally a single point, so the positive fiber has dimension zero.

The same calculation after linearization makes the four tangent constraints independent. The source differential has rank eight and the map is a local diffeomorphism to \(\operatorname{Gr}(2,6)\). Therefore the complex image closure of S is the full eight-dimensional Grassmannian. Both the actual fiber dimension and the differential rank vary inside S for each fixed positive Q.

## Failure of the exact-interior assertion

The exceptional value Y is also a boundary point of the closed positive source image. This further argument was developed in parallel in [higher-corank-fiber-model.md](higher-corank-fiber-model.md).

Define D to vanish outside the last pair, and set

\[
D_7=\alpha_7\begin{pmatrix}0\\1\end{pmatrix},
\qquad
D_8=-\alpha_8\begin{pmatrix}0\\1\end{pmatrix}.
\]

For small \(\varepsilon\), let \(Y_\varepsilon=(C+\varepsilon D)Q\). These are full-rank target representatives and tend to Y. If an ordinary complex source point in the four-pair positroid variety mapped to \(Y_\varepsilon\), its normalized representative would be \(C+\varepsilon D+XA\).

The first three pair equations again force exactly the parabola (6). On it, the fourth determinant is the constant

\[
\det(c_7+\varepsilon D_7+X(\lambda)a_7,\
c_8+\varepsilon D_8+X(\lambda)a_8)
=-\varepsilon\alpha_7\alpha_8d_4.
\tag{10}
\]

For \(\varepsilon\neq0\), there is no ordinary complex preimage in this source at all, and therefore no positive closed preimage. Thus \(Y_\varepsilon\) is outside the compact positive image and converges to Y. We have proved that Y lies on its Euclidean boundary even though C belongs to the open source cell.

The ambient here is the actual complex image closure \(\operatorname{Gr}(2,6)\). For small negative \(\varepsilon\), \(C+\varepsilon D\) is itself nonnegative: its fourth pair separates into two increasing directions, while the other three pairs stay fixed. Hence the omitted targets can be chosen within the full amplituhedron.

This disproves the unrestricted corank-two extension

\[
\operatorname{int}_{W(\mathbb R)}\Phi_Q(\Pi_{\geq0})
=\Phi_Q(\Pi_{>0}).
\tag{11}
\]

It does not assert failure for every image, or for a narrower injective source family. The nonexistence statement concerns ordinary points where the rational complex projection is defined; a completed graph may have points over the complex source base locus. Such graph points cannot supply positive preimages, since the positive source has no external-map base point.

## The requested \((3,9)\) case

For any positive \(9\times7\) matrix Z, quotient its target by \(\mathbb R Z_9\). The images of the first eight rows give a positive \(8\times6\) matrix Q: its ordered six-minors are the ordered seven-minors with label 9 appended, up to one fixed positive normalization.

Embed S by adding a coloop:

\[
U\longmapsto U\oplus\mathbb R e_9.
\tag{12}
\]

This is an eight-dimensional positroid cell of \(\operatorname{Gr}_{\geq0}(3,9)\). Its 24 bases are \(ij9\), with i and j from distinct classes in (2). Its image ambient is

\[
W=\{Y:Z_9\in Y\}\simeq\operatorname{Gr}(2,6).
\]

Under this identification the map is exactly the preceding rank-two map. All fiber, differential, convexity, and interior conclusions carry over.

Here is explicit integer data:

\[
Z_i=(1,i,i^2,i^3,i^4,i^5,i^6)\quad(1\leq i\leq8),
\qquad
Z_9=(0,0,0,0,0,0,1).
\tag{13}
\]

Every seven-minor is a positive Vandermonde determinant, with six columns when label 9 is present. A kernel matrix is

\[
A=\begin{pmatrix}
-1&7&-21&35&-35&21&-7&1&0\\
-1&14&-63&140&-175&126&-49&8&-5040
\end{pmatrix}.
\tag{14}
\]

Take

\[
C=\begin{pmatrix}
1&7&21&35&35&21&7&1&0\\
3&21&147&245&385&231&105&15&0\\
0&0&0&0&0&0&0&0&1
\end{pmatrix}.
\tag{15}
\]

In this rescaled version of (3), the entire normalized positive fiber is

\[
C+
\begin{pmatrix}
\lambda&0\\
\lambda^2&2\lambda\\
0&0
\end{pmatrix}A,\qquad -1<\lambda<1.
\tag{16}
\]

Its four pair equations generate the ideal

\[
(y,\ w-2x,\ z-x^2).
\tag{17}
\]

For the ordinary point, replace the second-row entries in columns 3 and 4 by 168 and 280, changing their direction from 7 to 8. Its fiber ideal is \((x,y,z,w)\). The tangent-constraint determinant is \(-1536\), so the projection differential has rank eight rather than seven.

The midpoint of (16) at \(\lambda=\pm1/2\) has \(\Delta_{129}=7/2\), a minor required to vanish on this source. This explicitly certifies nonconvexity of its fixed-target fiber. For the missing-target construction, perturb the second-row entries of columns 7 and 8 by \(+7\varepsilon\) and \(-\varepsilon\). The first three pair equations still give (16), but the fourth minor is \(-14\varepsilon\).

## Exact certificate

The script [higher-corank-fiber.py](higher-corank-fiber.py) runs with

    uv run --with sympy==1.14.0 work/higher-corank-fiber.py

from the research unit. It proves the uniform pair identity, checks all 36 positive external seven-minors and all 84 source minors, verifies \(AZ=0\), compares the exact fiber ideals, and computes both differential ranks. It checks two distinct positive points on the exceptional fiber, their midpoint obstruction, and the missing-target residual. No numerical rank threshold or approximate solution is used.

The initial exploratory calculation used equal source weights and directions \(15,29,43,57\) with the moment-curve kernel. It produced a less transparent exceptional conic. Formula (3) replaces that special calculation with a uniform construction. The retained certificate uses only the simpler final data.

## General consequence and limitation

For every \(k\geq2\), put \(n=k+6\) and add \(k-2\) final coloops to (2). Quotienting by their external span leaves a positive \(8\times6\) configuration, because ordered maximal minors are obtained by appending those final labels. The source cell and image ambient are again S and \(\operatorname{Gr}(2,6)\). The counterexample therefore applies to **every** positive external matrix throughout \(n=k+6,\ k\geq2\).

The twist interval-annihilator identity in [twist-fiber-rigidity.md](twist-fiber-rigidity.md) remains valid. The higher-corank fiber constraints are different. Their linearization on a deficient interval J is

\[
\ell^{\mathsf T}XA_Jv=0,\qquad
\ell\in\operatorname{span}(C_J)^\perp,\quad v\in\ker C_J.
\tag{18}
\]

These involve both a source annihilator and a direction in the external kernel. In (2), each adjacent pair supplies one tensor constraint. At (3), the four tensors lie in a three-dimensional quadratic-evaluation space; a positive perturbation raises their rank to four. A formula using only the dimensions of cyclic-interval span intersections cannot detect this change.

A universal proof must accommodate varying source-cell fiber dimensions, nonconvex positroid-restricted fibers, and open-cell points mapping to the boundary, or select source families for which these phenomena are independently excluded. The example does not disprove the amplituhedron positive-geometry conjecture and does not contradict the proved rank-two or \((3,8)\) cases.

The [companion structural note](higher-corank-fiber-model.md) additionally proves that this four-pair map has generic degree two, with two positive preimages on an open set. Thus this is not a generically birational source example. A repair restricted to suitable birational source cells remains open; the present construction does not refute such a repair.
