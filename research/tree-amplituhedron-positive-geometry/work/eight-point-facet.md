# Eight-point separated facet

Status: complete derivation for the symmetric facet $D_{1256}$ of $\mathcal A_{8,2,4}(Z)$, for every positive $8\times6$ external matrix; independent review pending. This proves strict positive geometry for this entire regularized facet pair. It does not by itself prove the eight-point amplituhedron or the corresponding gluing statement for arbitrary $n$.

## Facet and phase

Put $I=\{1,2,5,6\}$, $L=\operatorname{span}(Z_1,Z_2,Z_5,Z_6)$, and

$$
D=\{Y\in\operatorname{Gr}(2,6):Y\cap L\ne0\}.
$$

The [rank-two phase decomposition](rank-two-facet-decomposition.md) identifies the actual facet region as the union $P=P_H\cup P_G$ of the following closed regions:

* $P_H$ is the image of the positroid facet $\Delta_{78}=0$ in the positive Grassmannian on the ordered six labels $125678$.
* $P_G$ is the image of the positroid facet $\Delta_{34}=0$ on the ordered six labels $123456$.

Both six-row external matrices are invertible, so these maps extend to algebraic isomorphisms of the ambient Grassmannians. Each phase is consequently a known strict positive geometry on the same complex variety $D$.

Let $\Psi_H,\Psi_G$ denote the pullbacks to the target of the canonical eight-forms of these two positive Grassmannians. The proposed facet form is the concrete rational seven-form

$$
\boxed{\quad\Omega_P=\operatorname{Res}_D\Psi_H+\operatorname{Res}_D\Psi_G.\quad}
\tag{1}
$$

The plus sign is with respect to one common ambient orientation and the physical normal $F=\langle Y1256\rangle$. Its pullback is a positive constant times $\Delta_{78}$ in the $H$ basis, and a positive constant times $\Delta_{34}$ in the $G$ basis. Both changes of external basis preserve the ambient real orientation. Thus the two residues in (1) have the same physical boundary-orientation convention; the different supported-line sign pattern does not introduce a relative minus sign.

## Exact contact

The phase contact is exactly

$$
P_H\cap P_G=P_I\simeq\operatorname{Gr}_{\geq0}(2,4)
\quad\text{inside}\quad \operatorname{Gr}(2,L),
\tag{2}
$$

and has dimension four. Here is the short argument, also recorded with the contact geometry in [eight-point-contact.md](eight-point-contact.md).

In the two-dimensional quotient $V/L$, the four projected rays $q_3,q_4,q_7,q_8$ have every ordered $2$-minor positive. Indeed, their determinants are the positive ordered $6$-minors obtained by adjoining the four rows in $I$; the reordering signs are even. Hence any nonzero nonnegative combinations $u=\alpha_3q_3+\alpha_4q_4$ and $v=\beta_7q_7+\beta_8q_8$ satisfy $\det(u,v)>0$. In particular their projective lines cannot coincide.

In the $H$ source facet, adjacent columns $7,8$ of a rank-two nonnegative matrix are nonnegative multiples of one vector. They cannot be opposite nonzero multiples: positivity would then force every other column onto the same line, contradicting rank two. The analogous statement holds for columns $3,4$ in the $G$ phase. Thus, if the projection of $Y$ to $V/L$ has rank one, its projective image is in the positive cone on $q_7,q_8$ for $P_H$, and in the disjoint cone on $q_3,q_4$ for $P_G$. A common point must have zero projection, hence $Y\subset L$.

The two projected rays in either phase are linearly independent, so a source lift of $Y\subset L$ has both exterior columns zero. What remains is precisely the nonnegative Grassmannian on the common ordered labels $I$. Conversely all such points belong to both closures, proving (2).

The union does not gain interior points at this contact. Directions in $\mathbb P(V/L)$ between the two disjoint positive cones give arbitrarily nearby points of $D(\mathbb R)$ outside the union. Its interior is exactly the disjoint union of the two smooth phase interiors.

## Distinct first boundary

The two phases each have seven irreducible complex boundary divisors in $D$. All fourteen are different. Use $L_J=\operatorname{span}(Z_j:j\in J)$ and $E_J=L_J$ when $|J|=5$.

| Phase | Complex boundary variety |
| --- | --- |
| $H$ | $D\cap D_{5678}$ |
| $H$ | $D\cap D_{1678}$ |
| $H$ | $D\cap D_{1278}$ |
| $H$ | $\operatorname{Gr}(2,E_{12568})$ |
| $H$ | $\operatorname{Gr}(2,E_{12567})$ |
| $H$ | $\{Y:Y\cap L_{125}\ne0\}$ |
| $H$ | $\{Y:Y\cap L_{256}\ne0\}$ |
| $G$ | $D\cap D_{3456}$ |
| $G$ | $D\cap D_{1234}$ |
| $G$ | $D\cap D_{2345}$ |
| $G$ | $\operatorname{Gr}(2,E_{12456})$ |
| $G$ | $\operatorname{Gr}(2,E_{12356})$ |
| $G$ | $\{Y:Y\cap L_{156}\ne0\}$ |
| $G$ | $\{Y:Y\cap L_{126}\ne0\}$ |

