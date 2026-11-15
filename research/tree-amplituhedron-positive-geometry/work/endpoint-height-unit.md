# Unit form for endpoint height family

Research date: 2026-11-15. Status: complete dense-form derivation, independent review pending. For each endpoint-block source $\Sigma_a$, $a=2,3,4$, the positroid canonical form has the exact factorization

$$
\boxed{\Omega_{\Sigma_a}=\Omega_{B_a}(T)\wedge\Omega_{\Delta^5}(w)}.
\tag{1}
$$

Here $B_a$ is the six-dimensional rank-two base with first and last parallel blocks of size $a$, and $w$ is the ordered six-coefficient height/exterior simplex. The coefficient in (1) is one with compatible orientation. This extends the [five-label calculation](rank-three-height-form.md) to the remaining three endpoint types. It is a rational-form identity on a dense chart; closed image recursion is a separate assertion.

## Common residue convention

In an identity-pivot chart of $\operatorname{Gr}(3,8)$, its canonical form has the coordinate volume numerator divided by the eight cyclic three-minors. The numerator has coefficient one, up to the orientation sign. At a generic point of each $\Sigma_a$, exactly four of those cyclic minors vanish, their differentials are independent, and the other cyclic minors are positive. The iterated residue along their chosen positroid intersection component is consequently the source canonical form, with coefficient one. All Jacobians below are nonzero on the dense positive chart.

Forms will be written with the orientation that makes the final product in (1) positive; changing the ambient residue ordering changes only the overall sign. In particular, none of the calculations absorbs an unspecified positive scalar into the orientation.

We also use one elementary invariance: replacing any simplex coefficient $w_i$ by $c_i(T)w_i$, with $c_i(T)$ positive and rational in the base, preserves $\Omega_B\wedge\Omega_{\Delta^5}$. In logarithmic ratios this substitution adds only base differentials, which vanish after wedging with the full base top form. This permits comparison with the finite-slope prefix, hinge, and suffix generators of [the height-cone model](rank-three-boundary-geometry.md).

## Endpoint pair

For $a=2$, the source conditions are

$$
\operatorname{rank}C_{78}\leq1,\qquad
\operatorname{rank}C_{1278}\leq2,\qquad
\operatorname{rank}C_{5678}\leq2.
$$

Use the identity pivot $258$ and write the other columns as

$$
\begin{aligned}
C_1&=(l,s,h_1)^{\mathsf T},& C_3&=(a,b,h_3)^{\mathsf T},&
C_4&=(c,d,h_4)^{\mathsf T},\\
C_6&=(t,r,h_6)^{\mathsf T},& C_7&=(p,q,\tau)^{\mathsf T}.&&
\end{aligned}
$$

The source component is $s=t=p=q=0$. Its rank-two base has columns

$$
(l,0),\ (1,0),\ (a,b),\ (c,d),\ (0,1),\ (0,r),
$$

with $l,r,a,b,c,d>0$ and $P=ad-bc>0$. Its canonical form is

$$
\Omega_{B_2}
=\frac{dl\wedge dr\wedge da\wedge db\wedge dc\wedge dd}
{lrbcP}.
\tag{2}
$$

This normalization follows directly by taking the $p_{12}=p_{56}=0$ residues of the standard $\operatorname{Gr}(2,6)$ cyclic-minor form in the identity-pivot $25$ chart; their transverse coordinate Jacobian is one.

The four ambient cyclic equations cutting out the chosen source component are

$$
\begin{aligned}
\Delta_{812}&=-s,\\
\Delta_{567}&=ph_6-t\tau,\\
\Delta_{678}&=tq-rp,\\
\Delta_{781}&=lq-ps.
\end{aligned}
$$

Their Jacobian with respect to $(s,t,p,q)$, on the component, has absolute value $lr\tau$. The remaining four cyclic minors are

$$
\Delta_{123}=bh_1,\qquad
A:=\Delta_{234}=bh_4-dh_3,\qquad
B:=\Delta_{345}=ch_3-ah_4,\qquad
\Delta_{456}=ch_6.
$$

The curvature-coordinate Jacobian is

$$
\det\frac{\partial(A,B)}{\partial(h_3,h_4)}=ad-bc=P.
$$

Taking the four residues and changing $(h_3,h_4)$ to $(A,B)$ therefore gives exactly

$$
\Omega_{\Sigma_2}
=\Omega_{B_2}\wedge
d\log h_1\wedge d\log A\wedge d\log B\wedge
d\log h_6\wedge d\log\tau.
\tag{3}
$$

