# Common two-plane crossing linkage

Date: 2026-11-15. Status: complete component and depth derivation, independent review pending. The first crossing source

$$
\Pi=\{V\in\operatorname{Gr}(4,9):
r_{34}\leq1,\quad r_{567}\leq2,\quad
r_{789}\leq2,\quad r_{56789}\leq3\}
\tag{1}
$$

has a normal thirteen-dimensional image for every positive external matrix, and in fact for every corank-one quotient with full-support kernel. The proof identifies its image as the residual component of three Cartier divisors, links that component to a Cohen–Macaulay Schubert variety, and applies the established $R_1$ theorem for corank-one positroid images.

The new conclusion is normality and Cohen–Macaulayness. Rational singularities and the full recursive positive geometry of this crossing boundary are not consequences claimed here.

## Common-core configuration

Let

$$
E=U\oplus A\oplus B\oplus C,
\qquad\dim U=\dim A=\dim B=\dim C=2,
$$

and work in $G=\operatorname{Gr}(4,E)$, of dimension sixteen. For $P=A,B,C$, put

$$
D_P=\{Y\in G:Y\cap(U\oplus P)\ne0\}.
$$

Each is the Cartier divisor defined by the determinant of the map from the tautological four-plane to $E/(U\oplus P)$. Consider the scheme-theoretic triple intersection

$$
Z=D_A\cap D_B\cap D_C.
\tag{2}
$$

There are exactly two irreducible components, both of dimension thirteen:

$$
R=\{Y:Y\cap U\ne0\},
\qquad
M=\overline{Z\setminus R}.
\tag{3}
$$

Moreover, $Z$ is a reduced complete intersection and $M$ is Cohen–Macaulay. The proof of these statements follows before identifying $M$ with (1).

## Complement of the Schubert component

Put $F=A\oplus B\oplus C$, so $E=U\oplus F$. On the open set where $Y\cap U=0$, projection to $F$ identifies $Y$ with a graph

$$
Y=\operatorname{graph}(f),\qquad
T\in\operatorname{Gr}(4,F),\quad f:T\to U.
$$

This open set of $G$ is the total space of the rank-eight vector bundle $\operatorname{Hom}(\mathcal T,U)$ on $\operatorname{Gr}(4,F)$. The divisor conditions are independent of $f$:

$$
Y\cap(U\oplus P)\ne0
\quad\Longleftrightarrow\quad
T\cap P\ne0.
\tag{4}
$$

This is a scheme-theoretic pullback. The defining map $Y\to E/(U\oplus P)$ factors through the isomorphism $Y\to T$ and the map $T\to F/P$, so its determinant differs from the latter determinant only by a unit in a local trivialization.

Dualize $T$ to its annihilator $N=T^\perp\in\operatorname{Gr}(2,F^*)$. Equation (4) becomes

$$
\operatorname{rank}(N|_A)\leq1,\quad
\operatorname{rank}(N|_B)\leq1,\quad
\operatorname{rank}(N|_C)\leq1.
\tag{5}
$$

In a two-row frame, these are the three determinants of disjoint $2\times2$ blocks. Their affine scheme is a product of three rank-one determinantal cones. It is reduced and irreducible, of dimension nine. The total-row-rank-two open subset is nonempty; quotienting by $\operatorname{GL}_2$ gives an irreducible five-dimensional base $Q\subset\operatorname{Gr}(2,6)$.

The base is generically smooth: take three nonzero rank-one blocks, with at least two distinct column directions. The gradient of each determinant is nonzero and uses only its own block, so the three gradients are independent. Consequently

$$
Z\setminus R\text{ is irreducible of dimension }5+8=13
\tag{6}
$$

and is generically reduced. This proves irreducibility and the dimension of $M$, without a witness-counting assumption at degenerate points.

## The Schubert component

The variety $R$ is the image of the flag incidence choosing a line $L\subset U$ and then a four-plane $Y\supset L$. The incidence is irreducible, of dimension

$$
\dim\mathbb P(U)+\dim\operatorname{Gr}(3,E/L)
=1+3(7-3)=13.
$$

A general point of $R$ has $Y\cap U=L$, so the incidence is generically one-to-one and $\dim R=13$. Its smaller stratum $Y\supset U$ has dimension $\dim\operatorname{Gr}(2,E/U)=8$.

Every point of $R$ belongs to all three divisors. Since every point outside $R$ was accounted for in (6), the set underlying $Z$ is precisely $R\cup M$. These irreducible closed sets are distinct and have the same dimension, so neither contains the other. There are no additional components.

The Schubert variety $R$ is Cohen–Macaulay. Equivalently, on the row-frame space it is the condition that the projection of a four-plane frame to $E/U$ has rank at most three. That is the ordinary maximal-minor determinantal variety for a $6\times4$ matrix, with an additional free $2\times4$ block. Its Cohen–Macaulay property descends through the frame bundle.

## Multiplicity along the Schubert component

