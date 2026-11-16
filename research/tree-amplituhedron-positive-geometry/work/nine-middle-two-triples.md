# Nine point two-triple image

Research date: 2026-11-15. Status: complete complex-image derivation, independent review pending. Consider the rank-three two-line source with five parallel classes of weights

$$
(p;a,b\mid c,d)=(1;1,3\mid1,3),
$$

and dependent class triples $PAB$ and $PCD$. Its image in $\operatorname{Gr}(3,7)$ is normal, rational, and has no regular reflexive top form for every external matrix whose seven-row minors are all nonzero. For a nonempty Zariski-open subset of external matrices it also has rational singularities, by the shorter universal-shadow argument below. These scopes are distinct: rational singularities are not proved here for every such external matrix.

The image is eight-dimensional and the source projection is birational. This supplies complex geometry and top-form uniqueness; the closed positive-region recursion is separate.

## Dense source and notation

Denote the singleton external vectors by $p,a,c$, and the three-dimensional spans of the heavy blocks by $B,D\subset E=\mathbb C^7$. The source is the closure of the column-scaling orbit of the five class directions

$$
P=e_1,\quad A=e_2,\quad B=e_1+e_2,\quad
C=e_3,\quad D=e_1+e_3.
$$

Its nine nonzero column weights, modulo common scaling, give dimension eight. On the dense torus chart, its target plane has rows

$$
t_p p+b+d,\qquad t_a a+b,\qquad t_c c+d,
\qquad b\in B,\quad d\in D.
\tag{1}
$$

This normalized complex source description is independent of the cyclic order chosen to realize the underlying positroid; signs may be absorbed in nonzero class weights.

## Short generic shadow proof

Use the universal five-plane shadow in $\operatorname{Gr}(5,9)$. In a five-row frame, let $S_J$ be the column span of a block or union of blocks. Impose

$$
\operatorname{rank}S_{BD}\leq4,\qquad
\operatorname{rank}S_{PAB}\leq4,\qquad
\operatorname{rank}S_{PCD}\leq4.
\tag{2}
$$

On the open locus where $S_B,S_D$ each have dimension three and their sum has dimension four, their intersection

$$
\Lambda=S_B\cap S_D
$$

is a unique two-plane. It lies in both four-dimensional flat spans in (2). Quotienting the five-dimensional frame space by $\Lambda$ makes the heavy blocks rank one and the two prescribed flats rank two. On the nonempty further open set where the three singleton classes remain nonzero and there are no additional core dependencies, this is exactly a source witness. Conversely a generic source witness gives (2) and recovers this same $\Lambda$.

The dimension count is explicit. The first condition has codimension two in the $5\times6$ matrix on $BD$. After choosing its generic blocks, the P-column is free. The A-column must lie in the four-space $S_B+S_P$, and the C-column in $S_D+S_P$, giving one further condition each. Thus the frame locus has codimension four in $\operatorname{Mat}_{5\times9}$ and its Grassmannian quotient has dimension

$$
45-4-25=16.
$$

This is also the source incidence dimension $8+\dim\operatorname{Gr}(2,6)=16$, and the generic witness is unique. Hence the irreducible universal shadow is one entire component of the rank locus (2), rather than a smaller subvariety inside that component.

In the auxiliary cyclic block order

$$
P,A,B,D,C,
$$

all three sets in (2) are cyclic intervals. The component is consequently a positroid variety, normal with rational singularities. Applying [generic-shadow-normality.md](generic-shadow-normality.md) gives normality and rational singularities of the actual quotient-image closure for general two-dimensional kernels. This proof does not use transitivity of the diagonal torus on two-dimensional kernels, which would be false.

## Intrinsic target intersection

Assume now that every seven external rows are independent. Define

$$
S=\langle p,a,c\rangle,\qquad F=\langle a,B\rangle,
\qquad G=\langle c,D\rangle.
$$

Then

$$
\dim S=3,\quad\dim F=\dim G=4,\qquad
S\cap F=\langle a\rangle,\quad
S\cap G=\langle c\rangle,\quad F+G=E,
\tag{3}
$$

