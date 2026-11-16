# Rank-four mixed tetrahedral boundary

Date: 2026-11-15. Status: complete symbolic normality and recursive positive-geometry derivation, conditional on the established laminar-shadow and normal-image recursion theorems; independent review pending. No source catalog or affine-chart computation is used.

The model arises when three disjoint supported intervals have sizes $(3,2,2)$ and a tetrahedral facet of the six-ray height polytope omits one triple hinge and one pair hinge. The actual positive source is supplied by that height-face construction. The complex normality argument is independent of the positions of the blocks.

## Exact source

Partition the nine labels as

$$
[9]=P\sqcup D\sqcup F\sqcup\{b,c,d\},
\qquad |P|=|D|=|F|=2,
\qquad R=D\sqcup F\sqcup\{b,c,d\}.
$$

Here $P$ is the pair whose hinge vanishes. The triple is $F\sqcup\{b\}$, with the vanished hinge making its adjacent subpair $F$ parallel. The third supported pair is $\{c,d\}$, and $D$ consists of the two exterior labels. In a source basis consisting of the three supported rows and the height row, subtracting the appropriate supported row kills the height on $P$. Thus

$$
V=U_P\oplus V_R,
\qquad U_P\subset E_P,\ \dim U_P=1,
\qquad V_R\subset E_R,\ \dim V_R=3.
\tag{1}
$$

The rank-three factor has central parallel class $D$, arm parallel class $F$, and singleton arms $b,c,d$. Its two rank-two flats are

$$
H_1=D\sqcup F\sqcup\{b\},
\qquad H_2=D\sqcup\{c,d\}.
$$

Consequently the exact closed source variety is

$$
\Pi=\{V\in\operatorname{Gr}(4,9):
r(P)\leq1,\ r(R)\leq3,\ r(D)\leq1,\ r(F)\leq1,
r(H_1)\leq2,\ r(H_2)\leq2\}.
\tag{2}
$$

Total rank four forces $r(P)=1$, $r(R)=3$, and the direct sum (1). On the height-face interior, the five simple directions of $V_R$ are distinct, and the two flat planes are distinct. Conversely the nonnegative open cell of (2) reconstructs the supported rows and the four surviving height coefficients. Taking the closed nonnegative source gives the closed tetrahedral source region.

The rank-three factor $\Sigma\subset\operatorname{Gr}(3,R)$ is irreducible, including its rank-degenerate boundary. To see this, choose a line $L_0\subset\mathbb C^3$, two two-planes $L_1,L_2$ containing it, and a line $L_F\subset L_1$. Require the $D$ columns to lie in $L_0$, the $F$ columns in $L_F$, the $b$ column in $L_1$, and the $c,d$ columns in $L_2$. These are vector-bundle conditions over an irreducible projective flag parameter space. Their proper image contains every matrix satisfying the stated rank bounds: when $D$ vanishes, choose $L_0$ in the intersection of suitable two-planes extending the two flat spans; when $F$ vanishes, choose $L_F$ arbitrarily in $L_1$. Full total row rank excludes a common two-plane containing every column.

The generic flag parameter has dimension $2+1+1+1=5$, and the column choices have dimension $2+2+2+4=10$. Quotienting the full-rank matrix locus by $\operatorname{GL}_3$ gives $\dim\Sigma=15-9=6$. Hence $\Pi\simeq\operatorname{Gr}(1,P)\times\Sigma$ is irreducible of dimension seven. The given height construction supplies its dense positive positroid cell. These statements do not require a particular numerical external matrix.

## Failure of the direct and dual laminar shortcuts

The rank-three factor is not laminar. Its two three-direction circuits have closures $H_1,H_2$, which overlap in $D$ without containment.

Its dual $N=\Sigma^*$, of rank four on seven labels, is not laminar either. It has circuits

$$
C_1=F\sqcup\{b\},\qquad C_2=D\sqcup\{b,c\},
$$

with closures

$$
\operatorname{cl}_N(C_1)=F\sqcup\{b\},\qquad
\operatorname{cl}_N(C_2)=D\sqcup\{b,c,d\}.
\tag{3}
$$