It remains to prove that the three equations vanish to total multiplicity one along $R$; component counting alone would not give a reduced complete intersection.

Choose bases $u_0,u_1$ of $U$, $a_1,a_2$ of $A$, $b_1,b_2$ of $B$, and $c_1,c_2$ of $C$, and set

$$
Y_0=\operatorname{span}
\{u_0,\ a_1+b_1,\ b_2+c_1,\ c_2+a_2\}.
\tag{7}
$$

For each $P=A,B,C$, the intersection $Y_0\cap(U\oplus P)$ is exactly $\mathbb C u_0$. Thus each $D_P$ is smooth at $Y_0$. The differential of its determinant, on $\operatorname{Hom}(Y_0,E/Y_0)$, evaluates the deformation of $u_0$ against a generator of

$$
\operatorname{Ann}(Y_0+U+P).
\tag{8}
$$

The three generators can be taken as

$$
\ell_A=b_2^*-c_1^*,\qquad
\ell_B=c_2^*-a_2^*,\qquad
\ell_C=a_1^*-b_1^*.
\tag{9}
$$

They are linearly independent. Consequently the differentials of the three local equations of (2) are independent at $Y_0$. The triple intersection is smooth of codimension three at this point, so the component $R$ has multiplicity one. The [local crossing calculation](rank-four-crossing-local.md) gives the corresponding graph chart and normal coordinates explicitly.

## Reduced complete intersection

The ambient Grassmannian is regular, and the ideal of $Z$ is generated locally by three equations. Its two components both have codimension three. Hence these equations form a regular sequence at every point of $Z$; $Z$ is a local complete intersection, so it is Cohen–Macaulay and Gorenstein.

Equation (6) gives generic reducedness along $M$, and (7)–(9) give generic reducedness along $R$. A Cohen–Macaulay scheme has no embedded associated primes. Generic reducedness along all its components therefore implies that $Z$ is reduced. In particular, as ideal sheaves in $G$,

$$
\mathcal I_Z=\mathcal I_R\cap\mathcal I_M,
\qquad
(\mathcal I_Z:\mathcal I_R)=\mathcal I_M,
\qquad
(\mathcal I_Z:\mathcal I_M)=\mathcal I_R.
\tag{10}
$$

The colon equalities follow locally from the intersection of the two distinct component primes. Thus $R$ and $M$ are geometrically linked by the complete intersection $Z$.

## Residual depth