The prefix coefficient is proportional to $h_1$, the two hinge coefficients are proportional respectively to $A,B$, and the suffix coefficient is proportional to $h_6$, with positive factors depending only on the base. For the hinges this is the consecutive divided-difference identity: the determinant on $234$ detects only the hinge at 3, and that on $345$ detects only the hinge at 4. The exterior coefficients are $(\tau,1)$ in the gauge $C_8=e_3$. Thus the last five factors in (3) are the six-coefficient projective simplex form, proving (1) for $a=2$ without an additional column-splitting normalization assumption.

## Endpoint triple

For $a=3$, the source conditions are

$$
\operatorname{rank}C_{1238}\leq2,\qquad
\operatorname{rank}C_{5678}\leq2.
$$

Use the identity pivot $358$ and the ambient columns

$$
\begin{aligned}
C_1&=(l_1,s_1,h_1)^{\mathsf T},&
C_2&=(l_2,s_2,h_2)^{\mathsf T},&
C_4&=(a,b,h_4)^{\mathsf T},\\
C_6&=(t_6,r_6,h_6)^{\mathsf T},&
C_7&=(t_7,r_7,h_7)^{\mathsf T}.&&
\end{aligned}
$$

The source component is $s_1=s_2=t_6=t_7=0$. Its base form is

$$
\Omega_{B_3}
=d\log l_1\wedge d\log l_2\wedge d\log a\wedge d\log b
\wedge d\log r_6\wedge d\log r_7.
\tag{4}
$$

For a direct normalization check, the rank-two base is the component $p_{12}=p_{23}=p_{56}=p_{67}=0$ in $\operatorname{Gr}(2,7)$. In its pivot $35$ chart, the Jacobian of these four minors in $(s_1,s_2,t_6,t_7)$ has absolute value $l_2r_6$; the other three cyclic minors contribute $ab l_1r_7$. This gives exactly (4).

For the rank-three source, use the four cyclic cuts

$$
\Delta_{812},\quad\Delta_{123},\quad\Delta_{567},\quad\Delta_{678}.
$$

The first pair depends on $(s_1,s_2)$ with Jacobian

$$
D_L=l_2h_1-l_1h_2,
$$

and the second pair depends on $(t_6,t_7)$ with Jacobian

$$
D_R=r_6h_7-r_7h_6.
$$

Both are positive on the dense height cone. The remaining cyclic minors are

$$
\Delta_{234}=bh_2,\qquad
\Delta_{345}=-h_4,\qquad
\Delta_{456}=ah_6,\qquad
\Delta_{781}=l_1r_7.
$$

Introduce the positive height coordinates

$$
L_1=\frac{h_1}{l_1}-\frac{h_2}{l_2},\qquad
L_2=\frac{h_2}{l_2},\qquad H=-h_4,\qquad
R_1=\frac{h_6}{r_6},\qquad
R_2=\frac{h_7}{r_7}-\frac{h_6}{r_6}.
$$

At fixed base, the Jacobian from these five coordinates to $(h_1,h_2,h_4,h_6,h_7)$ has absolute value $l_1l_2r_6r_7$. Moreover,

$$
D_L=l_1l_2L_1,\quad D_R=r_6r_7R_2,\quad
h_2=l_2L_2,\quad h_6=r_6R_1.
$$

Substitution into the residue denominator

$$
D_LD_R\,(bh_2)\,(-h_4)\,(ah_6)\,(l_1r_7)
$$

proves

$$
\Omega_{\Sigma_3}
=\Omega_{B_3}\wedge
d\log L_1\wedge d\log L_2\wedge d\log H
\wedge d\log R_1\wedge d\log R_2.
\tag{5}
$$

The first two coefficients are the weighted prefix differences and the last two are the weighted suffix differences. The single hinge coefficient is $H$ times a positive base factor. The sixth coefficient is the exterior coefficient at 8, fixed to one. Hence (5) is precisely (1).

## Two four-blocks

For $a=4$, the source is

$$
\operatorname{rank}C_{1234}\leq2,\qquad
\operatorname{rank}C_{5678}\leq2.
$$

There is no exterior column. The base is the product of the positive coordinate simplices on the two four-blocks. Use representatives

$$
T_L=(u_1,u_2,u_3,1,0,0,0,0),\qquad
T_R=(0,0,0,0,1,v_6,v_7,v_8),
$$

and fix the height row by $h_4=h_5=0$ and $h_8=1$. Its remaining entries are $h_1,h_2,h_3,h_6,h_7$. The six-dimensional base form is

$$
\Omega_{B_4}
=d\log u_1\wedge d\log u_2\wedge d\log u_3
\wedge d\log v_6\wedge d\log v_7\wedge d\log v_8.
\tag{6}
$$

To compute the source residue, start with the ambient identity pivot $458$ and write

