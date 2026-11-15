# Boundary regularization and residual deletion

The noninterval example separates three objects that must not be identified: an ambient complex intersection, its whole intersection with the amplituhedron, and its recursively induced positive boundary region. This note combines [the noninterval calculation](noninterval-incidence.md) with [the separated-facet theorem](rank-two-form.md). The deductions are complete at the stated scope and await independent review.

## A genuine boundary pair

Take $(k,n)=(2,7)$ and the physical divisors $D_{1245}$ and $D_{1256}$. Put

\[
H=\operatorname{span}(Z_1,Z_2,Z_4,Z_5,Z_6),\qquad
B=\operatorname{Gr}(2,H).
\]

Let $P\subset B$ be the image of the nonnegative Grassmannian on the ordered labels $1,2,4,5,6$. The actual positive facet on $D_{1245}$ is the image of the source positroid region

\[
C_3=0,\qquad \operatorname{rank}(C_6,C_7)\leq1.
\tag{1}
\]

Deleting external row 3 gives an invertible square matrix. The amplituhedron map is therefore an algebraic isomorphism on the entire six-label Grassmannian containing (1), not only an interior bijection.

In these source coordinates, intersecting with $B$ forces $C_7=0$. Indeed, the six external rows other than row 3 form a basis, and $H$ is their five-dimensional subspace obtained by omitting row 7. The rank constraint in (1) becomes automatic. Thus the region on this intersection, with its actual parent facet, is exactly

\[
(B,P)\simeq
\bigl(\operatorname{Gr}(2,5),\operatorname{Gr}_{\geq0}(2,5)\bigr).
\tag{2}
\]

It is a codimension-one boundary pair of the parent. For example, append to a generic positive plane on $1,2,4,5,6$ a small positive multiple of column 6 at column 7. This stays in (1), has only the physical zero $1245$, and approaches the six-dimensional region (2). The source positive-geometry boundary theorem supplies its full recursive structure and induced orientation.

## Why the raw intersection is larger

The noninterval calculation proves, for every positive external matrix,

\[
B(\mathbb R)\cap\mathcal A=P\cup\mathcal E,
\qquad
\mathcal E\subset
\{Y\subset H:Y\cap\operatorname{span}(Z_1,Z_2)\ne0\},
\qquad \dim_{\mathbb R}\mathcal E=4.
\tag{3}
\]

The appendage $\mathcal E$ can contain points outside closed $P$. For the normalized external matrix

\[
Z=\begin{pmatrix}I_6\\-1&1&-1&1&-1&1\end{pmatrix},
\]

a concrete such target plane is represented in the ordered $H$-basis by

\[
\begin{pmatrix}
1&1&0&0&0\\
-1&2&2&-1/2&2
\end{pmatrix}.
\]

It is the image of the nonnegative source matrix with first row $(1,1,0,0,0,0,0)$ and second row $(0,1,1,1,1/2,1,1)$. Its minor on labels $1,5$ is negative while its minors on $1,4$ and $1,6$ are positive, so it cannot lie in $P$.

This point lies on the ambient hypersurface $D_{1245}$ and in the global amplituhedron, but not in the actual positive facet region on that hypersurface. Otherwise its unique lift with column 3 zero would be nonnegative by the facet isomorphism, contradicting the displayed mixed minor signs.

Consequently the boundary definition's regularization is substantive even at the first physical hypersurface:

\[
D_I(\mathbb R)\cap\mathcal A
\quad\hbox{need not equal the positive facet region on }D_I.
\]

For the component $B$, taking the closure of its relative interior removes the appendage and agrees with the actual parent-induced pair (2). This is not a pathology of positive geometry; it is precisely why the source definition uses the closure of the relative interior when defining a boundary region.

## A nonface complex component with positive points

The other irreducible component of $D_{1245}\cap D_{1256}$ is

\[
A=\{Y:Y\cap\operatorname{span}(Z_1,Z_2,Z_5)\ne0\},
\qquad \dim_{\mathbb C}A=6.
\]

Its positive reach has dimension five, not six. One way to certify this exactly is the existing rank-two catalog. The physical supported-vector identity implies that the inverse image of $A\cap\mathcal A$ consists of the positroid cells for which every nonzero basis meets $\{1,2,5\}$. There are 307 such cells in the retained catalog, and their maximum image dimension is five. The dimension bounds hold for every positive $Z$ by corank-one equivalence. The five-dimensional maximum is attained, for example, by cell 1550, whose parallel classes are $\{1\}$, $\{2\}$, and $\{3,4,5,6,7\}$.

There is also a direct reason for the dimension bound. Let $v=(u_1,u_2,0,0,u_5,0,0)$ be a supported source witness. If $u_5=0$, the image meets the fixed two-plane $\operatorname{span}(Z_1,Z_2)$, a five-dimensional Schubert locus. If $u_1=u_2=0$, it contains $Z_5$, a four-dimensional locus. In the remaining case, source rank-two positivity forces either columns 3,4 to vanish or columns 6,7 to vanish: the outside columns are parallel, and the sign of $u_5$ relative to the first nonzero coefficient among $u_1,u_2$ determines which of those two gaps must be zero. If all outside columns already vanish, both alternatives hold. In the first alternative the surviving five-label source has the nonnegative minor $\Delta_{67}=0$; in the second it has $\Delta_{34}=0$. Each is a five-dimensional positroid boundary. These finitely many loci give the upper bound, and the catalog supplies an explicit attained dimension.

Thus $A$ is a complex intersection component which is not a six-dimensional face closure, yet $A(\mathbb R)\cap\mathcal A$ is nonempty and substantial. The contact $A\cap B$ has complex dimension five but positive reach of dimension four; it is not a codimension-one boundary of $(B,P)$.

## Consequence for a Hodge route

The sufficient reduction in [the transfer note](m2-transfer.md) assumed that the union of all intersection strata which are not face closures could be deleted without touching the positive region. The component $A$ above shows that this particular assumption is false for $m=4$, already at $(2,7)$, if those strata are taken as their full closed varieties.

This does not refute the Hodge-theoretic positive-geometry criterion, nor does it obstruct the original conjecture. A revised application can retain nonface components whose geometry is harmless, or use a different ambient resolution and deletion set. Here $A$ is a rational Schubert variety. What fails is the blanket rule “delete every nonface complex component.”

Future boundary computations must retain the parent pair and its regularized real region. Complex incidence alone, or membership in the global amplituhedron alone, does not determine which boundary residue is prescribed on that component.
