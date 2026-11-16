# Contact of the common core component

Research date: 2026-11-15. Status: complete contact-scheme and source-image derivation, independent review pending. In the eight-span common-two-plane triple, the scheme-theoretic intersection of the Schubert component and the main component is an integral Cohen–Macaulay twelvefold. It is exactly the twelve-dimensional positroid image identified below; the established corank-one image $R_1$ theorem then proves its normality.

The Cohen–Macaulay and reducedness conclusions are proved for the entire component intersection, including its degenerate strata. No Gorenstein or rational-singularity conclusion is asserted here.

## Established triple and contact scheme

Let

$$
E=U\oplus A\oplus B\oplus C,
\qquad \dim U=\dim A=\dim B=\dim C=2,
$$

and put $G=\operatorname{Gr}(4,E)$. For $P=A,B,C$, let $D_P$ be the divisor of four-planes meeting $U\oplus P$. The [common-core linkage theorem](rank-four-crossing-linkage.md) establishes a reduced complete intersection

$$
Z=D_A\cap D_B\cap D_C=R\cup M,
$$

with exactly two thirteen-dimensional components,

$$
R=\{Y:Y\cap U\ne0\},\qquad
M=\overline{Z\setminus R}.
$$

Both $R$ and $M$ are Cohen–Macaulay. Define the contact scheme by the sum of their ideals:

$$
\mathcal C=R\cap M,
\qquad \mathcal I_{\mathcal C}=\mathcal I_R+\mathcal I_M.
$$

The reduced union gives the exact sequence

$$
0\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_R\oplus\mathcal O_M
\longrightarrow\mathcal O_{\mathcal C}\longrightarrow0.
\tag{1}
$$

At a contact point, let $d$ be the common local dimension of the two components and their union. The first two nonzero terms of (1) have depth $d$. The depth lemma gives

$$
\operatorname{depth}\mathcal O_{\mathcal C}\geq d-1.
$$

Since $R,M$ are distinct irreducible components, the contact has local dimension at most $d-1$. Thus equality holds, and $\mathcal C$ is Cohen–Macaulay and pure of global dimension twelve. In particular, it has no embedded component. This depth statement alone does not yet establish its irreducibility or generic reducedness.

## Contact on the rank-one Schubert stratum

Write $F=A\oplus B\oplus C$, of dimension six. Suppose $Y\cap U=L$ is a line. Projection to $F$ then gives a three-plane $T$, and the remaining data are a map

$$
T\longrightarrow U/L.
$$

Thus this stratum of $R$ is a rank-three vector bundle over $\mathbb P(U)\times\operatorname{Gr}(3,F)$. Restrict further to the open locus where $T$ meets none of $A,B,C$.

Let $N=T^\perp\subset F^*$, of dimension three. Each restriction $N\to P^*$ for $P=A,B,C$ is surjective, with kernel line $\ell_P$. These lines describe the three divisor gradients in the three-dimensional conormal direction to $R$, up to nonzero factors. Therefore

$$
Y\in\mathcal C
\quad\Longleftrightarrow\quad
\det(\ell_A,\ell_B,\ell_C)=0
\tag{2}
$$

on this open locus, as an equality of underlying sets. Indeed, outside $M$ the reduced union $Z$ is locally just the smooth $R$, so the three gradients are independent. At a point of $R\cap M$, the reduced union has two local components and is singular, so those gradients are dependent.

The three lines cannot all coincide: a common nonzero covector would vanish on $A+B+C=F$. Hence (2) means that they span a unique two-plane

$$
H=\ell_A+\ell_B+\ell_C\subset N.
$$

Its restrictions to the three two-dimensional blocks have rank one. Let

$$
\mathcal B=\{H\in\operatorname{Gr}(2,F^*):
\operatorname{rank}(H|_A),\operatorname{rank}(H|_B),
\operatorname{rank}(H|_C)\leq1\}.
$$