The first circuit complements the primal hyperplane $D\sqcup\{c,d\}$; the second complements the primal hyperplane $F\sqcup\{d\}$. The closures in (3) follow directly from $r_N(S)=|S|-3+r_\Sigma(R\setminus S)$. They intersect in $\{b\}$ and neither contains the other. Thus the circuit-closure criterion rules out a different laminar presentation of the dual as well. This is an obstruction to those two sufficient criteria, not an obstruction to image normality.

## Universal shadow

Let

$$
\mathcal H=\{W\in\operatorname{Gr}(5,9):\text{some }V\in\Pi\text{ satisfies }V\subset W\}.
$$

It is closed and irreducible, as the image of the projective flag bundle over $\Pi$. In an auxiliary block order

$$
D,\ P,\ F,\ b,\ c,\ d,
\tag{4}
$$

consider the following five coordinate-rank bounds on $W$:

$$
\begin{aligned}
r_W(R)&\leq4,\\
r_W(P\cup D)&\leq3,\\
r_W(P\cup F)&\leq3,\\
r_W(P\cup D\cup F\cup\{b\})&\leq4,\\
r_W(P\cup D\cup\{c,d\})&\leq4.
\end{aligned}
\tag{5}
$$

Every set in (5) is a cyclic interval in (4). The first is the complement of $P$. The last two have complements $\{c,d\}$ and $F\cup\{b\}$, respectively. Let $\mathcal R$ denote the reduced rank locus (5).

Every $W\supset V\in\Pi$ satisfies (5): adjoining one vector increases each source rank by at most one, and the source rank on $P\cup J$ is $1+r_{V_R}(J)$ for $J\subset R$.

Now restrict to the open locus

$$
r_W(P)=2,\qquad r_W(R)=4.
\tag{6}
$$

There the witness is unique and explicit:

$$
V=(W\cap E_P)\oplus(W\cap E_R),
\qquad\dim(W\cap E_P)=1,\quad\dim(W\cap E_R)=3.
\tag{7}
$$

For every $J\subset R$, elementary rank-nullity gives

$$
r\bigl((W\cap E_R)|_J\bigr)=r_W(P\cup J)-r_W(P)=r_W(P\cup J)-2.
\tag{8}
$$

Thus the remaining four inequalities in (5) say exactly that the rank-three summand in (7) lies in $\Sigma$. It follows that

$$
\mathcal R\cap\{(6)\}=\mathcal H\cap\{(6)\}.
\tag{9}
$$

This open locus is nonempty. Starting with a generic source $V$, adjoin a vector whose $P$ projection lies outside $U_P$ and whose $R$ projection lies outside $V_R$. The witness reconstruction also proves that the generic flag map is one-to-one, so $\dim\mathcal H=\dim\Pi+4=11$.

Equation (9) identifies $\mathcal H$ with one entire irreducible component of $\mathcal R$: the open rank locus is exactly the irreducible shadow open set, and taking its closure gives that component. No equality with the whole raw rank locus is asserted away from (6).

