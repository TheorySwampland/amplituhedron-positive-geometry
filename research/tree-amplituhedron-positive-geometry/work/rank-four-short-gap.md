# Rank-four short-gap horizontal boundary

Status: constructive derivation, 2026-11-15; independent review pending. This note identifies three fourteen-dimensional horizontal boundary source models in the consecutive facet of $\mathcal A_{9,4,4}$, proves normality of their image ambients, and identifies several actual thirteen-dimensional source-facet image pairs. It does not claim their full recursive positive geometry.

## Source and target formula

Let $Z$ be a positive $9\times8$ matrix, put $I=1234$, and consider the rank-one incidence chart of $D_I$. Use the [consecutive-facet coordinates](consecutive-facet.md)

$$
C=\begin{pmatrix}u_1&u_2&u_3&u_4&0&\cdots&0\\ B_1&B_2&B_3&B_4&B_5&\cdots&B_9\end{pmatrix},
\qquad u_i>0,
$$

where the bottom block has three rows, the exterior block $B_{56789}$ has rank three, and $B_1=0$ after a row operation. Set

$$
d_2=B_2/u_2,\qquad d_3=B_3/u_3-B_2/u_2,\qquad d_4=B_4/u_4-B_3/u_3.
$$

The lower source and external configuration are

$$
W=(d_2,d_3,d_4,B_5,B_6,B_7,B_8,B_9),
\qquad Q=(R_2,R_3,R_4,Z_5,Z_6,Z_7,Z_8,Z_9),
$$

in the quotient by $\ell=\sum_{i=1}^4u_iZ_i$, with $R_a=\sum_{i=a}^4u_iZ_i$. Thus the lower problem is $\mathcal A_{8,3,4}(Q)$.

The three lower short-gap facets whose unique full source phase has a loop among the bridge columns give the following models. Label sets in the table are unordered; the displayed minors below fix an increasing order when signs matter.

| Lower loop | Lower physical support | Parent parallel block $B$ | Parent rank-two block $T$ | Second parent support $J$ |
| --- | --- | --- | --- | --- |
| $1$ ($d_2=0$) | $2378$ | $12$ | $567$ | $3489$ |
| $2$ ($d_3=0$) | $1348$ | $23$ | $678$ | $1459$ |
| $3$ ($d_4=0$) | $1245$ | $34$ | $789$ | $1256$ |

For each row, define the closed source variety

$$
\Pi_{B,T}=\left\{V\in\operatorname{Gr}(4,9):
\operatorname{rank}C_B\leq1,\quad
\operatorname{rank}C_T\leq2,\quad
\operatorname{rank}C_{56789}\leq3\right\}.
\tag{1}
$$

These are exactly the original parent rank conditions. Indeed, $d_a=0$ means that the adjacent original columns $a-1,a$ are proportional. The lower short-gap source theorem deletes that bridge loop and imposes the cyclic three-minor on the opposite lower gap. Those three lower columns are precisely the displayed exterior block $T$.

For example, the requested lower support $1245$ has loop $d_4$ and $\det(B_7,B_8,B_9)=0$. It therefore gives

$$
\operatorname{rank}C_{34}\leq1,\qquad
\operatorname{rank}C_{789}\leq2,\qquad
\operatorname{rank}C_{56789}\leq3.
\tag{2}
$$

The closed set in (1) is an irreducible positroid variety of dimension fourteen. One direct dimension calculation uses the independent column groups. The parallel block has dimension five as a space of $4\times2$ matrices. For the exterior block, choose a flag $R_2\subset R_3\subset\mathbb C^4$, of dimensions two and three; its flag parameter has dimension five. The three columns in $T$ lie in $R_2$, giving six parameters, and the other two exterior columns lie in $R_3$, giving six more. Thus the exterior block has dimension seventeen. The two remaining columns are free, giving eight parameters. The full-rank matrix locus has dimension $5+17+8=30$, and quotienting by $\operatorname{GL}_4$ gives fourteen.