This is the integral five-dimensional three-parallel-pair base of [the triple linkage calculation](rank-four-crossing-linkage.md#complement-of-the-schubert-component). Restrict to its open part $\mathcal B^\circ$ where all three block ranks are one. For a fixed $H$ there, three-planes $N\supset H$ are parametrized by

$$
\mathbb P(F^*/H)\cong\mathbb P^3.
$$

Requiring $N\to P^*$ to have rank two excludes one hyperplane for each block $P$, so leaves a nonempty open subset of that projective space. Conversely, these choices recover precisely the $N$ in (2): their three kernel lines lie in $H$ and span it. Thus the good contact base is an open subset of a $\mathbb P^3$-bundle over $\mathcal B^\circ$, and is irreducible of dimension eight. Adding the choice of $L$ and the lift map gives an irreducible twelve-dimensional good contact locus.

## Degenerate stratum cannot add a component

The excluded locus of three-planes $T$ meeting one fixed two-plane $P\subset F$ has dimension seven. One may choose a line in $P$, then a three-plane containing it, giving the bound

$$
1+\dim\operatorname{Gr}(2,5)=7.
$$

Adding $L\in\mathbb P(U)$ and the three-dimensional lift space gives dimension at most eleven in $R$. Taking the union over the three blocks does not increase this bound. The other excluded stratum, $Y\supset U$, has dimension $\dim\operatorname{Gr}(2,F)=8$.

Since $\mathcal C$ is pure twelve-dimensional by (1), none of its components can be contained in these excluded loci. Every component therefore meets the irreducible good contact locus. It follows that the entire support of $\mathcal C$ is irreducible.

## Generic reducedness

At a good contact point, the conormal matrix in (2) has rank exactly two. Locally, two of the triple equations eliminate two normal coordinates to $R$. In the resulting smooth fourteen-dimensional local space, let $w$ be the remaining equation of $R$. The third equation factors as

$$
w\,g=0.
$$

The reduced union identifies $g=0$ with the local residual component. On $R$, $g|_{w=0}$ agrees up to a unit with the determinant in (2), by the Schur-complement formula for the conormal matrix. Therefore a simple zero of that determinant produces a reduced smooth contact point.

Such a point is explicit. In a row frame for $N(t)\subset F^*$, use the six columns

$$
A:(e_1,e_2),\qquad
B:(e_1,e_3),\qquad
C:(e_1+t e_2,e_2+e_3).
$$

All three block restrictions have rank two. Their kernel covectors in the frame coordinates can be chosen as

$$
\ell_A=(0,0,1),\qquad
\ell_B=(0,1,0),\qquad
\ell_C=(-t,1,-1).
$$

The determinant is exactly $t$. At $t=0$, take any $L\subset U$ and, for example, the zero lift map. This is a good contact point at which the contact determinant vanishes simply. The irreducible contact support is consequently generically reduced. Since its scheme is Cohen–Macaulay and has no embedded associated primes, $\mathcal C$ is reduced everywhere. Thus it is integral and Cohen–Macaulay.

## Identify the twelve-dimensional image

For the rank-four external configuration, choose the common core and three complement blocks as

$$
U=L_{56},\qquad A=L_{12},\qquad B=L_{34},\qquad C=L_{78}.
$$

Every eight external rows are independent when the corank-one kernel has full support, so this is the required direct decomposition. The triple is model 4 of [rank-four-triple-image.md](rank-four-triple-image.md#model-4-common-two-plane), with components $R_{56}$ and $M_4$.

The contact source is

$$
\Pi_{\mathcal C}=
\{V\in\operatorname{Gr}(4,9):
r_{34}\leq1,\quad r_{129}\leq2,\quad r_{789}\leq2,
\quad r_{1234789}\leq3\}.
\tag{3}
$$

The [third-boundary source record](rank-four-third-boundary.md#contact-of-the-two-components-of-a-triple-intersection) gives its bounded affine permutation

$$
[6,7,4,8,10,14,9,12,11],
$$

with 76 bases and source/image dimension twelve. This source is a descendant of the established thirteen-dimensional $M_4$ source: its last bound implies $r_{12789}\leq3$, and the other three bounds are unchanged. Its image closure $X$ therefore lies in $M_4$.

The last rank bound in (3) also gives a nonzero source vector supported on $56$. Such a vector cannot be the full-support external kernel, so it projects to a nonzero vector of $Y\cap L_{56}$. Hence $X\subset R_{56}$ and

$$
X\subset\mathcal C=R_{56}\cap M_4.
$$

Both sides are irreducible and twelve-dimensional, and the contact scheme has just been proved reduced. Therefore $X=\mathcal C$ as reduced projective varieties. The [global corank-one image theorem](corank-one-normality-route.md#projective-fiber-and-global-rank-bound) supplies $R_1$ for $X$. The contact depth argument supplies $S_2$, indeed Cohen–Macaulayness. Serre's criterion proves that this twelve-dimensional contact image is normal for every full-support kernel, including every positive $9\times8$ external matrix.

This final regularity-in-codimension-one step uses the actual positroid image identification. It is not an independent intrinsic singular-locus estimate for the contact scheme. Its full positive boundary recursion and canonical residues are separate questions.