The table is the rank-two positroid facet recursion: imposing a disjoint cyclic minor gives a two-incidence variety, while an adjacent cyclic minor splits into a loop component and a three-column parallel component. Each listed variety is irreducible of dimension six, with its known source positive region.

Distinctness can be seen on the incidence resolution of $D$ over $\mathbb P(L)$. The four three-plane incidence varieties are vertical over four different planes in $\mathbb P(L)$. The four five-plane Grassmannians have fiber hyperplanes coming from four different fixed five-planes. For a two-incidence variety $D\cap D_M$, the generic fiber hyperplane over $\ell\subset L$ comes from $M+\ell$; it varies with $\ell$, because $L+M=V$ and $\dim(L\cap M)=2$. Two such families are equal only if their four-planes $M$ agree. Positivity ensures all the required external spans are distinct. The [contact geometry note](eight-point-contact.md) gives the full classification and argument.

Consequently the regularized boundary pair of the union along any row of the table is exactly the positive boundary pair of its one phase. Boundary contributions from the other phase have real dimension at most five in that variety and cannot change its six-dimensional interior or its regularized closure. No new six-dimensional boundary arises at the four-dimensional contact.

## Strict gluing proof

The following elementary criterion is useful here. Suppose two strict positive geometries share a normal projective ambient variety $X$, their union has the disjoint union of their interiors as interior, and none of their irreducible complex boundary divisors agree. If their regularized union-boundary pairs are the individual boundary pairs and $X$ has no regular top forms, their union is a strict positive geometry, with canonical form the sum using the chosen orientations.

Indeed, each summand is rational and has only its prescribed simple poles. At any boundary divisor of the first summand the second is regular, so the sum has exactly the first canonical boundary residue. The same holds with the phases exchanged. Every boundary pair is already strict and recursively normalized, and any one nonzero residue proves the top form is nonzero. A difference of two forms with those residues is regular, so it vanishes by the final hypothesis. This proves all recursive axioms, rather than only pseudo-positivity.

All hypotheses hold for $P_H,P_G$. The contact and boundary-pair assertions were proved above. The Schubert divisor $D$ is normal and Gorenstein, with

$$
\omega_D=\mathcal O_D(-5)
$$

by adjunction from $K_{\operatorname{Gr}(2,6)}=\mathcal O(-6)$ and the Plücker hyperplane class of $D$. Thus it has no regular top forms. Equation (1) has the fourteen individual nonzero canonical residues, is nonzero, and is unique.

This proves strict positive geometry for the complete regularized eight-point facet $D_{1256}$. The proof is independent of any hypothetical theorem that an arbitrary union of positive geometries is strict.

## Explicit phase form

The formulas can be computed without choosing special external data. Express $Y$ in the corresponding ordered six-row basis first.

In the $H$ basis $125678$, use

$$
C_H=\begin{pmatrix}1&0&a&b&c&d\\0&1&e&f&g&h\end{pmatrix},
\qquad F_H=ch-dg.
$$

The source eight-form is

$$
\Psi_H=-\frac{da\wedge db\wedge dc\wedge dd\wedge de\wedge df\wedge dg\wedge dh}
{a h(af-be)(bg-cf)F_H}.
$$

On $g\ne0$, take $d=ch/g$. With the normal differential last its residue is

$$
\Omega_H=
\frac{da\wedge db\wedge dc\wedge de\wedge df\wedge dg\wedge dh}
{a g h(af-be)(bg-cf)}.
\tag{3}
$$

In the $G$ basis $123456$, use distinct capital coordinate names,

$$
C_G=\begin{pmatrix}1&0&A&B&C&D\\0&1&E&F&G&H\end{pmatrix},
\qquad F_G=AF-BE.
$$

Solving $F=BE/A$ gives

$$
\Omega_G=-
\frac{dA\wedge dB\wedge dC\wedge dD\wedge dE\wedge dG\wedge dH}
{A B H(AG-CE)(CH-DG)}.
\tag{4}
$$

Both are transported to the same target divisor before adding them. Equations (3) and (4) are not expressed in the same off-contact coordinates; the external-basis changes must be retained. Their residue normalizations follow directly from the known source forms.

## Coordinate near the contact

On the open positive cell of $P_I$, use the common ordered four-column representative

$$
C_I=\begin{pmatrix}1&0&a&b\\0&1&e&f\end{pmatrix},
\qquad a,b<0,\quad e,f>0,\quad A_0=af-be>0.
$$

In particular $b/f<a/e<0$. Its canonical form is, with the common convention,