The same flag presentation proves irreducibility of the rank locus. Its dense nonnegative cell is nonempty: choose $u_i>0$ and the open lower loop facet, using the proved short-gap source theorem and the positivity equivalence for the consecutive-facet chart. Hence its generic matroid is a positroid, and (1) is its closure. Equivalently, all three prescribed rank conditions are cyclic-interval conditions, and the irreducible component containing this dense positive cell is the whole rank locus.

## Birational image and normality

The image closure of (1) is

$$
X_{B,T}=D_{1234}\cap D_J\subset\operatorname{Gr}(4,8).
\tag{3}
$$

Here is the direct bracket calculation. Write a row basis of $Y$ as $(\ell,y_2,y_3,y_4)$ and compute lower brackets by prepending $\ell$. Modulo $\ell$,

$$
R_2=-u_1Z_1,\qquad
R_3=-u_1Z_1-u_2Z_2,\qquad
R_4=u_4Z_4.
$$

Consequently the three lower physical equations become, up to the chosen quotient orientation,

$$
\begin{aligned}
\langle Y/\ell,Q_{2378}\rangle&=u_3u_4\langle Y,Z_{3489}\rangle,\\
\langle Y/\ell,Q_{1348}\rangle&=-u_1u_4\langle Y,Z_{1459}\rangle,\\
\langle Y/\ell,Q_{1245}\rangle&=u_1u_2\langle Y,Z_{1256}\rangle.
\end{aligned}
\tag{4}
$$

All factors are nonzero on the indicated dense chart. The minus sign in the middle row uses the increasing support $1459$; changing to its cyclic physical convention changes the accompanying sign convention, not its zero locus.

The map from $\Pi_{B,T}$ is birational onto its image. A generic target determines $\ell=Y\cap L_{1234}$ and hence the projective vector $u$. The lower loop facet uses exactly seven of the eight rows of the positive $8\times7$ matrix $Q(u)$. Those seven rows form an invertible matrix, so $Y/\ell$ determines the lower source uniquely. Reconstruction then determines $C$ rationally. This works on a nonempty complex open set because it works on the dense positive chart.

Each pair of four-planes in (3) overlaps in the two-plane $L_{I\cap J}$. Thus the [two-divisor theorem](two-divisor-geometry.md) makes the intersection irreducible of dimension fourteen. The birational image just constructed has that dimension and lies in the intersection, proving equality in (3).

For a concrete common basis, choose $e_1,e_2$ in $L_B$, $e_3,e_4$ in $L_{I\cap J}$, and $e_5,e_6$ in $L_{J\setminus I}$, then complete to a basis of $\mathbb C^8$. The two four-planes are

$$
L_I=\langle e_1,e_2,e_3,e_4\rangle,
\qquad L_J=\langle e_3,e_4,e_5,e_6\rangle.
$$

In this auxiliary coordinate system, (3) is the irreducible positroid intersection

$$
\Delta_{5678}(Y)=\Delta_{1278}(Y)=0.
$$

It is normal, Cohen–Macaulay, and has rational singularities. These are intrinsic complex conclusions; the auxiliary nonnegative locus is not asserted to be the original positive image. Adjunction also gives $\omega_{X_{B,T}}\simeq\mathcal O_{X_{B,T}}(-6)$.

Define the actual closed horizontal region by

$$
P_{B,T}=\Phi_Z((\Pi_{B,T})_{\geq0}).
\tag{5}
$$

This is the closure of the dense lower short-gap horizontal phase over $u_i>0$. Compactness makes its image closed, and the open source cell is dense in its nonnegative closure. The lower short-gap theorem excludes a second full-dimensional phase on this dense parent chart. Higher parent incidence has target dimension at most twelve; a vertical base component has a different complex ambient from (3). Thus neither supplies a second fourteen-dimensional phase on this horizontal component. Equation (5), rather than an unrestricted intersection of $X_{B,T}(\mathbb R)$ with the amplituhedron, specifies the regularized horizontal pair.

## Supported coefficient and positive facet selection

Write $B=\{a,b\}$ and split its nonzero positive parallel columns as

$$
C_a=t p,\qquad C_b=(1-t)p,\qquad 0<t<1.
$$

Let $f$ be the covector annihilating the rank-three exterior span $C_{56789}$. Put $\alpha=f(p)$. If $A=I\setminus B=\{i,j\}$, then the supported row has coefficients