and $S\cap F\cap G=0$. These statements follow from independence of the relevant sets of at most seven distinct external rows. Put

$$
X_S=\{Y\in\operatorname{Gr}(3,E):Y\cap S\ne0\},
\qquad X=X_S\cap D_F\cap D_G,
\tag{4}
$$

where $D_F,D_G$ are the incidence divisors for the four-spaces $F,G$. The Schubert variety $X_S$ is normal and Cohen–Macaulay of dimension ten.

Formula (1), after replacing its first row by the first row minus the other two, gives three witness vectors in $S,F,G$. Thus the source image lies in (4).

Conversely, on the dense locus where the three intersection lines

$$
q=Y\cap S,\qquad v=Y\cap F,\qquad w=Y\cap G
$$

are unique and independent, normalize $q$ to

$$
q=p-t_a a-t_c c.
$$

When $t_a,t_c$ and the respective A- and C-coefficients of $v,w$ are nonzero, rescale those lines uniquely to

$$
v=t_a a+b,\qquad w=t_c c+d.
$$

Then $q+v+w=p+b+d$, reproducing (1) with $t_p=1$. These are open conditions, and the heavy-block coordinates are nonzero on a further dense open set. This gives a rational inverse to the source projection wherever the three witnesses are recovered. The geometric argument next proves that (4) has just the irreducible eight-dimensional closure of this open locus.

## Incidence lift and its fibers

Resolve the supported-line incidence by

$$
\mathcal E=\{(q,Y):q\in\mathbb P(S),\ q\subset Y\}
\longrightarrow X_S.
$$

It is the smooth ten-dimensional relative Grassmannian $\operatorname{Gr}(2,E/q)$ over $\mathbb P(S)\cong\mathbb P^2$. Let $\widetilde X$ be the scheme cut out in $\mathcal E$ by the pullbacks of $D_F,D_G$.

For $q\notin\{\langle a\rangle,\langle c\rangle\}$, the two quotient four-spaces

$$
(F+q)/q,\qquad (G+q)/q\subset E/q
$$

have intersection dimension two and span the six-dimensional quotient. The fiber is their normal irreducible six-dimensional two-divisor intersection in $\operatorname{Gr}(2,6)$, by [two-divisor-geometry.md](two-divisor-geometry.md). Locally on the base, choose an adapted frame for their rank-two intersection and their complementary quotients. This trivializes the pair of four-space bundles. Hence the family on this base open is locally a product with that fixed normal fiber and is irreducible, normal, and generically smooth of dimension eight.

At $q=\langle a\rangle$, the $D_F$ equation vanishes identically on the fiber, while $D_G$ gives one irreducible Schubert divisor in $\operatorname{Gr}(2,E/a)$, of dimension seven. At $q=\langle c\rangle$ the roles reverse. These two exceptional fibers have dimension seven, so cannot be components of the zero locus of two equations in the smooth tenfold $\mathcal E$. It follows that $\widetilde X$ has one eight-dimensional component, the closure of the general fiber family. Its two equations form a regular sequence; it is Cohen–Macaulay and generically reduced, hence reduced.

## Regularity on the two exceptional divisors

It remains to check regularity at the generic point of each seven-dimensional exceptional fiber. An explicit point suffices because each is irreducible.

Choose an adapted basis

$$
E=\langle \ell,a,b_1,b_2,c,d_1,d_2\rangle,
$$

with

$$
F=\langle\ell,a,b_1,b_2\rangle,\quad
G=\langle\ell,c,d_1,d_2\rangle,\quad
S=\langle a,c,b_1+d_1\rangle.
\tag{5}
$$

Such a basis follows from (3): split the common line $F\cap G$, retain $a,c$, and decompose the third S-vector into its nonzero residual F- and G-parts.

At $q=\langle a\rangle$, choose

$$
Y_a=\langle a,d_2,b_2+c\rangle.
$$

