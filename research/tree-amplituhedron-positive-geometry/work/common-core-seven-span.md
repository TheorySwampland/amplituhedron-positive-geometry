# Common-core triple with seven-dimensional span

Date: 2026-11-15. Status: complete component, depth, and intrinsic codimension-one regularity derivation, independent review pending. In $\operatorname{Gr}(3,7)$, three four-planes with a common two-plane, pairwise intersection exactly that two-plane, and total span seven have a reduced triple divisor intersection with exactly two normal components. The main component is Cohen–Macaulay by linkage and is regular in codimension one by the local geometry below. No corank-one positroid-image theorem is used for its $R_1$ property. A further argument extends the result to the same configuration in every $\operatorname{Gr}(k,k+4)$ with $k\geq3$.

This is a fixed-subspace normality theorem. It does not identify a particular higher-corank amplituhedron boundary or prove its positive geometry.

## Configuration and statement

Write $E=U\oplus Q$, with $\dim U=2$ and $\dim Q=5$. Let $A,B,C\subset Q$ be two-planes satisfying

$$
A\cap B=A\cap C=B\cap C=0,
\qquad A+B+C=Q.
$$

The fixed four-planes are $U\oplus A,U\oplus B,U\oplus C$. In $G=\operatorname{Gr}(3,E)$, put

$$
D_P=\{Y:Y\cap(U\oplus P)\ne0\},
\quad P=A,B,C,
\qquad Z=D_A\cap D_B\cap D_C,
\tag{1}
$$

where $Z$ carries the scheme structure of the three determinant equations. Each $D_P$ is a Cartier divisor. The two components are

$$
R=\{Y:Y\cap U\ne0\},
\qquad M=\overline{Z\setminus R}.
\tag{2}
$$

Both have dimension nine. The triple $Z$ is reduced and a local complete intersection, $M$ is Cohen–Macaulay, and both $R$ and $M$ are normal.

There is a single linear-algebra normal form for the stated configuration. Indeed, $A+B$ has dimension four and its intersection with $C$ is a line. A nonzero vector on that line has nonzero components in both $A$ and $B$, by the pairwise-disjointness assumption. Choosing bases in $A,B$, then a remaining vector of $C$, gives

$$
A=\langle x_1,x_2\rangle,\quad
B=\langle x_3,x_4\rangle,\quad
C=\langle x_5,x_1+x_3\rangle.
\tag{3}
$$

All subsequent arguments use this normal form, so no generic-position hypothesis beyond the stated dimensions is added.

## Base away from the common core

On $Y\cap U=0$, projection to $Q$ expresses $Y$ as a graph

$$
Y=\operatorname{graph}(f),\qquad
T\in\operatorname{Gr}(3,Q),\quad f:T\to U.
$$

The three equations are scheme-theoretic pullbacks of $T\cap A,T\cap B,T\cap C\ne0$. Thus $Z\setminus R$ is a rank-six vector bundle over the three-dimensional linear section

$$
\mathcal B=
\{L\in\operatorname{Gr}(2,Q^*):
\operatorname{rank}(L|_A),
\operatorname{rank}(L|_B),
\operatorname{rank}(L|_C)\leq1\},
\tag{4}
$$

where $L=T^\perp$.

In the Plücker coordinates of (3), its three linear equations are $p_{12}=p_{34}=p_{15}+p_{35}=0$. With

$$
(a,b,c,d,e,f,h)
=(p_{13},p_{14},p_{15},p_{23},p_{24},p_{25},-p_{45}),
$$

the scheme is the subvariety of $\mathbb P^6$ with ideal

$$
(ae-bd,\ af-cd,\ bf-ce,\ ah-bc,\ dh-ce).
\tag{5}
$$

The [explicit linear-section calculation](seven-span-linear-section.md) proves that this is an integral normal threefold with precisely three ordinary double points. The calculation is short enough to summarize: the charts $a,b,c,d\ne0$ are affine three-spaces. The remaining charts are three-dimensional quadratic hypersurfaces:

| Chart | Remaining equation after eliminating two coordinates |
| --- | --- |
| $e=1$ | $dh-bf=0$ in $(b,d,f,h)$ |
| $f=1$ | $dh-ce=0$ in $(c,d,e,h)$ |
| $h=1$ | $bf-ce=0$ in $(b,c,e,f)$ |

Each chart is integral and normal, each meets the dense chart $a\ne0$, and the only singular points are the origins in the last three charts, namely $[e],[f],[h]$. Hence $M\setminus R$ is irreducible of dimension $3+6=9$, and its singular locus has dimension six, of codimension three.

In particular, $M$ satisfies $R_1$ away from $R$. The remaining work concerns the contact with $R$.

## Component and multiplicity

The Schubert variety $R$ is irreducible of dimension nine: choose $\ell=Y\cap U\in\mathbb P(U)$ and a three-plane containing $\ell$, giving $1+\dim\operatorname{Gr}(2,6)=9$. Its smaller stratum $Y\supset U$ has dimension four. It is a normal Cohen–Macaulay Schubert variety; on frame charts its equations are the maximal minors of the projection to $Q$.

Every point of $R$ lies in all three divisors. Together with the description of $Z\setminus R$, this proves that the underlying triple has exactly the two distinct nine-dimensional components in (2).

The main component is generically reduced by (4)–(5). To see multiplicity one along $R$, take a surjection $q:Q\to\mathbb C^3$ whose five columns in the basis (3) are

$$
(e_1,e_2,e_2,e_3,e_3),
\tag{6}
$$

put $T=\ker q$, and take $Y=\mathbb C u_0\oplus T$ for a nonzero $u_0\in U$. The restrictions of $q$ to each of $A,B,C$ have rank two. At this point the three determinant differentials are, on the normal direction deforming $u_0$, nonzero multiples of the annihilators of the three image planes

$$
\langle e_1,e_2\rangle,\quad
\langle e_2,e_3\rangle,\quad
\langle e_3,e_1+e_2\rangle.
$$

Those annihilators are linearly independent. Thus the triple is smooth of codimension three at this point of $R$, proving its generic multiplicity one.

The three equations have height three in the smooth twelve-dimensional Grassmannian. They form a regular sequence, so $Z$ is Cohen–Macaulay and Gorenstein. Generic reducedness on both components and absence of embedded associated primes imply that $Z$ is reduced. Its component ideals consequently satisfy

$$
\mathcal I_Z=\mathcal I_R\cap\mathcal I_M,
\qquad (\mathcal I_Z:\mathcal I_R)=\mathcal I_M.
\tag{7}
$$