Complete-intersection linkage preserves the Cohen–Macaulay property. This is the local liaison principle of [Peskine–Szpiro, *Liaison des variétés algébriques I*](https://doi.org/10.1007/BF01425554). Here is the local argument needed in this specific situation.

At a point of $R\cap M$, let $B=\mathcal O_{Z,p}$, a Gorenstein local ring, and let $I\subset B$ be the ideal of $R$. The quotient $B/I=\mathcal O_{R,p}$ is a maximal Cohen–Macaulay $B$-module, since $R$ is Cohen–Macaulay and has the same local dimension as $Z$. The exact sequence

$$
0\longrightarrow I\longrightarrow B\longrightarrow B/I
\longrightarrow0
$$

and the depth lemma show that $I$ is maximal Cohen–Macaulay as well. Gorenstein duality for such modules gives

$$
\operatorname{Ext}^1_B(B/I,B)=0,
\qquad\operatorname{Hom}_B(I,B)
\text{ maximal Cohen–Macaulay}.
$$

Dualizing the sequence consequently gives

$$
B/\operatorname{Ann}_B(I)
\simeq\operatorname{Hom}_B(I,B).
\tag{11}
$$

By (10), the left side is $\mathcal O_{M,p}$. Thus $M$ is Cohen–Macaulay at the intersection with $R$. Away from $R$, its local ring equals that of the complete intersection $Z$, so it is Cohen–Macaulay there too. This proves the global residual-depth assertion.

This argument uses the full component and multiplicity analysis: the Cohen–Macaulayness of a triple intersection by itself would not imply the same property for an arbitrary component.

## Identify the positroid image

Let the external map $\mathbb C^9\to E$ have full-support kernel $K=\mathbb C(\kappa_1,\ldots,\kappa_9)$. Every eight external rows are linearly independent. In particular the rows with indices $1,2,3,4,5,6,8,9$ give the decomposition

$$
U=L_{12},\qquad A=L_{34},\qquad
B=L_{56},\qquad C=L_{89}.
$$

Then (2) is exactly

$$
D_{1234}\cap D_{1256}\cap D_{1289}.
\tag{12}
$$

The source (1) implies the three complementary rank bounds

$$
r_{56789}\leq3,\qquad
r_{34789}\leq r_{34}+r_{789}\leq3,\qquad
r_{34567}\leq r_{34}+r_{567}\leq3.
$$

Thus its source four-plane contains a nonzero vector supported respectively on $1234$, $1256$, and $1289$. Projection sends each such vector to a nonzero vector, since a full-support kernel cannot be supported on four labels. The image closure $X$ of (1) therefore lies in (12).

The established [source calculation](rank-four-separated-boundary.md#a-first-unsupported-configuration) gives $\dim\Pi=\dim X=13$ and birationality. To choose the correct component of (12), it suffices to show that a generic image does not meet $L_{12}$.

At a generic source point, write $C_4=tC_3$ with $C_3\ne0$ and $t\ne\kappa_4/\kappa_3$. Also, the line spanned by $C_3$ is independent of the generic three-plane spanned by $C_{56789}$, so together those columns span $\mathbb C^4$. These are nonempty open conditions on the exact source (1).

If a source row combination projects into $L_{12}$, then for some row covector $v$ and scalar $s$,

$$
vC_i=s\kappa_i\qquad (i\notin\{1,2\}).
\tag{13}
$$

The equations at $3,4$ and the inequality on $t$ force $s=0$. The remaining columns in (13) span $\mathbb C^4$, so $v=0$. Thus the image has zero intersection with $L_{12}$. It follows that $X$ is the component $M$, rather than $R$.

For an explicit nonempty source configuration behind this argument, choose $C_3=e_4$, $C_4=t e_4$, and choose $C_5,C_6,C_7$ in the $e_1,e_2$ plane with $C_7\ne0$. Choose $C_8,C_9$ in the plane spanned by $C_7,e_3$, spanning that plane. Their union spans $e_1,e_2,e_3$. The columns $C_1,C_2$ are free. This realizes all required generic span conditions while retaining (1).

The [corank-one image theorem](corank-one-normality-route.md) already proves $R_1$ for the irreducible image of every positroid under a full-support kernel. The identification $X=M$ and the linkage argument give the missing $S_2$, indeed the stronger Cohen–Macaulay property. Serre's criterion therefore proves that $X=M$ is normal.

## Extension to every larger rank

The same common-core triple has normal components in every $\operatorname{Gr}(k,k+4)$ with $k\geq4$. Let $E$ now have dimension $k+4$, and suppose the three fixed four-spaces are still $U\oplus A,U\oplus B,U\oplus C$, with independent two-dimensional summands. Their span

$$
H=U\oplus A\oplus B\oplus C
$$

has dimension eight. On the open set $\dim(Y\cap H)=4$, put $T=Y\cap H$. Choosing a splitting of $E\to E/H$ identifies this open set with the total space of

$$
\operatorname{Hom}(E/H,H/\mathcal T)
\longrightarrow\operatorname{Gr}(4,H),
\tag{14}
$$

a vector bundle of rank $4(k-4)$. All three divisor equations are pulled back from the rank-four configuration. Thus over this open set there are exactly two generically reduced components, each of dimension $13+4(k-4)=4k-3$.

For $k>4$, the excluded Schubert locus $\dim(Y\cap H)\geq5$ has codimension five in $\operatorname{Gr}(k,E)$. Indeed, the generic map $Y\to E/H$ has target dimension $k-4$, and this locus is its first rank drop, of expected codimension

$$
(k-(k-5))((k-4)-(k-5))=5.
$$

This is the usual Grassmannian rank condition, so the expected codimension is attained. For $k=4$, the excluded locus is empty. A component of the zero locus of three equations has codimension at most three; hence no component can be contained in the excluded locus.

The entire triple consequently has exactly the closures of the two rank-four components. One is the codimension-three Cohen–Macaulay Schubert variety $R_k=\{Y:Y\cap U\ne0\}$, and the other is a main component $M_k$. As before, codimension three makes the triple a local complete intersection, and generic reducedness makes it reduced. Linking $M_k$ to $R_k$ proves that $M_k$ is Cohen–Macaulay.

The open part of $M_k$ in (14) is a vector bundle over the normal rank-four component $M$. Its complement has dimension at most $4k-5$, hence codimension at least two in $M_k$. Thus $M_k$ satisfies $R_1$. Together with its Cohen–Macaulay property, this proves normality of $M_k$ in every rank $k\geq4$.

No higher-rank source identification is required for this extension: it is a theorem about the two components of the fixed-subspace triple itself. A positroid image of the correct dimension lying generically in the main component therefore inherits its normality after the component identification is proved.

## Scope

The result applies to every configuration of three four-planes $U\oplus A,U\oplus B,U\oplus C$ with a common two-plane $U$ and independent two-dimensional complements. Both components of their triple intersection in $\operatorname{Gr}(k,k+4)$, $k\geq4$, are now known to be normal. The rank-four main component uses its positroid-image identification for $R_1$; the higher-rank extension uses the codimension-five exceptional locus above.

The theorem closes the corresponding one of the [eight rank-four crossing models](rank-four-separated-boundary.md#eight-complex-target-models). Label permutations and full-support kernel transport give the equivalent complex models. Such transport does not identify positive regions or orientations, and complete recursive positive geometry still requires the remaining boundary analysis.
