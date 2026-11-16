# Six-span triangle component

Date: 2026-11-15. Status: complete uniform component and normality derivation, independent review pending. For every $k\geq3$, three four-spaces spanning a six-space, with pairwise two-dimensional intersections and zero triple intersection, cut out exactly two reduced components in $\operatorname{Gr}(k,k+4)$. Both components are normal; the main component is Cohen–Macaulay by linkage and satisfies $R_1$ by the contact calculation below.

This is a theorem about complex ambient components. It does not by itself identify the regularized closed positive boundary, or exclude additional lower-dimensional positive pieces on the other component.

## Configuration

Let $E$ have dimension $k+4$, and let $S\subset E$ have dimension six. Write

$$
S=P_1\oplus P_2\oplus P_3,\qquad\dim P_i=2,
\qquad F_i=\bigoplus_{j\ne i}P_j.
\tag{1}
$$

Every triple of four-spaces in $S$ with pairwise intersection dimension two and zero triple intersection has this form: take the $P_i$ to be its three pairwise intersections. Their sums inside each four-space are direct, and the three two-planes sum directly to $S$.

In $G=\operatorname{Gr}(k,E)$, define the Cartier divisors

$$
D_i=\{Y:Y\cap F_i\ne0\},\qquad
Z=D_1\cap D_2\cap D_3
\tag{2}
$$

with their determinant scheme structures. Since $\dim G=4k$, the two components will have dimension $4k-3$. They are

$$
R=\{Y:\dim(Y\cap S)\geq3\},
\qquad M=\overline{Z\setminus R}.
\tag{3}
$$

## Main open component

Every $Y\in G$ meets $S$ in dimension at least two. On the open set where that dimension is exactly two, put $V=Y\cap S$. Choosing a splitting of $E\to E/S$ identifies the open set with the rank-$4(k-2)$ vector bundle

$$
\operatorname{Hom}(E/S,S/\mathcal V)
\longrightarrow\operatorname{Gr}(2,S).
\tag{4}
$$

The three determinant equations pull back from $V\cap F_i\ne0$, equivalently

$$
\Pi=\{V\in\operatorname{Gr}(2,S):
\operatorname{rank}(V|_{P_i})\leq1\text{ for }i=1,2,3\}.
\tag{5}
$$

This is scheme-theoretic: the projection of $Y$ to $E/S$ is surjective, so the determinant of $Y\to E/F_i$ reduces, up to a trivialization unit, to the determinant of $V\to S/F_i=P_i$.

On a two-row frame, (5) is the product of three disjoint $2\times2$ determinant equations. Its affine scheme is a product of three rank-one determinantal cones. The full-row-rank open subset is irreducible and normal, of dimension nine; dividing by $\operatorname{GL}_2$ gives a normal five-dimensional variety $\Pi$. It is generically smooth, since three nonzero rank-one blocks give three independent determinant differentials.

Thus $Z\setminus R$ is an irreducible normal vector bundle over $\Pi$, of dimension

$$
5+4(k-2)=4k-3.
\tag{6}
$$

This proves the dimension and irreducibility of $M$, generic reducedness along $M$, and $R_1$ for $M$ away from $R$.

## Schubert component and multiplicity

The locus $R$ is the first rank drop of the tautological map $Y\to E/S$, whose source and target dimensions are $k$ and $k-2$. It is an irreducible normal Cohen–Macaulay Schubert variety of codimension

$$
(k-(k-3))((k-2)-(k-3))=3.
$$

Every point of $R$ belongs to all three divisors, since a three-plane in the six-space $S$ meets each $F_i$ of dimension four. Equations (3) and (6) therefore account for every point of $Z$ and give exactly two distinct components, both of dimension $4k-3$.

At a point with $T=Y\cap S$ of dimension three, the normal space to $R$ is

$$
\operatorname{Hom}(T,\operatorname{coker}(Y\to E/S)),
\tag{7}
$$

of dimension three. Suppose each restriction $T\to P_i$ has rank two. The line

$$
K_i=T\cap F_i=\ker(T\to P_i)
\tag{8}
$$

is the kernel of the corank-one map defining $D_i$. All three determinant differentials evaluate (7) on $K_i$, with values in the same one-dimensional cokernel. Consequently their independence is equivalent to independence of the three lines $K_i$ in $T$.

An explicit independent example uses a three-row frame for $T$ whose successive two-column blocks are

$$
(e_1,e_2),\qquad(e_1,e_3),\qquad(e_2,e_3).
$$

The kernel lines in the row-coordinate space are $e_3,e_2,e_1$. Extend $T$ to $Y$ by choosing $k-3$ directions outside $S$; this is possible since $\dim(E/S)=k-2$. At this point the three divisor gradients are independent. The triple is therefore smooth of codimension three at one point of $R$, proving generic multiplicity one of that component.

## Complete intersection and linkage

The ideal of $Z$ has three generators and height three in the regular Grassmannian. Hence $Z$ is a local complete intersection, and is Cohen–Macaulay and Gorenstein. It is generically reduced along both components, and has no embedded associated primes, so it is reduced. Thus

$$
\mathcal I_Z=\mathcal I_R\cap\mathcal I_M,
\qquad(\mathcal I_Z:\mathcal I_R)=\mathcal I_M.
\tag{9}
$$

