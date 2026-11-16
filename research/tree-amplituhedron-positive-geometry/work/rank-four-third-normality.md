# Flag section at the third rank-four boundary

Date: 2026-11-15. Status: complete structural normality proof for two retained twelve-dimensional model classes, independent review pending. The result covers eight actual third-level source cells, four in each complex class. No cover enumeration, matroid-isomorphism calculation, or elimination is repeated here.

The target is a Cartier section of a thirteen-dimensional flag Schubert variety. An adapted target basis makes the entire section a positroid variety. In particular its normality is proved directly, rather than deduced from normality of its parent image.

## Flag-section theorem

Let $E$ have dimension eight, and fix subspaces

$$
S\subset B\subset E,\qquad\dim S=3,\quad\dim B=5,
\qquad \dim F=4.
$$

Assume

$$
\dim(S\cap F)=1,\qquad
\dim(B\cap F)\in\{1,2\}.
\tag{1}
$$

Then

$$
X=\{Y\in\operatorname{Gr}(4,E):
\dim(Y\cap B)\geq2,\quad
Y\cap S\ne0,\quad Y\cap F\ne0\}
\tag{2}
$$

is an irreducible reduced twelve-dimensional variety, normal with rational singularities.

## Dimension and irreducibility

The first two conditions in (2) define the thirteen-dimensional flag Schubert variety

$$
\Sigma=\{Y:\dim(Y\cap B)\geq2,\ Y\cap S\ne0\}.
$$

Resolve its flag choices by first choosing a line $\ell\subset S$ and then a two-plane $V\subset B$ containing $\ell$. Their parameter space $\mathcal F$ is a $\mathbb P^3$-bundle over $\mathbb P(S)$ and has dimension five. The four-planes $Y\supset V$ form $\operatorname{Gr}(2,E/V)=\operatorname{Gr}(2,6)$, of dimension eight. This gives a smooth thirteen-dimensional incidence resolution of $\Sigma$, generically one-to-one where $Y\cap B=V$ and $Y\cap S=\ell$.

Write $K=B\cap F$ and $L=S\cap F$, so $\dim L=1$ and $\dim K=1$ or two. Over $V\cap K=0$, the last condition of (2) becomes a Schubert divisor in $\operatorname{Gr}(2,E/V)$ for meeting the projected four-plane $F$. It is irreducible of dimension seven and generically smooth. This good incidence locus is consequently irreducible of dimension $5+7=12$.

The bad flag base $V\cap K\ne0$ has dimension at most three. If $\ell=L$, there are three parameters for $V\supset\ell$ inside $B$. If $\ell\ne L$ and $\dim K=2$, choose $\ell\in\mathbb P(S)$ and a line in $K$; their span is $V$, giving dimension at most $2+1=3$. When $\dim K=1$, the latter bound improves to two. Over a bad flag the condition $Y\cap F\ne0$ is automatic, and the full Grassmannian fiber has dimension eight. Thus the bad incidence locus has dimension at most eleven.

The pullback of the last divisor is a nonzero Cartier divisor on the smooth thirteen-dimensional incidence resolution, so it is pure of dimension twelve. The bad locus cannot give another component. Its proper image is all of (2), proving that $X$ is irreducible of dimension twelve.

The divisor $D_F$ is not identically zero on $\Sigma$: choose a two-plane $V\subset B$ meeting $S$ in a line but avoiding $K$, and extend it to a four-plane avoiding $F$. Thus $X$ is a Cartier section of the Cohen–Macaulay Schubert variety $\Sigma$, and is Cohen–Macaulay. On the good open set where the flag choices are uniquely recovered, its incidence model is generically smooth. Hence $X$ is generically reduced. Cohen–Macaulayness excludes embedded components, so the section is reduced.

## Auxiliary positroid description

If $\dim K=1$, choose an ordered basis of $E$ with

$$
B=12345,\qquad S=123,\qquad F=1678.
\tag{3}
$$

Here the first basis vector spans $L=K$, the next two complete $S$, two more complete $B$, and the final three complete $F$.

If $\dim K=2$, an ordered basis can instead make

$$
B=12345,\qquad S=234,\qquad F=4567.
\tag{4}
$$

The fourth vector spans $L$, the fifth completes $K$, the second and third complete $S$, the first completes $B$, the sixth and seventh complete $F$, and the eighth completes $E$.

