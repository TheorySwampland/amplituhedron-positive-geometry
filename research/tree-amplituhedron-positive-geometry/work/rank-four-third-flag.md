# Third boundary with a nested target flag

Research date: 2026-11-15. Status: complete target identification and normality derivation, independent review pending. The rank-four third-boundary model with window

$$
[3,7,4,8,10,11,9,15,14]
$$

has a normal, rationally singular twelve-dimensional image for every positive $9\times8$ external matrix. Its image is an irreducible hyperplane section of a thirteen-dimensional flag Schubert variety and, in an explicit auxiliary target basis, is itself a positroid variety. This covers its four retained complex-source representatives without a new elimination calculation.

## Source and target condition

The [retained third-level model](rank-four/separated-third-model.json) has exact source rank presentation

$$
\Pi=\{V\in\operatorname{Gr}(4,9):
r_{34}\leq1,\quad r_{789}\leq2,\quad
r_{1234}\leq2,\quad r_{123459}\leq3\}.
\tag{1}
$$

It has 84 bases and source/image dimension twelve. Let the external map have full-support one-dimensional kernel, so every eight external rows are independent. Set

$$
B=L_{56789},\qquad S=L_{678},\qquad F=L_{1256}.
$$

Then $S\subset B$, with dimensions $3,5$, and $\dim F=4$. Moreover,

$$
B\cap F=L_{56},\qquad S\cap F=L_6,
\qquad\dim(B+F)=7.
\tag{2}
$$

The source bounds imply

$$
\dim(Y\cap B)\geq2,\qquad Y\cap S\ne0,
\qquad Y\cap F\ne0.
\tag{3}
$$

For the first two statements, the complementary source restrictions on $1234$ and $123459$ have rank at most two and three. Their supported source subspaces lie respectively in $E_{56789}$ and $E_{678}$, where the external map is injective. For the last statement use

$$
r_{34789}\leq r_{34}+r_{789}\leq3,
$$

which gives a nonzero supported source vector on $1256$.

Define the target schemes

$$
W=\{Y\in\operatorname{Gr}(4,8):
\dim(Y\cap B)\geq2,\quad Y\cap S\ne0\},
\qquad X=W\cap D_F.
\tag{4}
$$

The two conditions defining W have total codimension three, not four. They belong to the single nested flag $S^3\subset B^5$, and W is the Schubert variety of class $\sigma_{21}$.

## Flag dimension and Cartier section

Resolve W by choosing

$$
\ell\subset S,\quad\dim\ell=1,
\qquad T\subset B,\quad\dim T=2,\quad\ell\subset T,
\qquad Y\supset T,\quad\dim Y=4.
$$

The base of pairs $(\ell,T)$ is smooth and irreducible of dimension

$$
2+3=5,
$$

and the final fiber is $\operatorname{Gr}(2,E/T)\cong\operatorname{Gr}(2,6)$, of dimension eight. The generic Y has unique $T=Y\cap B$ and $\ell=Y\cap S$, so W is irreducible of dimension thirteen. As a Schubert variety it is normal and Cohen–Macaulay.

The divisor $D_F$ does not contain W. For an explicit witness use the auxiliary basis in the next section and take

$$
Y=\langle e_1,e_2,e_8,e_3+e_6\rangle.
$$

It meets B in $\langle e_1,e_2\rangle$, meets S in $\langle e_2\rangle$, and misses F. Hence $X=W\cap D_F$ is a Cartier section of W, Cohen–Macaulay and pure of dimension twelve.

It is also irreducible. On the five-dimensional flag base, first restrict to $T\cap F=0$. The induced condition on $Y/T\in\operatorname{Gr}(2,E/T)$ is a single Schubert divisor for the four-space $(F+T)/T$, hence an irreducible seven-dimensional fiber. The general part of the lifted section is therefore irreducible of dimension twelve.

