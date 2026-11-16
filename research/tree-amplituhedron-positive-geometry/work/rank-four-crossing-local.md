# Local multiplicity of the crossing Schubert component

Research date: 2026-11-15. Status: complete local calculation, independent review pending. In the triple intersection below, the component consisting of four-planes meeting the common two-plane has generic scheme multiplicity one. An explicit sixteen-coordinate Grassmannian chart makes this statement and the possible contact with the residual component transparent.

## Configuration and point

Let

$$
E=U\oplus A\oplus B\oplus C,
\qquad\dim U=\dim A=\dim B=\dim C=2,
$$

with bases $(u_0,u_1)$, $(a_1,a_2)$, $(b_1,b_2)$, and $(c_1,c_2)$. In $\operatorname{Gr}(4,E)$ consider

$$
D_A=\{Y:Y\cap(U\oplus A)\ne0\},
$$

and similarly $D_B,D_C$. Let

$$
R=\{Y:Y\cap U\ne0\}.
$$

This is the irreducible thirteen-dimensional Schubert subvariety contained in all three divisors. Put

$$
p_1=a_1+b_1,\qquad p_2=b_2+c_1,\qquad p_3=c_2+a_2,
$$

and choose

$$
Y_0=\langle u_0,p_1,p_2,p_3\rangle.
\tag{1}
$$

The three-dimensional span of the $p_i$ meets each of $A,B,C$ trivially. Thus $Y_0$ meets each $U\oplus A_i$ exactly in $\langle u_0\rangle$, and each individual divisor is smooth there.

## Graph coordinate

A complement to $Y_0$ is

$$
T=\langle u_1,a_1,b_2,c_2\rangle.
$$

Use the affine graph chart $\operatorname{Hom}(Y_0,T)$ with coordinates $(t_i,x_i,y_i,z_i)$ for $i=0,1,2,3$. Its four-plane is spanned by

$$
\begin{aligned}
v_0&=u_0+t_0u_1+x_0a_1+y_0b_2+z_0c_2,\\
v_i&=p_i+t_iu_1+x_ia_1+y_ib_2+z_ic_2\qquad(i=1,2,3).
\end{aligned}
\tag{2}
$$

Projection to $E/U$ identifies the fixed $p_i$ as three independent components complementary to $\langle a_1,b_2,c_2\rangle$. Any vector in the span (2) which lies in $U$ must therefore be a multiple of $v_0$. Consequently the exact reduced ideal of $R$ on this entire chart is

$$
I_R=(x_0,y_0,z_0).
\tag{3}
$$

In particular, this chart meets only the incidence-rank-one part of $R$, and $R$ is smooth on it.

## Exact divisor equation

Take the determinants of the projections of (2) to $E/(U\oplus A)$, $E/(U\oplus B)$, and $E/(U\oplus C)$. After one constant orientation sign for the first determinant, the resulting equations are

$$
\begin{aligned}
F_A&=(1+z_3)y_0-y_3z_0,\\
F_B&=(1+x_1)z_0-z_1x_0,\\
F_C&=(1+y_2)x_0-x_2y_0.
\end{aligned}
\tag{4}
$$

Thus the triple intersection has the exact local presentation

$$
\begin{pmatrix}F_A\\F_B\\F_C\end{pmatrix}
=M\begin{pmatrix}x_0\\y_0\\z_0\end{pmatrix},
\qquad
M=
\begin{pmatrix}
0&1+z_3&-y_3\\
-z_1&0&1+x_1\\
1+y_2&-x_2&0
\end{pmatrix}.
\tag{5}
$$

Its coefficient determinant is

$$
\delta=(1+x_1)(1+y_2)(1+z_3)-x_2y_3z_1.
\tag{6}
$$

At the origin corresponding to $Y_0$, $\delta=1$ and

$$
dF_A=dy_0,\qquad dF_B=dz_0,\qquad dF_C=dx_0.
\tag{7}
$$

These gradients are linearly independent. More strongly, on the open set $\delta\ne0$, (5) gives an equality of ideals

$$
(F_A,F_B,F_C)=(x_0,y_0,z_0).
\tag{8}
$$

Hence the triple intersection agrees scheme-theoretically with the reduced smooth Schubert component there. Since $R$ is irreducible and this open subset of $R$ is nonempty, the coefficient of $R$ in the triple-intersection cycle is exactly one. This conclusion does not depend on a global classification of the other components.

## Contact model

After the affine renaming

$$
a=1+z_3,\ b=y_3,\ c=z_1,\ d=1+x_1,\ e=1+y_2,\ f=x_2,
\qquad (u,v,w)=(x_0,y_0,z_0),
$$

the chart splits off seven free coordinates $(t_0,t_1,t_2,t_3,y_1,z_2,x_3)$, and the three equations become

$$
av-bw=0,\qquad dw-cu=0,\qquad eu-fv=0.
\tag{9}
$$

Here $R$ is $u=v=w=0$, and the coefficient determinant is $ade-bcf$. Every point of the triple intersection outside $R$ satisfies $ade-bcf=0$. Conversely, at a coefficient point with matrix rank two, its one-dimensional kernel supplies points outside $R$ approaching the point with $(u,v,w)=0$. Thus on the rank-two coefficient locus, the residual component contacts $R$ along the hypersurface $ade-bcf=0$.

This identifies the local contact equation where the coefficient rank is two. It does not replace a separate global argument that the residual scheme has only one component, nor does it assert a scheme decomposition at the lower coefficient-rank locus.

An exact SymPy calculation formed the three projection determinants directly from (2), their coefficient matrix, and its determinant. It produced (4)–(6) exactly. This was a new local calculation and was performed once.