The Cohen–Macaulay Schubert component $R$ is geometrically linked to $M$ by $Z$. The [local residual-depth argument](rank-four-crossing-linkage.md#residual-depth) consequently proves that $M$ is Cohen–Macaulay. It remains to establish $R_1$ along its contact with $R$.

## Contact quadric

On the good open subset of $R$ specified by

$$
\dim(Y\cap S)=3,\qquad
\dim(T\cap F_i)=1\quad(i=1,2,3),
\tag{10}
$$

the three lines in (8) are nonzero. They cannot all coincide, since $F_1\cap F_2\cap F_3=0$. The determinant of these three kernel vectors therefore vanishes precisely when their span is a two-plane.

This is the upper shadow of (5):

$$
\mathcal H=
\{T\in\operatorname{Gr}(3,S):
\text{some }V\in\Pi\text{ is contained in }T\}.
\tag{11}
$$

On the rank-open set in (10), the witness is uniquely recovered as $V=K_1+K_2+K_3$. Conversely, any $V\in\Pi$ contained in such a $T$ contains each kernel line $K_i$. Hence this open part of $\mathcal H$, with its reduced structure, is isomorphic to an open subset of the $\mathbb P^3$-bundle

$$
\{(V,T):V\in\Pi,\ V\subset T,\ \dim T=3\}
\longrightarrow\Pi.
\tag{12}
$$

It is irreducible of dimension eight. Its full closure $\mathcal H$ is normal by the universal-shadow part of the [disjoint-block theorem](separated-descendant-normality.md#frame-and-kernel-descent). Only irreducibility and generic simple vanishing will be needed for the residual regularity argument.

There is also an explicit quadratic equation. Number a basis of $S$ so that $P_1=12$, $P_2=34$, $P_3=56$. If the six columns of a three-row frame for $T$ are $c_1,\ldots,c_6$, the kernel generators may be taken as $c_1\times c_2,c_3\times c_4,c_5\times c_6$. Their determinant is

$$
\delta
=p_{125}p_{346}-p_{126}p_{345}.
\tag{13}
$$

The vector identity follows by expanding the cross product of the last two kernel vectors. If a block has rank at most one, its kernel constraint on $V\subset T$ is automatic; the remaining at most two kernel lines always fit in a two-plane. Thus (11) agrees set-theoretically with (13) at the rank-degenerate points too.

The determinant has generic order one. Use

$$
T(t)=\operatorname{rowspan}
\begin{pmatrix}
1&0&1&0&1&0\\
0&1&0&0&t&1\\
0&0&0&1&0&1
\end{pmatrix}.
\tag{14}
$$

All three blocks have rank two for every $t$. In this row basis, the kernel vectors are

$$
K_1=(0,0,1),\qquad K_2=(0,1,0),\qquad
K_3=(-t,1,-1),
$$

whose determinant is $t$. Hence (13) is generically reduced along its single irreducible hypersurface. Since it is a hypersurface in the smooth Grassmannian, it has no embedded components and defines the reduced shadow quadric.

## Residual regularity along the contact

The good open subset of $R$ is smooth. Over $T\in\operatorname{Gr}(3,S)$ its remaining parameters are a $(k-3)$-plane in $E/S$, of dimension $k-3$, and a graph map into $S/T$, of dimension $3(k-3)$. Thus the inverse image of the contact quadric has dimension

$$
8+4(k-3)=4k-4.
\tag{15}
$$

It is the unique irreducible divisorial contact on this good locus.

In the completed regular local ring, choose normal coordinates $x_1,x_2,x_3$ for $R$, and write the three divisor equations as $F_i=\sum_j a_{ij}(s,x)x_j$. On the contact quadric, the normal coefficient matrix has rank exactly two by (8)–(10). An invertible $2\times2$ block lets us eliminate $F_1,F_2$ and write

$$
F_3=x_3g(s,x_3),\qquad
g(s,0)=\text{unit}\cdot\delta(s).
\tag{16}
$$

This is the Schur-complement calculation for the normal coefficient matrix. By the residual colon ideal (9), the main component is locally $F_1=F_2=g=0$. The simple determinant in (14) proves that $\delta$ has a nonzero derivative at the generic point of the contact. Equation (16) then makes its completed local ring regular. Regularity of the local ring follows as well.

Where the determinant is nonzero, the triple ideal equals the ideal of $R$, so there is no main component. Where it vanishes on the good locus, (16) places the point in $M$. This identifies the actual divisorial contact rather than merely a possible discriminant locus.

## Excluded stratum and normality

There are only two kinds of points of $R$ outside (10).

First, $\dim(Y\cap S)\geq4$ is the second rank drop of $Y\to E/S$. When nonempty, it has ambient codimension

$$
(k-(k-4))((k-2)-(k-4))=8.
$$

For $k=3$ this locus is empty. It has codimension at least five in $M$.

Second, on the exact-three-intersection stratum, a condition $\dim(T\cap F_i)\geq2$ is the rank-at-most-one condition on the $3\times2$ block $T\to P_i$. It has codimension two in $\operatorname{Gr}(3,6)$, and therefore codimension two in $R$. Its dimension is at most $4k-5$, so it cannot contain a codimension-one point of $M$.

Away from $R$, the main component is normal by (4)–(6). Along its unique good divisorial contact it is generically regular by (16), while the excluded subsets have codimension at least two in $M$. Hence $M$ satisfies $R_1$. Its Cohen–Macaulay property from linkage gives $S_2$, so Serre's criterion proves its normality. The other component $R$ is already normal Schubert.

## Scope for physical divisors

For positive external data, any six distinct external rows are independent. A triangle of physical four-label supports whose union has six labels and whose pairwise intersections have two labels therefore has the exact configuration (1), provided the triple intersection is empty. The theorem applies for every such positive external matrix and every $k\geq3$.

The statement concerns both irreducible complex components and the reduced triple-intersection scheme. To use it in positive-geometry recursion, one must still identify which component carries a particular full-dimensional image and what its regularized closed positive subset is. Normality does not promote a smaller positive piece on the other component to an actual boundary, nor does it supply missing source-to-image residue data.