In both (3) and (4), all the displayed supports are cyclic intervals. Their complementary rank conditions on the row space $Y$ are cyclic-interval rank conditions as well. Consequently the closed rank locus is a union of positroid closures in that auxiliary order. Since (2) has just been proved irreducible and reduced, it is one whole positroid variety. The normality and rational-singularity theorem for positroid varieties therefore proves the claim. [Knutson–Lam–Speyer, *Positroid Varieties: Juggling and Geometry*](https://arxiv.org/abs/1111.3660).

The auxiliary coordinate order is only a complex ambient model. It is not an identification of positive regions or orientations in different external orders.

## Enlarged rank-two crossing model

Consider the retained source

$$
\Pi=\{V\in\operatorname{Gr}(4,9):
r_{34}\leq1,\quad r_{1789}\leq2,\quad r_{12345}\leq3\}.
\tag{5}
$$

Its representative data in the [frozen third-model record](rank-four/separated-third-model.json) are

$$
f=[5,7,4,8,11,12,9,10,15],\qquad
\text{basis count}=82,
$$

    0xeffbfe003ffffffe001c7f1fc03ffbc

for the basis mask in lexicographic four-subset order. Its source and image dimensions are twelve, and the source map is birational. These are the retained local source results. The generic dimension is also visible from the matrix model: the four columns $1789$ in a moving two-plane contribute twelve parameters; the parallel pair $34$ contributes five; the rank-three condition on $12345$ leaves seven parameters for columns $2,5$; and column 6 contributes four. Dividing the resulting 28-dimensional full-row-rank locus by $\operatorname{GL}_4$ gives twelve. Generic fiber directions must lie both in the line of $34$ and the independent two-plane of $1789$, hence vanish.

For every full-support corank-one external kernel, put

$$
B=L_{23456},\qquad S=L_{256},\qquad F=L_{6789}.
\tag{6}
$$

The source rank bound on $1789$ gives a two-plane of source vectors supported on $23456$. The bound on $12345$ gives a nonzero source vector supported on $6789$. In addition,

$$
r_{134789}\leq r_{34}+r_{1789}\leq3
$$

gives a nonzero source vector supported on $256$. None of these supported vectors is killed by a full-support kernel. Hence the image of (5) lies in the flag section (2) with the spaces (6).

The eight rows $2,3,4,5,6,7,8,9$ are independent. Thus

$$
S\subset B,\qquad B\cap F=S\cap F=L_6,
$$

and the first case of the theorem applies. An explicit auxiliary basis is

$$
(Z_6,Z_2,Z_5,Z_3,Z_4,Z_7,Z_8,Z_9),
$$

which gives exactly (3). The image is irreducible and twelve dimensional, while (2) is irreducible of that same dimension. They are therefore equal. This proves normality and rational singularities for every full-support kernel, in particular every positive external matrix.

The four retained members of this complex class have windows

$$
\begin{gathered}
[5,7,4,8,11,12,9,10,15],\quad
[6,7,4,10,11,8,9,14,12],\\
[6,8,4,7,11,12,9,10,14],\quad
[7,6,4,10,11,8,9,12,14].
\end{gathered}
$$

Their stored exact label permutations transport complex normality. No new isomorphism computation is needed.

## Second flag model

The companion [flag proof](rank-four-third-flag.md) identifies the retained source

$$
r_{34}\leq1,\quad r_{789}\leq2,\quad
r_{1234}\leq2,\quad r_{123459}\leq3
\tag{7}
$$

with the section (2) for

$$
B=L_{56789},\qquad S=L_{678},\qquad F=L_{1256}.
$$

Here $B\cap F=L_{56}$ has dimension two and $S\cap F=L_6$ has dimension one, so it is the second case of the theorem. The representative window and mask are

$$
[3,7,4,8,10,11,9,15,14],\qquad\text{basis count}=84,
$$

    0xeffbfe003fffbfee07fff7fdc1fb800

The explicit auxiliary basis

$$
(Z_9,Z_7,Z_8,Z_6,Z_5,Z_1,Z_2,Z_3)
$$

gives (4). The companion note supplies the source-to-target containment and twelve-dimensional equality in detail. This proves normality with rational singularities for its four retained complex-class members, again for every full-support kernel.

## Scope

The new proof covers precisely frozen model indices 8 and 0, respectively, each with four source members. The representative masks above fix that scope independently of subsequent metadata changes. The catalog owner can update those eight cells without recomputing covers or isomorphisms.

No assertion is made for the other pending crossing models, and no claim of complete third-level or full separated-facet positive geometry is inferred. The theorem establishes the actual complex ambient image of each specified source; its positive pair and recursive residues remain those of the existing source-to-image induction.