$$
\Omega_I=-\frac{da\wedge db\wedge de\wedge df}{a f A_0}.
$$

In either phase let its two exterior columns be $(x,y)^T$ and $\beta(x,y)^T$, with $\beta\geq0$. The exterior pair is $7,8$ for $H$ and $3,4$ for $G$. Each parametrization fixes the same $C_I$ at $x=y=0$, although their target coordinates away from the contact differ.

The exact pulled-back phase forms in these parameters are

$$
\begin{aligned}
\Omega_H&=\frac{da\wedge db\wedge de\wedge df\wedge dx\wedge dy\wedge d\beta}
{a\beta y A_0(by-fx)},\\
\Omega_G&=\frac{da\wedge db\wedge de\wedge df\wedge dx\wedge dy\wedge d\beta}
{x\beta f A_0(ex-ay)}.
\end{aligned}
\tag{5}
$$

Put $x=\rho\xi$, $y=\rho$, with $\rho>0$. Positivity imposes

$$
\xi\leq b/f\quad(H),\qquad a/e\leq\xi\leq0\quad(G).
\tag{6}
$$

For example, the $H$ inequalities against the last common column give $by-fx\geq0$; the $G$ inequalities against the first common column after the exterior pair give $ex-ay\geq0$, while $\Delta_{23}\geq0$ gives $x\leq0$. All other inequalities follow from the displayed positive-cell conditions. Equation (5) becomes

$$
\begin{aligned}
\Omega_H&=\Omega_I\wedge\frac{d\rho}{\rho}
\wedge\frac{d\xi}{b/f-\xi}\wedge\frac{d\beta}{\beta},\\
\Omega_G&=\Omega_I\wedge\frac{d\rho}{\rho}
\wedge\frac{a\,d\xi}{\xi(e\xi-a)}\wedge\frac{d\beta}{\beta}.
\end{aligned}
\tag{7}
$$

These are the canonical interval forms of the two different intervals in (6), together with the radial and exterior-ratio logarithmic factors. The intervals are disjoint with a nonempty gap, rather than complementary halves of a projective line. This local calculation displays unit normalizations and provides no null or doubled residue at the contact.

The supported line is proportional to

$$
(1,-\xi,a-e\xi,b-f\xi)
$$

on the common labels $1256$. Formula (6) gives the two expected sign patterns $(+,+,+,+)$ and $(+,+,-,-)$. At the rank-two incidence contact the line is not unique; distinct line intervals are contracted to the same target point. In a target affine Grassmannian chart, the local complex equation is a $2\times2$ determinant in the four normal coordinates, times the four free coordinates of $\operatorname{Gr}(2,L)$.

## Pair-vanishing limit and deeper closure

The two closed supported-line sign cones can share a line only when $u_1=u_2=0$ or $u_5=u_6=0$. For example, let $\ell=Z_1+pZ_2$ with $p>0$, so $u_5=u_6=0$. The two limiting fiber simplices, in $V/\ell$, have rays

$$
\{Z_2,Z_5,Z_6,Z_7,Z_8\},\qquad
\{Z_2,Z_3,Z_4,Z_5,Z_6\}.
$$

Their intersection is exactly the common triangle on $Z_2,Z_5,Z_6$, by the quotient-cone argument. This is the three-dimensional cyclic boundary $\Delta_{56}=0$ of $P_I$, including the one-dimensional line parameter. For $\ell=Z_5+pZ_6$ the analogous common triangle has rays $-Z_1,-Z_2,Z_6$, and gives $\Delta_{12}=0$ of $P_I$.

The complex five-dimensional varieties $\{Y:Y\cap L_{12}\ne0\}$ and $\{Y:Y\cap L_{56}\ne0\}$ do occur in the recursive boundary of both phases, but through different first-boundary parents. Their real regions differ and meet in the just-described three-dimensional pieces. The four-dimensional variety $\operatorname{Gr}(2,L)$ also occurs through several flags.

These coincidences do not ask for a sum of forms on a newly merged first boundary. The positive-geometry recursion is applied to each actual parent pair; those pairs were already identified with individual positroid pairs. Along each chosen flag the residues are its correctly oriented source residues, with zero-dimensional residues $\pm1$. This parent-specific treatment is essential to avoid inventing a spurious multiplicity two.

## Next case

The proof used distinctness of all first boundary divisors. At $n=9$ with gap sizes $(2,3)$, one phase is a six-row facet and the other a seven-row facet. Their first boundary lists already share two complex three-plane incidence varieties. At larger gaps there are more shared vertical boundaries. The argument above therefore does not automatically extend to all rank-two amplituhedra.

The subsequent [generic strict gluing proof](rank-two-gluing.md) carries out that induction, retaining the full fiber regions and their orientations. Its common Zariski-open set excludes shared horizontal divisors, and the smaller vertical unions remain strict by induction. The present eight-point argument retains the stronger conclusion for every positive external matrix.