The exceptional flag-base locus is $T\cap R\ne0$, where $R=B\cap F$ has dimension two and $R\cap S=L_6$ is a line. If $\ell\ne L_6$, choose $\ell\in\mathbb P(S)$ and then $r\in\mathbb P(R)$; necessarily $T=\ell+r$, giving dimension at most three. If $\ell=L_6$, every T containing that line is allowed, again giving dimension three. Above this exceptional base the divisor condition is automatic and the fiber has dimension eight. Its total dimension is at most eleven, so it cannot contain a component of the Cartier divisor in the smooth thirteen-dimensional flag resolution. The lifted section, and its image X, are consequently irreducible.

The general fiber Schubert divisor is generically smooth, and the flag resolution is an isomorphism on the open set where $\dim(Y\cap B)=2$ and $\dim(Y\cap S)=1$. This open set meets the general lifted section: choose its extra F-witness outside B and the remaining vector generically. Thus X is generically reduced. Its Cohen–Macaulay property rules out embedded associated primes, so X is reduced everywhere.

## Auxiliary target positroid

Choose the independent external rows in the target order

$$
(e_1,e_2,e_3,e_4,e_5,e_6,e_7,e_8)
=(Z_9,Z_7,Z_8,Z_6,Z_5,Z_1,Z_2,Z_3).
\tag{5}
$$

Then

$$
B=\langle e_1,\ldots,e_5\rangle,\qquad
S=\langle e_2,e_3,e_4\rangle,\qquad
F=\langle e_4,e_5,e_6,e_7\rangle.
$$

All three subspaces are coordinate intervals in this one order. On a four-row target frame, (4) is exactly the cyclic-interval column-rank locus

$$
\operatorname{rank}Y_{678}\leq2,\qquad
\operatorname{rank}Y_{15678}\leq3,\qquad
\operatorname{rank}Y_{1238}\leq3.
\tag{6}
$$

The last two supports wrap cyclically. A closed locus of cyclic-interval rank conditions is a finite union of positroid strata. Since X has just been proved irreducible and reduced, it is one positroid variety in this auxiliary target coordinate system. The standard positroid theorem therefore gives normality, Cohen–Macaulayness, rationality, and rational singularities; see [Knutson–Lam–Speyer, *Positroid varieties: juggling and geometry*](https://arxiv.org/html/1111.3660v1).

This is a statement about the complex target variety. The auxiliary basis need not preserve the actual positive image region or its orientation.

As a class check independent of any source catalog recomputation, the Cartier section has

$$
[X]=\sigma_1\sigma_{21}
=\sigma_{31}+\sigma_{22}+\sigma_{211}.
$$

Thus its class is also multiplicity-free, consistent with the geometric identification.

## Equality with the source image

The dimension in (1) can be seen directly on its generic source locus. Choose a three-plane $R_3\subset\mathbb C^4$, a two-plane $R_2\subset R_3$, and a line $G\subset R_2$. These represent respectively the spans of $123459$, $1234$, and $34$. Their dimensions of choice are $3+2+1$. Choose columns $1,2$ in $R_2$ (four parameters), columns $3,4$ in G (two), and columns $5,9$ in $R_3$ (six). Choose the two-plane spanned by $789$ through the nonzero column 9 (two parameters), choose columns $7,8$ in it (four), and choose column 6 freely (four). The total frame dimension is

$$
3+2+1+4+2+6+2+4+4=28.
$$

The indicated span flags are recovered on the generic rank locus. Quotienting by $\operatorname{GL}_4$ therefore gives source dimension twelve, agreeing with the retained positroid data.

Generically, the line G and the plane spanned by $789$ intersect trivially: that plane meets $R_3$ only in the column-9 line, which is outside $R_2$ on a nonempty open set. The corank-one fiber direction must lie in both G and the $789$ span, so it is zero. The affine linear-fiber theorem makes the projection birational, and its image has dimension twelve.

By (3), this irreducible image closure lies in X. The two irreducible varieties have the same dimension, so they are equal. Normality and rational singularities of X therefore prove the corresponding assertions for the actual source image for every full-support kernel, including every positive external matrix.

The four source members of this retained complex class are related by the verified coordinate permutations in [separated-third-model.json](rank-four/separated-third-model.json). Such permutations and full-support kernel transport preserve complex image isomorphism, so all four inherit this normality result. No source catalog was rerun, and no closed positive-geometry theorem is inferred solely from the auxiliary positroid model.
