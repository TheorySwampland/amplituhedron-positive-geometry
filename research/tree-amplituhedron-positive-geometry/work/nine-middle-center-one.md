# Nine-point center-one image

Date: 2026-11-15. Status: complete generic-external-data normality and top-form vanishing proof for weighted type $1;(2,2)\mid(1,3)$, independent review pending. The companion type $1;(1,3)\mid(1,3)$ is treated in [the two-triple note](nine-middle-two-triples.md). No assertion of normality for every positive external matrix is made for the first type here.

## Source and target model

Let the rank-three source have five parallel classes $P,A,B,C,D$, with sizes

$$
(p,a,b,c,d)=(1,2,2,1,3),
$$

and exactly two rank-two flats $PAB$ and $PCD$. Its generic simple configuration can be represented by the five column directions

$$
P=e_1,\quad A=e_2,\quad B=e_1+e_2,
\quad C=e_3,\quad D=e_1+e_3.
\tag{1}
$$

The source is an eight-dimensional torus-orbit closure in $\operatorname{Gr}(3,9)$. The retained source computation gives an eight-dimensional birational image under a general rank-seven external map. In the marked representative, the labels are

$$
P=2,\quad A=34,\quad B=56,\quad C=1,\quad D=789,
$$

with rank-two flats $23456$ and $12789$. This is core 447351 in [the generic middle record](nine-middle-generic-normality.json).

Let $E$ be the seven-dimensional target. Use the same letters $A,B$ for the external spans of the two size-two classes, put $c=L_C$, $p=L_P$, and write

$$
U=p\oplus c,\qquad H=A\oplus B\oplus U,\qquad
T=c+L_D.
\tag{2}
$$

For general external data, these dimensions are $2,6,4$, respectively, and $T$ is a general four-plane containing $c$, transverse to the hyperplane $H$. The first six external rows give an independent basis of $H$; varying the three rows in $D$ dominates the Grassmannian of four-planes containing $c$.

The three four-planes $A+B,U+A,U+B$ form the six-span triangle. Let

$$
Z_0=D_{A+B}\cap D_{U+A}\cap D_{U+B}
=R\cup M,
\qquad R=\operatorname{Gr}(3,H),
\tag{3}
$$

where $M$ is its normal nine-dimensional main component. The [uniform six-span theorem](six-span-triple-component.md) proves that $Z_0$ is a reduced complete intersection and that $M$ is Cohen–Macaulay.

**Theorem.** For a general four-plane $T$ containing $c$, the scheme

$$
X_T=M\cap D_T
\tag{4}
$$

is integral, normal, and eight dimensional, and

$$
H^i(X_T,\mathcal O_{X_T})=0\quad(i>0),
\qquad H^0(X_T,\omega_{X_T})=0.
\tag{5}
$$

It equals the reduced image closure of the weighted source (1). Consequently the same conclusions hold for generic positive $9\times7$ external data, and for all coordinate placements of this weighted complex matroid on a common nonempty generic open set.

## Irreducible Cartier section

The divisor $D_T$ does not contain $M$ for general $T$, so (4) is a Cartier divisor in the integral Cohen–Macaulay variety $M$. It is therefore Cohen–Macaulay and pure of dimension eight. We now identify its unique component.

On $Y\not\subset H$, set $V=Y\cap H$. The main component is the rank-four affine bundle over

$$
\Pi_0=\{V\in\operatorname{Gr}(2,H):
r_A(V),r_B(V),r_U(V)\leq1\},
\tag{6}
$$

the normal five-dimensional three-parallel-pair variety. Put $T_0=T\cap H$, a general three-plane containing $c$. Choosing a vector $w\in T\setminus H$ expresses each $Y$ over $V$ as

$$
Y=V+\mathbb C(w+u),\qquad u\in H/V.
$$

If $V\cap T_0=0$, the condition $Y\cap T\ne0$ is exactly

$$
u\in(V+T_0)/V,
\tag{7}
$$

an affine three-space. If $V\cap T_0\ne0$, the condition is automatic and the whole affine four-space occurs.

For general $T_0\supset c$, the bad base in (7) has dimension at most three. Indeed, the sublocus $c\subset V$ in $\Pi_0$ is

$$
V=c\oplus z,\qquad z\in\mathbb P(A+B),
\tag{8}
$$

of dimension three. For $V$ not containing $c$, its image in $H/c$ is a two-plane. A general $T_0/c\in\operatorname{Gr}(2,H/c)=\operatorname{Gr}(2,5)$ meets that two-plane in positive dimension on a codimension-two Schubert locus. The universal incidence therefore has dimension $5+(6-2)=9$, so its general fiber over the six-dimensional parameter space of $T_0$ has dimension at most three.