$$
u_i=f(C_i),\quad u_j=f(C_j),\quad
u_a=t\alpha,\quad u_b=(1-t)\alpha.
\tag{6}
$$

After merging the parallel block, the supported block has three ordered columns. Their supported coefficients are positive in the open source cell. The two endpoints of this ordered triple give genuine nonloop coefficient facets. A zero middle coefficient with positive endpoint coefficients does not give the generic complex coefficient divisor as a positive facet.

To prove the last assertion, call the three merged columns $A_1,A_2,A_3$, let their supported coefficients be $v_1,v_2,v_3$, and suppose $v_2=0$, $v_1,v_3>0$. Then $A_2$ lies in the three-dimensional exterior span. For every pair of exterior columns $E_s,E_t$, the ordered maximal minors using $(A_1,A_2,E_s,E_t)$ and $(A_2,A_3,E_s,E_t)$ have opposite coefficients $v_1$ and $-v_3$ multiplying the same three-dimensional determinant. Nonnegativity forces that determinant to vanish for every exterior pair. Since the exterior block spans dimension three, $A_2=0$.

Therefore the middle vanishing forces an original loop when the middle merged column is a singleton, and forces both parallel columns to vanish when it is the merged block. This distinction is essential for the middle pair $B=23$.

## Closed source-facet image

The following are four actual source facets of each horizontal model, arising from the two split endpoints and the two endpoints of the merged supported block. Other source facets, involving further lower positroid boundaries, are outside the present classification.

| Parallel block | Two split facets | First nonloop coefficient facet | Second nonloop coefficient facet |
| --- | --- | --- | --- |
| $12$ | Loop 1; loop 2 | $\alpha=0$: target meets $L_{34}$ | $u_4=0$: target meets $L_{123}$ and $L_{3489}$ |
| $23$ | Loop 2; loop 3 | $u_1=0$: target meets $L_{234}$ and $L_{1459}$ | $u_4=0$: target meets $L_{123}$ and $L_{1459}$ |
| $34$ | Loop 3; loop 4 | $u_1=0$: target meets $L_{234}$ and $L_{1256}$ | $\alpha=0$: target meets $L_{12}$ |

Each displayed source facet has dimension thirteen and is the nonnegative closure of its indicated dense positive cell. In each case, its **closed positive target piece is defined to be the compact image of that source facet**. Normality of the ambient variety does not identify this piece with the entire positive interval-incidence region on the same ambient.

### Split endpoint

The equations $t=0,1$ give loop $a$ and loop $b$. The remaining eight rows of $Z$ form an invertible matrix. The source facet is therefore carried isomorphically to its target by an invertible Grassmannian map. Its entire closed pair is a standard positroid positive geometry, and its ambient is normal with rational singularities.

### Singleton endpoint

For a singleton endpoint $i$ in the table, the exact closed source facet is

$$
\Gamma_i=\left\{V\in\Pi_{B,T}:
\operatorname{rank}C_{\{i\}\cup56789}\leq3\right\}.
\tag{7}
$$

All added rank sets in the table are cyclic intervals. The flag parameter count drops by one: the singleton column $C_i$ is constrained to the exterior three-space. A dense positive cell is obtained by applying the consecutive supported-line construction to the remaining three-label interval, with the bridge loop and the same opposite cyclic three-minor. Thus (7) is an actual thirteen-dimensional positroid facet, not merely a complex equation meeting the positive source.

Its image closure is

$$
X_i=\{Y:Y\cap L_{I\setminus\{i\}}\ne0,\quad Y\cap L_J\ne0\}.
\tag{8}
$$

The same supported-line recovery proves birationality on a dense open set. The three-plane and four-plane in (8) meet in a line and span a six-plane. Their independent-witness incidence has dimension $2+3+\dim\operatorname{Gr}(2,6)=13$. Every four-plane $Y\subset\mathbb C^8$ meets their six-dimensional sum in dimension at least two, so coincident-witness points are also limits of independent-witness points. Hence (8) is irreducible. A basis making the two subspaces the coordinate intervals $123$ and $3456$ makes (8) a single positroid variety. It is normal, Cohen–Macaulay, and has rational singularities.