A rank locus specified by cyclic-interval upper bounds is a finite union of positroid strata. Its irreducible components are positroid varieties. Therefore $\mathcal H$ is normal, Cohen–Macaulay, and has rational singularities by the same positroid-component argument used in [the two-line shadow construction](rank-three-two-line.md#why-the-shadow-is-a-positroid-component).

## Fixed kernel and arbitrary placement

All source constraints are preserved by the diagonal coordinate torus. Form the projective bundle

$$
\mathcal J=\mathbb P(\mathcal S_{\mathcal H})
=\{(K,W):K\subset W,\ W\in\mathcal H\}.
$$

It is normal with rational singularities. On the open set where all nine coordinates of $K$ are nonzero, diagonal rescaling gives

$$
\mathcal J^\circ\simeq(\mathbb C^*)^8\times\mathcal H_{K_0},
\qquad K_0=\mathbb C(1,\ldots,1).
\tag{10}
$$

Normality and rational singularities therefore descend to every full-support kernel fiber. Under the identification $\{W:K\subset W\}\simeq\operatorname{Gr}(4,E/K)$, that fiber is the actual quotient-image closure of $\Pi$. Transverse witness lines are dense in each projective $W$-fiber; the torus product (10) transports this density to every full-support kernel fiber, as in [the fixed-kernel argument](rank-three-two-line.md#fixed-kernel-image).

Consequently the mixed image is normal with rational singularities for every full-support kernel, including every positive $9\times8$ external matrix. The auxiliary order (4) need not be the original positive order. Coordinate permutations transport the complex source and its shadow, and diagonal rescaling normalizes the resulting full-support kernel. Thus the complex normality result holds for arbitrary positions of the stated blocks. Its positive-geometry application uses the actual positroid order supplied by the height facet.

## Closed positive recovery

In the actual height configuration, $P$ is an interval pair and $R$ is its seven-label cyclic complement. Every source point in the closed nonnegative region retains the direct sum (1). The [cyclic interval incidence identity](interval-incidence.md) gives, for $Y=VZ$,

$$
\dim(Y\cap L_P)=1,\qquad \dim(Y\cap L_R)=3,
\tag{11}
$$

because the baseline for $|P|=2$ is zero and that for $|R|=7$ is three. These two intersections recover the source summands through the injective maps $E_P\to L_P$ and $E_R\to L_R$ determined by the corresponding external rows. Hence the projection is injective on the entire closed positive source, including its boundary. Compactness makes it a homeomorphism onto its image.

The intersection construction is algebraic on the open locus with the dimensions in (11), so it also proves birationality. Every positive descendant retains the same direct-summand ranks and satisfies (11), and its projection is birational as well. Simultaneous twisted cyclic rotation of source and external data handles a pair wrapping across the original cut; both twists have sign $-1$ for rank four and external dimension eight. Thus no unsigned permutation of positive data is required.

## Proper descendant

A descendant with any loop has support on at most eight labels. Those external rows are independent, so its projection is an algebraic embedding of its source positroid pair. It is already a full positive geometry.

Consider a proper loop-free descendant. The rank-one $P$ component cannot change its matroid without creating a loop, so the rank-three $R$ factor must degenerate properly. Its two flat planes remain distinct and both have rank two: otherwise all $R$ columns would span dimension at most two. Their intersection is the nonzero central column line $D$.

If all five simple directions remain distinct, every triple outside the two prescribed lines is independent. There is therefore no additional nonbasis and no proper matroid degeneration. Thus a proper loop-free descendant merges at least two of the five directions. An off-center direction from one line can merge with a direction from the other only at their common central direction.

There are at most four remaining simple directions. With four, one line still has three directions and the sole direction off that line forms a rank-one direct summand. The remaining summand has rank two. With three, the three directions are independent and give three rank-one summands. Consequently every proper loop-free descendant is a direct sum of components of rank at most two, including the original $P$ component.

Such a descendant has an exact laminar rank presentation. For each direct-summand support $S$ impose $r(S)\leq r_S$. Within each rank-two component, impose rank at most one on its disjoint parallel classes. Include singleton rank-zero conditions for any loops when needed. Total rank forces equality and the direct-sum decomposition; a rank-two matroid has no further data beyond its loops and parallel classes. The component supports are disjoint and their class constraints are nested, so this family is laminar. This description does not require the parallel classes to be consecutive in the original cyclic order.

There is also a toric interpretation. The five-point two-line configuration is projectively unique, for example with central direction $e_3$ and arms $e_1,e_1+e_3,e_2,e_2+e_3$. Hence $\Sigma$ is one six-dimensional coordinate-torus orbit closure. A proper loop-free orbit face has smaller dimension, so its matroid has more than one connected component; a disconnected rank-three matroid has only rank-one and rank-two components. The direct direction argument above supplies the same conclusion without requiring a face enumeration.

## Recursive conclusion

The parent image is normal by (5)–(10). Every proper descendant image is normal either by its invertible supporting external map or by [laminar shadow normality](laminar-shadow-normality.md). All these projections are birational by (11). The [uniform normal-image recursion theorem](twist-fiber-rigidity.md) therefore proves full positive geometry of the closed mixed tetrahedral image, with the birational pushforward of the source positroid form and unit oriented residues throughout its descendant recursion.

The conclusion concerns the closed positive image of this specified source, not every positive point of its complex image ambient. It is conditional on the preceding uniform laminar and normal-image theorems, whose independent review remains pending.

If the third supported interval is a singleton instead of a pair, the mixed construction is simpler: besides the isolated rank-one pair, that singleton is a coloop, and the residual rank-two factor has parallel classes consisting of the exterior triple, the vanished-hinge pair, and the remaining triple label. Every descendant then has a direct laminar presentation from the outset.