Thus the bad fibers in $X_T\setminus R$ have total dimension at most seven. Its eight-dimensional part is the affine three-plane bundle (7) over a dense open subset of the irreducible $\Pi_0$, and is irreducible.

There is no eight-dimensional component contained in $R$. The intersection $M\cap R$ has only one possible eight-dimensional component, the upper shadow of (6), described by the contact quadric in [the six-span theorem](six-span-triple-component.md#contact-quadric); the omitted rank strata there have dimension at most seven. A general member of that contact does not contain $c$. For any such $Y\subset H$, some three-plane $T_0\supset c$ is disjoint from $Y$, so a general $D_T$ does not contain the contact component. Its intersection with $R$ consequently has dimension at most seven.

Purity now proves that (4) has one irreducible component. On (7), a generic point is smooth because the base $\Pi_0$ is generically smooth. Hence (4) is generically reduced. Its Cohen–Macaulay property excludes embedded components, proving that $X_T$ is integral.

## Fixed base locus

The family of divisors $D_T$, with $c\subset T$, has base locus on $M$

$$
B_0=\{Y\in M:c\subset Y\}.
$$

It has the exact description

$$
B_0=\{Y:c\subset Y,\ Y\cap(A+B)\ne0\}.
\tag{9}
$$

For $Y\not\subset H$, this follows from (6) and (8). If $Y\subset H$ contains $c$, it necessarily meets $A+B$ in a nonzero vector $z$. The two-plane $c\oplus z$ belongs to $\Pi_0$, so $Y$ belongs to its upper shadow and hence to $M$. This proves (9) also on the closed part.

After quotienting by $c$, (9) is the Schubert divisor in $\operatorname{Gr}(2,E/c)$ for meeting the fixed four-plane $A+B$. It is irreducible of dimension seven. Its generic point lies outside $R$, with $V=c\oplus z$ and both the $A$- and $B$-components of $z$ nonzero. All three rank-one blocks of $V$ are then nonzero, so $\Pi_0$ and $M$ are smooth there.

This base locus is a divisor in the eight-dimensional section $X_T$. It must therefore be checked explicitly in the $R_1$ proof; a base-point-free Bertini assertion would not cover it.

## Regularity away from the fixed base

Write the parameter space of $T$ as

$$
\mathcal P=\operatorname{Gr}(3,E/c),\qquad\dim\mathcal P=9.
$$

For $Y\in M\setminus B_0$, projection gives a three-plane $\bar Y\subset E/c$, and $Y\cap T\ne0$ is the ordinary Schubert divisor condition $\bar Y\cap(T/c)\ne0$ in $\operatorname{Gr}(3,6)$. We use three elementary properties of this universal incidence.

First, the singular locus of the normal variety $M$ has dimension at most seven. At every point outside $B_0$, the parameter condition is a genuine divisor of $\mathcal P$, of dimension eight. The universal incidence over $\operatorname{Sing}(M)\setminus B_0$ has dimension at most fifteen. A general parameter therefore meets it in dimension at most six.

Second, the locus $\dim(\bar Y\cap T/c)\geq2$ has codimension four in the parameter Grassmannian for every fixed $\bar Y$. Its total incidence over $M\setminus B_0$ has dimension at most $9+(9-4)=14$, giving dimension at most five in a general section.

Third, over $M_{\mathrm{reg}}\setminus B_0$, restrict to intersection dimension exactly one. The universal incidence is smooth: locally the homogeneous Grassmannian action identifies it with the smooth base and the smooth rank-one-kernel stratum of a Schubert divisor. Its projection to $\mathcal P$ has smooth general fibers in characteristic zero. One may see this by localizing to the generic fiber, which is regular over a characteristic-zero field, and then shrinking the parameter space by generic smoothness.

These three statements imply that, for a general $T$, the section is regular outside $B_0$ except on a subset of dimension at most six. Since $\dim X_T=8$, all codimension-one points outside the fixed base are regular.

## Regularity along the fixed base

Let $Y$ be a generic point of $B_0$, so $Y\not\subset H$, $Y\cap H=c\oplus z$, and $M$ is smooth at $Y$. Choose a nonzero vector $p\in U\setminus c$. Then $p\notin Y$.

For a general four-plane $T\supset c$, one has

$$
Y\cap T=c,\qquad p\notin Y+T.
\tag{10}
$$

These are nonempty open conditions: modulo $Y$, the image of $T/c$ is a general three-plane in the four-dimensional $E/Y$, and it can avoid the nonzero image of $p$.

Keep $z$ and an outside-$H$ generator of $Y$ fixed, and deform the generator of $c$ in the direction $p$. The resulting planes $Y_\epsilon$ remain in $M$, because their two-plane intersections with $H$ have a rank-one $U$-block and the same rank-one $A,B$ blocks. At (10), the differential of the defining determinant of $D_T$ evaluates this deformation on its one-dimensional kernel $c$ and projects $p$ to $E/(Y+T)$. It is nonzero by (10).

Therefore $X_T$ is smooth at the generic point of the irreducible divisor $B_0$. Combining this with the previous section proves $R_1$. Since $X_T$ is Cohen–Macaulay, it satisfies $S_2$ and is normal by Serre's criterion.

## Cohomology and top-form vanishing

Normality alone is not used to infer top-form vanishing. There is a direct liaison computation.

The Grassmannian $G=\operatorname{Gr}(3,7)$ has canonical bundle $\mathcal O_G(-7)$. The complete intersection $Z_0$ of three Plücker hyperplanes has dualizing bundle $\omega_{Z_0}=\mathcal O_{Z_0}(-4)$. The other component $R=\operatorname{Gr}(3,6)$ has canonical bundle $\mathcal O_R(-6)$. Duality for the linked components in (3) therefore identifies the ideal of $M$ inside $Z_0$ as

$$
\mathcal I_{M/Z_0}
\simeq\omega_R\otimes\omega_{Z_0}^{-1}|_R
\simeq\mathcal O_R(-2).
$$

Equivalently this is the annihilator module $\operatorname{Hom}_{Z_0}(\mathcal O_R,\mathcal O_{Z_0})$. Thus there is an exact sequence

$$
0\longrightarrow\mathcal O_R(-2)
\longrightarrow\mathcal O_{Z_0}
\longrightarrow\mathcal O_M
\longrightarrow0.
\tag{11}
$$

The Plücker line bundles $\mathcal O_G(-j)$ are acyclic for $1\leq j\leq6$, while $H^i(G,\mathcal O_G)=0$ for $i>0$. On $R$, the bundles $\mathcal O_R(-2)$ and $\mathcal O_R(-3)$ are acyclic. These follow from Bott, or directly from Kodaira vanishing using the Grassmannian indices seven and six and the absence of sections of a negative ample line bundle.

The Koszul resolution of $Z_0$ and its twist by $-1$ consequently give

$$
H^i(Z_0,\mathcal O_{Z_0})=0\ (i>0),
\qquad H^i(Z_0,\mathcal O_{Z_0}(-1))=0\ (i\geq0).
$$

Using (11) and its twist yields

$$
H^i(M,\mathcal O_M)=0\ (i>0),
\qquad H^i(M,\mathcal O_M(-1))=0\ (i\geq0).
$$

Finally, (4) is a Plücker hyperplane section, so

$$
0\longrightarrow\mathcal O_M(-1)
\longrightarrow\mathcal O_M
\longrightarrow\mathcal O_{X_T}
\longrightarrow0
$$

proves the first assertion of (5). Since $X_T$ is projective and Cohen–Macaulay of dimension eight, Serre duality gives

$$
H^0(X_T,\omega_{X_T})
\simeq H^8(X_T,\mathcal O_{X_T})^*=0.
\tag{12}
$$

No rational-singularity descent is needed for this vanishing.

## Identify the image and its scope

For the source model (1), four row covectors give nonzero supported vectors on

$$
AB,\qquad CD,\qquad PAC,\qquad PBC.
$$

For example, in the displayed core basis they are $(0,1,0)$, $(0,0,1)$, $(1,-1,-1)$, and $(1,0,-1)$. Their projected supports are respectively $A+B,T,U+A,U+B$. Thus the image lies in the four divisor conditions (3)–(4). Generically its $D$-block contribution is not contained in $H$, so its image lies on the main component $M$, rather than $R$.

The source image is irreducible and eight dimensional by the retained birationality calculation. The section $X_T$ is integral of that same dimension, so the image closure equals $X_T$.

All generic conditions used above define nonempty Zariski open subsets of the external-data parameter space. The map from the three $D$ rows to the four-plane $T=c+L_D$ is dominant, while the other six rows give the fixed independent decomposition (2). Thus the theorem concerns generic rank-seven external data, including a dense generic subset of the positive external matrices. It does not use diagonal-torus transitivity on two-dimensional kernels.

The finite family of marked source placements can be handled on the intersection of their generic open sets. Together with the independently established proper-boundary image results, normality and (12) supply the two remaining ambient inputs for this weighted type in the parallel-block positive-geometry induction. The closed frontier and residue statements are those of that separate induction, not consequences of ambient normality alone.