$$
C_i'=(u_i,y_i,h_i)^{\mathsf T}\ (i=1,2,3),\qquad
C_j'=(x_j,z_j,h_j)^{\mathsf T}\ (j=6,7).
$$

The source component has

$$
y_i=-v_8h_i,\qquad x_6=x_7=0,\qquad
z_j=v_j-v_8h_j.
\tag{7}
$$

This is the previous base-adapted matrix after subtracting $v_8$ times its height row from its second row. In particular, it has the required identity pivot.

Use the four cyclic cuts

$$
\Delta_{234},\quad\Delta_{123},\quad\Delta_{567},\quad\Delta_{678}.
$$

The first two have Jacobian in $(y_1,y_2)$ of absolute value

$$
h_3D_2,\qquad D_2=u_3h_2-u_2h_3.
$$

The last two have Jacobian in $(x_6,x_7)$ of absolute value

$$
E_2=z_6h_7-z_7h_6=v_6h_7-v_7h_6.
$$

The remaining cyclic minors are

$$
\Delta_{345}=h_3,\quad\Delta_{456}=h_6,\quad
\Delta_{781}=u_1(v_7-v_8h_7),\quad
\Delta_{812}=v_8D_1,
\qquad D_1=u_2h_1-u_1h_2.
$$

Changing the remaining coordinates $(y_3,z_6,z_7)$ to $(v_8,v_6,v_7)$ by (7) contributes the Jacobian $h_3$. It cancels the first factor in $h_3D_2$. The resulting source density, in the base variables and $(h_1,h_2,h_3,h_6,h_7)$, is therefore

$$
\frac{1}
{D_1D_2E_2\,h_3h_6\,u_1v_8\,(v_7-v_8h_7)}.
\tag{8}
$$

Now set

$$
\begin{aligned}
\lambda_1&=h_1/u_1-h_2/u_2,&
\lambda_2&=h_2/u_2-h_3/u_3,&
\lambda_3&=h_3/u_3,\\
\rho_1&=h_6/v_6,&
\rho_2&=h_7/v_7-h_6/v_6,&
\rho_3&=1/v_8-h_7/v_7.
\end{aligned}
\tag{9}
$$

These are the three weighted prefix and three weighted suffix coefficients. They are all positive and satisfy the projective gauge

$$
\rho_1+\rho_2+\rho_3=1/v_8.
\tag{10}
$$

At fixed base, the Jacobian from $(\lambda_1,\lambda_2,\lambda_3,\rho_1,\rho_2)$ to $(h_1,h_2,h_3,h_6,h_7)$ is $u_1u_2u_3v_6v_7$. The denominator in (8) becomes

$$
u_1^2u_2^2u_3^2v_6^2v_7^2v_8^2\,
\lambda_1\lambda_2\lambda_3\rho_1\rho_2\rho_3.
$$

Consequently the form is $\Omega_{B_4}$ wedged with

$$
\frac{(1/v_8)\,
d\lambda_1\wedge d\lambda_2\wedge d\lambda_3\wedge d\rho_1\wedge d\rho_2}
{\lambda_1\lambda_2\lambda_3\rho_1\rho_2\rho_3}.
\tag{11}
$$

Expression (11) is exactly the canonical projective simplex form on the six coefficients in the gauge (10). In general, restricting the homogeneous simplex form to a linear gauge $\rho_1+\rho_2+\rho_3=S$ contributes the numerator $S$; here $S=1/v_8$. Its base differential again vanishes after wedging with $\Omega_{B_4}$. This proves (1) for $a=4$, including the factor that would be lost by treating the height gauge as base-independent.

An exact SymPy 1.14.0 calculation formed all eight cyclic determinants directly from each displayed ambient matrix, computed the four-cut Jacobian, and performed the height-coordinate substitutions. Before the orientation signs are aligned, the ratios to the product densities in (3), (5), and (11) are respectively $-1,-1,+1$. Thus this check detects neither a missing rational factor nor a non-unit scalar; it was performed once for the new calculation.

## Consequence for a five-ray section

The six ordered quotient rays in each endpoint family form a positive cyclic four-polytope. A coordinate facet $w_i=0$ of the height simplex has unit residue

$$
\operatorname{Res}_{w_i=0}\Omega_{\Sigma_a}
=\Omega_{B_a}\wedge\Omega_{\Delta^4_i},
$$

with the induced orientation. These coefficient facets are source positroid boundaries. Taking either cyclic-circuit triangulation, the three corresponding birational source-section forms therefore push to

$$
\Omega_{B_a}\wedge\Omega_{C_{6,4}(Q(T))}
$$

with coefficient one. This is the normalization needed by the endpoint-height image construction and its comparison with the consecutive-facet horizontal residue. It does not require declaring a closed tile to be a positive geometry before its own boundary argument is supplied.