The closed real piece is precisely $\Phi_Z((\Gamma_i)_{\geq0})$. No equality with a larger raw incidence intersection is used.

### Vanishing merged endpoint

For $B=12$ or $B=34$, the merged block is an endpoint, and $\alpha=0$ gives the additional nonloop source facet

$$
\Gamma_\alpha=\left\{V\in\Pi_{B,T}:
\operatorname{rank}C_{B\cup56789}\leq3\right\}.
\tag{9}
$$

The block line $p$ now lies in the exterior three-space. This is one additional equation at the generic flag point, so the source dimension is thirteen. It has a dense nonnegative cell: the supported line lies on the remaining adjacent pair $A=I\setminus B$, and the reduced rank-three source has one adjacent parallel pair together with the cyclic three-minor condition on $T$. Splitting that pair reduces its construction to an ordinary cyclic positroid boundary on seven lower labels. Thus (9) is a genuine source facet with all original columns nonzero on its generic positive cell.

Its target ambient is the Schubert variety

$$
S_A=\{Y\in\operatorname{Gr}(4,8):Y\cap L_A\ne0\},
\qquad A=34\text{ or }12.
\tag{10}
$$

This variety has dimension thirteen and is normal with rational singularities. The map in (9) is birational onto it. Indeed, for a generic $Y\in S_A$, recover $\ell=Y\cap L_A$ and the two-plane $U=Y\cap L_{I\cup J}$. Projecting $U$ to $L_{I\cup J}/L_J\cong L_B$ recovers a unique line $F\subset L_B$, because $\ell$ projects to zero and the other generic direction does not. Its two coefficients recover the parallel-column ratio. The eight effective external rows obtained by replacing $Z_a,Z_b$ by their combination along $F$ are generically independent, so the source is recovered uniquely. The recovered source has the rank conditions (9): $\ell$ supplies the supported line on $A$, and $U$ supplies a source two-plane supported on $I\cup J$, equivalent to $\operatorname{rank}C_T\leq2$.

On the positive locus the effective eight-row determinant is a positive combination of two ordered maximal minors of $Z$, so no exceptional ratio occurs for $0\leq t\leq1$.

Crucially, the actual positive boundary piece is

$$
P_\alpha=\Phi_Z((\Gamma_\alpha)_{\geq0})\subset S_A(\mathbb R),
\tag{11}
$$

not an asserted equality with the full interval-incidence region on $A$. For example, for $B=34$, after quotienting by the supported line on $12$, the lower source still has an adjacent parallel pair $23$ and rank at most two on its columns $678$. Those restrictions remain part of the piece (11). Zariski density in $S_A$ does not remove them from its real-region definition.

For the middle block $B=23$, $\alpha=0$ is the middle supported coefficient. On the locus $u_1,u_4>0$, positivity instead forces $C_2=C_3=0$. The generic thirteen-dimensional complex rank divisor corresponding to (9) therefore is not a positive source facet in this case. It must not be appended as a boundary pair merely because its ambient Schubert variety meets the amplituhedron.

## Boundary and residue scope

The birational corank-one interior/frontier theorem identifies the dimension-preserving source-facet images just listed with actual regularized first boundaries of (5). Their compact regions are the source images specified in (7), (9), and the loop cases. This use of the theorem requires only the established all-rank positive-fiber rigidity and birationality; it does not require every descendant image to be normal in advance.

Let $\Omega_{\Pi}$ be the standard source positroid canonical form and push it birationally to the normal variety (3). The [normal-image pole and residue theorem](positroid-pole-center.md) gives, for each displayed noncollapsed source facet $\Gamma$,

$$
\operatorname{Res}_{\overline{\Phi_Z(\Gamma)}}(\Phi_{Z*}\Omega_{\Pi})
=\pm\Phi_{Z*}\Omega_\Gamma,
$$

with the sign fixed by the induced source orientation and with coefficient one. This is unit transport of the source facet form. Apart from the invertible loop cases, it is not yet a claim that every pushed form satisfies all deeper positive-geometry axioms on its specified closed real piece. The remaining recursion concerns further source facets of these models and their noncollapsed descendants.