It meets $S,F,G$ respectively in $a,a,d_2$. The $D_G$ equation is smooth in the fixed-q Grassmannian fiber. The $D_F$ differential in the base direction moving $q$ toward $b_1+d_1$ is nonzero: $Y_a+F$ is the hyperplane annihilated by $d_1^*$, and $d_1^*(b_1+d_1)=1$. Thus the two equations have independent differentials. The total space $\widetilde X$ is smooth there, hence generically smooth along this exceptional divisor. Interchanging F and G proves the same statement over $q=\langle c\rangle$.

All other codimension-one points lie over the normal general base open. Hence $\widetilde X$ satisfies $R_1$; together with its complete-intersection Cohen–Macaulay property, this proves normality of $\widetilde X$.

## Image normality and smallness

The incidence projection maps $\widetilde X$ surjectively to the full set (4). Its generic fiber is a point, so this set is irreducible of dimension eight. The two Cartier equations on the Cohen–Macaulay tenfold $X_S$ consequently form a regular sequence. Their intersection is generically reduced, as seen on the unique-line open set above; Cohen–Macaulayness then proves that the scheme (4) is reduced. It is therefore the actual source image closure, and the reconstruction from (1) proves birationality.

The locus in X with $\dim(Y\cap S)\geq2$ has dimension at most four. To see this, choose a two-plane $K\subset S$ and then a three-plane $Y\supset K$.

* If K contains neither a nor c, its parameter space has dimension two. The line $Y/K$ in $E/K$ must lie in the two distinct hyperplanes $(F+K)/K$ and $(G+K)/K$, leaving a projective two-space of choices.
* If K contains exactly one of a,c, it varies in dimension one, and only the other divisor condition remains, leaving a projective three-space.
* If $K=\langle a,c\rangle$, both conditions are automatic, leaving a projective four-space.

Every case has dimension at most four. The three-plane $Y=S$ is the only higher incidence point. Thus the nonisomorphism locus in X has codimension at least four, and its inverse image in $\widetilde X$ has dimension at most five. In particular the incidence map is small.

The normality of $\widetilde X$ gives $R_1$ for X outside this codimension-four locus. The Cohen–Macaulay property of X gives $S_2$. Hence X is normal. This argument applies to every external configuration satisfying seven-row independence, not only to a generic kernel.

## Rationality and top form

The three unique independent witnesses identify a dense open subset of X birationally with an open subset of

$$
\mathbb P(S)\times\mathbb P(F)\times\mathbb P(G)
\cong\mathbb P^2\times\mathbb P^3\times\mathbb P^3.
$$

Therefore X is rational.

Top-form uniqueness can be proved in the same all-data scope without assuming rational singularities. Let $H_Y$ be the pullback of the Plücker hyperplane class and let $H_b$ be the hyperplane class on $\mathbb P(S)$. On $\mathcal E=\operatorname{Gr}(2,E/q)$, the quotient bundle $E/q$ has rank six and determinant $\mathcal O(1)$. The relative Grassmannian canonical-bundle formula gives

$$
K_{\mathcal E}=-6H_Y+H_b.
$$

Explicitly, if $H_r$ is the relative rank-two Plücker class, then $H_Y=H_r+H_b$ and $K_{\mathcal E}=-6H_r-5H_b$. Adjunction for the two pullback hyperplanes gives

$$
\omega_{\widetilde X}=\mathcal O_{\widetilde X}(-4H_Y+H_b).
\tag{6}
$$

Its restriction to a general projective six-dimensional fiber is the negative fourth Plücker power, so has no section. Since $\widetilde X$ is integral, a global section vanishing on its generic fiber is zero. Thus $H^0(\widetilde X,\omega_{\widetilde X})=0$.

The normal varieties X and $\widetilde X$ are isomorphic in codimension one on both sides of their small birational map. Reflexive top forms consequently have the same global sections. Hence

$$
H^0(X,\omega_X)=0.
$$

The generic-shadow argument additionally supplies rational singularities for general external data. The explicit incidence proof establishes normality, rationality, and this vanishing under the weaker condition of seven-row independence alone.