The residual-depth argument in [the common-core linkage note](rank-four-crossing-linkage.md#residual-depth) now applies: $R$ is Cohen–Macaulay, and complete-intersection linkage makes $M$ Cohen–Macaulay as well. This supplies $S_2$; no regularity assertion has yet been inferred from linkage.

## Conormal determinant on the Schubert component

Consider the following good open subset of $R$:

$$
\dim(Y\cap U)=1,\qquad
T=\operatorname{pr}_QY\in\operatorname{Gr}(2,Q),\qquad
T\cap A=T\cap B=T\cap C=0.
\tag{8}
$$

Over $T$, the other parameters are $\ell=Y\cap U\in\mathbb P(U)$ and a map $T\to U/\ell$. Thus this part of $R$ is locally a rank-two vector bundle over $\mathbb P(U)\times\operatorname{Gr}(2,Q)$.

Put $N=T^\perp\subset Q^*$, of dimension three. Each restriction $N\to P^*$ for $P=A,B,C$ is surjective, with a one-dimensional kernel

$$
\ell_P=\operatorname{Ann}(T+P)\subset N.
$$

These three lines give the rows of the normal derivative matrix of the three divisor equations along $R$. Their determinant, defined up to a unit after choosing local frames, will be denoted $\delta$.

They cannot all coincide: a common nonzero vector would annihilate $A+B+C=Q$. Thus their span has dimension at least two. Consequently

$$
\delta=0\quad\Longleftrightarrow\quad
\dim\langle\ell_A,\ell_B,\ell_C\rangle=2
\tag{9}
$$

throughout (8); the normal derivative matrix has exactly rank two on its zero set.

## Irreducible and simple contact

The determinant locus in (9), viewed as a locus of $N\in\operatorname{Gr}(3,Q^*)$, has an exact flag model. Let $L=\langle\ell_A,\ell_B,\ell_C\rangle$. Then $L\subset N$, $\dim L=2$, and the restriction of $L$ to each of $A,B,C$ has rank at most one. Thus $L$ belongs to the normal threefold $\mathcal B$ of (4).

Conversely, if $L\in\mathcal B$ and $N\supset L$ is a three-plane whose restrictions to $A,B,C$ all have rank two, each kernel line $\ell_P$ lies in $L$. Equation (9) therefore holds, and it recovers $L$ uniquely. These assignments are algebraic on this rank-open set. Hence the determinant-zero locus on (8), with its reduced structure, is isomorphic to an open subset of

$$
\{(L,N):L\in\mathcal B,\ L\subset N,\ \dim N=3\},
\tag{10}
$$

a $\mathbb P^2$-bundle over $\mathcal B$. It is nonempty, irreducible, and has dimension five in the six-dimensional Grassmannian of $T$'s. Restoring $\ell$ and the rank-two graph parameter makes a single irreducible eight-dimensional contact locus in $R$.

The determinant vanishes to order one generically on this locus. For an explicit transverse path, take $N(t)$ represented by a quotient $q_t:Q\to\mathbb C^3$ with columns

$$
(e_1,e_2,e_2,e_3,e_1+t e_3).
\tag{11}
$$

All three block restrictions have rank two near $t=0$. Their annihilator normals can be taken to be

$$
e_3,\qquad e_1,\qquad -t e_1+t e_2+e_3.
$$

Their determinant is $t$, up to an overall nonzero scalar. This proves simple vanishing at one point and hence generic simple vanishing on the irreducible determinant locus. In particular that locus is generically smooth.

## Residual regularity at the contact

At a point of (8), $R$ is smooth of codimension three. In completed regular local coordinates write its ideal as $(x_1,x_2,x_3)$ and the three divisor equations as

$$
F_i=\sum_j a_{ij}(s,x)x_j,
\tag{12}
$$

where $s$ are coordinates along $R$. The restriction of the coefficient matrix to $x=0$ is the normal derivative matrix above.

At a point where $\delta=0$, this matrix has rank two. After permuting equations and normal coordinates, an invertible $2\times2$ block allows using $F_1,F_2,x_3$ as normal coordinates. Modulo $F_1,F_2$, the third equation is

$$
F_3=x_3g(s,x_3),\qquad
g(s,0)=\text{unit}\cdot\delta(s).
\tag{13}
$$

The latter equality is the Schur-complement formula for the normal derivative matrix. By the colon description (7), the residual component is locally

$$
M:\quad F_1=F_2=g=0.
\tag{14}
$$

At a generic point of the contact, $\delta$ has a nonzero derivative along $R$, by (10)–(11). Equation (13) then shows that $g$ has a nonzero derivative. Thus $M$ is regular at the generic point of the eight-dimensional contact. This is an intrinsic regularity calculation; it does not use a source map or a normality descent assertion.

This calculation also identifies the contact set on (8): when $\delta\ne0$, the triple ideal equals the ideal of $R$ and there is no residual component; when $\delta=0$, equations (13)–(14) place the point in $M$.

## No other divisorial regularity gap

The part of $R$ excluded by (8) has dimension at most seven, apart from the smaller four-dimensional stratum $Y\supset U$. Indeed, for a fixed two-plane $P\subset Q$, the Schubert locus

$$
\{T\in\operatorname{Gr}(2,5):T\cap P\ne0\}
$$

has codimension two and dimension four. Adding the choice of $\ell$ and the rank-two graph parameter gives dimension $4+1+2=7$. The union for $P=A,B,C$ has the same upper bound.

The main component has dimension nine. Thus no excluded locus can contain a codimension-one point of $M$. Away from $R$, its singular locus has dimension six by (4)–(5). Within the good part of $R$, the only divisorial contact is irreducible and its generic point is regular by (14). It follows that $M$ satisfies $R_1$.

Since $M$ is Cohen–Macaulay by linkage, it satisfies $S_2$. Serre's criterion now proves its normality. The Schubert component $R$ was already normal, completing the theorem.

## Larger-rank extension

The same total-span-seven configuration has two normal components in $\operatorname{Gr}(k,k+4)$ for every $k\geq3$. Let $H=U+A+B+C$ have dimension seven inside the ambient $(k+4)$-space. On the open set $\dim(Y\cap H)=3$, put $T=Y\cap H$. After splitting the ambient quotient by $H$, this open set is a vector bundle

$$
\operatorname{Hom}(E/H,H/\mathcal T)
\longrightarrow\operatorname{Gr}(3,H)
\tag{15}
$$

of rank $4(k-3)$. The three divisor equations pull back from the rank-three theorem. Hence their intersection on this open set has the two normal components lifted from $R$ and $M$, each of dimension $4k-3$.

For $k>3$, the excluded locus

$$
W=\{Y:\dim(Y\cap H)\geq4\}
\tag{16}
$$

is an irreducible Schubert variety of codimension four in the ambient Grassmannian. It is the first rank drop of $Y\to E/H$, a map with source dimension $k$ and target dimension $k-3$. No component of three equations can be contained in this codimension-four set. Thus the entire triple still has exactly two components, one the Schubert variety $R_k=\{Y:Y\cap U\ne0\}$ and the other the main component $M_k$.

The two generic points lie in (15), where the rank-three theorem gives multiplicity one. As before, height three gives a local complete intersection and generic reducedness gives a reduced scheme. Linking to the Cohen–Macaulay Schubert component $R_k$ proves $M_k$ Cohen–Macaulay.

The new point is that $W$ has codimension one in $M_k$, so it cannot be discarded in the regularity argument. It lies in the triple: a four-plane inside the seven-dimensional $H$ meets every fixed four-plane. It is not contained in $R_k$, and therefore is contained in $M_k$.

Here is a point at which the triple is smooth along this divisor. In the normal form (3), take the four-plane

$$
T_4=\ker(x_1^*+x_2^*+x_3^*+x_4^*+x_5^*)\subset Q.
$$

Its intersections with $A,B,C$ are respectively the independent lines generated by

$$
x_1-x_2,\qquad
x_3-x_4,\qquad
x_1+x_3-2x_5.
\tag{17}
$$

Choose a $(k-4)$-plane $P$ in a complement of $H$ and set $Y=T_4\oplus P$. For $k=4$, take $P=0$. Then $Y\cap U=0$ and $\dim(Y\cap H)=4$. Each intersection with a fixed four-plane is one of (17), and

$$
Y+(U\oplus A)=Y+(U\oplus B)=Y+(U\oplus C)=Y+H.
$$

The common cokernel $E/(Y+H)$ is one dimensional. The three divisor differentials evaluate a tangent map $Y\to E/Y$ on the three independent witness lines (17), followed by projection to that common cokernel. They are therefore independent. The triple, and hence $M_k$ at this point outside $R_k$, is smooth of codimension three.

Since $W$ is irreducible, this proves regularity at its generic point. The main component is already normal on (15), so it now satisfies $R_1$ everywhere in codimension one. Its Cohen–Macaulay property then proves normality for every $k\geq4$, with $k=3$ supplied by the preceding theorem.

## Scope

The result covers every triple of four-space incidences in $\operatorname{Gr}(k,k+4)$, $k\geq3$, having the exact common-core and total-span-seven conditions stated above. The special linear section (5) and its three nodes are part of the rank-three proof, rather than an assumed generic linear-section theorem.

The contact argument is also why normality of the open vector-bundle locus alone is insufficient: its complement in the main component contains an eight-dimensional divisor. The determinant and residual local equation verify regularity along that divisor directly.

Applications to higher-corank positive images still require identifying the actual complex image component and its closed positive region. No general higher-corank positive-geometry transfer is inferred from this normality theorem.
