# Unit form for the five-label height family

For the height family with supported two-plane on labels $12345$, the dense source canonical form factors with coefficient one into the positive $\operatorname{Gr}(2,5)$ form and the six-coefficient simplex form. A cyclic-polytope triangulation then gives its rational image candidate as a sum of three birational positroid forms. This controls algebraic poles without asserting that the closed image is already a positive geometry.

Status: current derivation, 2026-11-15; independent review pending. The remaining real boundary closure problem is treated separately in [the height-closure note](rank-three-height-closure.md).

## Source and core chart

Let $Z$ be a positive $8\times7$ matrix. The source positroid variety is

$$
\Pi=\{V\in\operatorname{Gr}(3,8):\operatorname{rank}C_{678}\leq1\}.
$$

It has dimension eleven. Its image closure is the ten-dimensional Schubert variety

$$
B_{12345}=\{Y\in\operatorname{Gr}(3,7):\dim(Y\cap\operatorname{span}Z_{12345})\geq2\}.
$$

On the dense positive cell, contract the three parallel exterior columns to one column $e$ and retain their positive splitting ratios. The core is the positive $\operatorname{Gr}(3,6)$ on labels $(1,2,3,4,5,e)$. Use its pivot chart $12e$:

$$
C_{\mathrm{core}}=
\begin{pmatrix}
1&0&x_1&x_2&x_3&0\\
0&1&y_1&y_2&y_3&0\\
0&0&b_3&b_4&b_5&1
\end{pmatrix}.
$$

Let $U$ be the first two rows restricted to the first five columns, and write $p_{ij}=\det(U_i,U_j)$ for $i<j$. Thus $p_{12}=1$. Put

$$
h_2=\Delta_{123},\qquad h_3=\Delta_{234},\qquad h_4=\Delta_{345}.
$$

These three positive cyclic minors are independent fiber coordinates. Explicitly,

$$
h_2=b_3,\qquad
h_3=p_{23}b_4-p_{24}b_3,\qquad
h_4=p_{34}b_5-p_{35}b_4+p_{45}b_3.
$$

Therefore

$$
\det\frac{\partial(h_2,h_3,h_4)}{\partial(b_3,b_4,b_5)}
=p_{23}p_{34}.
\tag{1}
$$

The other three cyclic core minors are $\Delta_{45e}=p_{45}$, $\Delta_{5e1}=p_{15}$, and $\Delta_{e12}=p_{12}=1$. Substitution in the standard positive-Grassmannian canonical form gives

$$
\Omega_{\operatorname{Gr}_{\geq0}(3,6)}
=\Omega_{\operatorname{Gr}_{\geq0}(2,5)}(U)
\wedge\frac{dh_2}{h_2}\wedge\frac{dh_3}{h_3}\wedge\frac{dh_4}{h_4},
\tag{2}
$$

with the compatible orientation. Indeed, the denominator left after the change (1) is exactly $p_{12}p_{23}p_{34}p_{45}p_{15}$, the denominator of the rank-two base form. This is a direct Jacobian calculation, so there is no unspecified multiplicity in (2).

## Height and exterior coefficient

In the slope description $U_i=u_i(1,t_i)$, $t_1<\cdots<t_5$, let $\alpha_a$ be the coefficient of the hinge $\max(t_i-t_a,0)$, for $a=2,3,4$. Then

$$
h_a=u_{a-1}u_au_{a+1}(t_a-t_{a-1})(t_{a+1}-t_a)\alpha_a.
\tag{3}
$$

All factors preceding $\alpha_a$ depend only on the base and are positive. Wedging with the full six-dimensional base form removes their logarithmic differentials. Formula (2) is consequently unchanged if $h_a$ is replaced by $\alpha_a$.

Splitting the exterior core column into three adjacent parallel columns introduces the two standard logarithmic bridge factors. Equivalently, the splitting ratios have the canonical form of $\Delta^2$. This is the usual source positroid canonical-form rule for inserting an adjacent parallel column, as used in [the rank-two interval calculation](rank-two-interval-theorem.md).

Write $v_6,v_7,v_8>0$ for the exterior coefficients and normalize their sum to one. In this chart the complete source form is

$$
\Omega_\Pi
=\Omega_{\operatorname{Gr}_{\geq0}(2,5)}
\wedge d\log\alpha_2\wedge d\log\alpha_3\wedge d\log\alpha_4
\wedge\frac{dv_6\wedge dv_7}{v_6v_7v_8}.
\tag{4}
$$

The last five factors are precisely the canonical form of the projective simplex on

$$
w=(\alpha_2,\alpha_3,\alpha_4,v_6,v_7,v_8).
$$

Thus the unit factorization is

$$
\Omega_\Pi=\Omega_{\operatorname{Gr}_{\geq0}(2,5)}\wedge\Omega_{\Delta^5}(w).
\tag{5}
$$

This identifies rational forms on a dense chart. It does not identify the compactified source with a global product over the entire base boundary.

## Three birational source sections

The six ordered quotient rays are the three hinge rows followed by $Z_6,Z_7,Z_8$. Their ordered five-minors are positive by [the height-ray certificate](rank-three-boundary-geometry.md). Hence the dense image fiber is $C_{6,4}$.

The two triangulations of this cyclic circuit consist of the four-simplices obtained by omitting respectively the odd or the even ray positions. In terms of the six coefficient coordinates, one may use either

$$
w_1=0,\ w_3=0,\ w_5=0
\qquad\text{or}\qquad
w_2=0,\ w_4=0,\ w_6=0.
\tag{6}
$$

Each equation gives a codimension-one positroid boundary of $\Pi$: a vanishing hinge coefficient is a vanishing consecutive core three-minor, and a vanishing exterior coefficient is a source loop. Its positive interior has dimension ten. The supported two-plane is recovered from $Y\cap\operatorname{span}Z_{12345}$ on the dense incidence chart; the remaining five quotient rays are independent. Therefore each source section maps birationally onto $B_{12345}$.

The positively oriented sum of the three transported source-facet forms is the rational ten-form

$$
\eta_H=
\Omega_{\operatorname{Gr}_{\geq0}(2,5)}(U)
\wedge\Omega_{C_{6,4}(Q(U))}.
\tag{7}
$$

Equality follows from (5), taking the unit coefficient residue, and the ordinary cyclic-polytope triangulation identity. The two choices in (6) give the same rational form, because they agree for every positive base point, a Zariski-dense set. This is a sum of transported rational forms; no positive-geometry theorem for the closed image tiles is being presumed.

## Algebraic pole consequence

The ambient Schubert variety $B_{12345}$ is normal. Apply [the positroid projection theorem](positroid-pole-center.md) to each of the three birational source sections in either choice (6). Each summand has only simple poles, all on dimension-preserving images of positroid facets of that section. Consequently $\eta_H$ has no higher-order pole and no pole divisor outside the finite union of these source-boundary images. Complex indeterminacy cannot introduce an additional pole divisor.

On the dense positive base, the internal simplex walls cancel by the polytope identity. The remaining poles and residues must still be matched to the actual closed H boundary pairs, including base degenerations and any coincidence of projected source faces. This final identification, and full positive geometry of those closed boundary pairs, is not a consequence of the rational identity (7). The factorization supplies their normalization once that geometry is proved.
