# Bott obstruction for the seven-dimensional middle source

Date: 2026-11-15. Status: exact finite calculation and explicit nonvanishing summand, independent review pending. The simple geometric-complex criterion $F_0=A$ does not hold for the affine quiver incidence considered below. This is a failure of that sufficient proof route, not a conclusion that the Grassmann shadow or the generic quotient image is nonnormal.

The source is

$$
\Pi=\{V\in\operatorname{Gr}(3,9):
r(123456)\leq2,\quad
r(12),r(34),r(56)\leq1,\quad r(789)\leq1\}.
\tag{1}
$$

Its generic corank-two image is treated by the separate geometric argument in [nine-middle-product-section.md](nine-middle-product-section.md). The failed affine-incidence shortcut is preserved here so that it is not silently reused as a normality proof.

## Source and quiver

Put $R=123456$ and $H=789$. The rank saturation

$$
3=r([9])\leq r(R)+r(H)\leq2+1
$$

makes the source a direct sum of a rank-two factor on R and a rank-one factor on H. The first has three parallel pairs. Its dimension is five: a rank-two three-column core has dimension two, and the three positive splittings contribute one parameter each. The H factor is a projective two-space. Thus $\dim\Pi=7$.

For the universal c-shadow with $c=2$, the central vector space has dimension five and the witness subspace has dimension two. The quiver dimensions $(\alpha,\beta)$ are

$$
(2,1)^3\longrightarrow(6,4)\longrightarrow(5,2)
\longleftarrow(3,2).
\tag{2}
$$

The three pair arrows enter R. Their internal maps must eventually be fixed to jointly injective coordinate inclusions. The degree-four vertex makes this graph non-Dynkin, and the maximal defect sum is $4+2=6>c+1$. Neither sufficient class in [generic-shadow-normality.md](generic-shadow-normality.md) applies directly to this presentation.

The test below concerns the geometric Koszul complex before the internal inclusions are fixed and before the full-frame open subset is taken.

## Complete finite partition range

For a child pair, the outgoing Cauchy partition has at most one row and at most two columns. On $\operatorname{Gr}(1,2)$ its bundle is $\mathcal O(-a)$, so only

$$
a=0\quad\text{or}\quad a=2
$$

survive. The first has cohomology degree zero and the second degree one. If m of the three children are selected, their incoming factor at R is

$$
S_{(m,m)}Q_R^*,
$$

because each selected transposed partition is $(1,1)$ on the rank-two quotient. Their total exterior degree is $2m$, total cohomology degree m, and there are $\binom3m$ choices.

The outgoing root partitions satisfy

$$
\lambda_R\subseteq3^4,\qquad
\lambda_H\subseteq3^2,
$$

giving exactly thirty-five and ten partitions. For every $m=0,1,2,3$, the Bott weights at these roots are

$$
(-m,-m,\lambda_{R,1},\lambda_{R,2},\lambda_{R,3},\lambda_{R,4}),
\qquad
(0,\lambda_{H,1},\lambda_{H,2}).
\tag{3}
$$

At the central $\operatorname{Gr}(2,5)$, decompose

$$
S_{\lambda_R'}Q^*\otimes S_{\lambda_H'}Q^*
=\bigoplus_\mu c^\mu_{\lambda_R',\lambda_H'}S_\mu Q^*.
$$

Only partitions with at most three rows occur. The central Bott weight is

$$
(-\mu_3,-\mu_2,-\mu_1,0,0).
\tag{4}
$$

For a weight of length N, add $(N-1,\ldots,0)$. A repeated entry makes the summand acyclic. Otherwise its cohomology degree is the number of inversions needed to put the shifted entries in decreasing order.

If the nonzero cohomology degrees at the two roots and center are $j_R,j_H,h$, the geometric-complex homological degree is

$$
d=m+|\lambda_R|+|\lambda_H|-j_R-j_H-h.
\tag{5}
$$

This includes the children's exterior and cohomology contributions separately.

## A nontrivial degree-zero summand

Take

$$
m=3,\qquad
\lambda_R=(2,2,2,0),\qquad
\lambda_H=(2,0),\qquad
\mu=(4,4,0).
\tag{6}
$$

The transposed root partitions are $(3,3)$ and $(1,1)$. Their Littlewood–Richardson product contains $(4,4)$ with multiplicity one, by adding a vertical two-strip.

The shifted root and central weights are

$$
\begin{array}{c|c|c}
\text{vertex}&\text{shifted weight}&\text{cohomology degree}\\
\hline
R&(2,1,5,4,3,0)&6\\
H&(2,3,0)&1\\
0&(4,-1,-2,1,0)&4.
\end{array}
$$

All entries in each row are distinct. The summand is therefore nonzero, and (5) gives

$$
d=3+6+2-6-1-4=0.
\tag{7}
$$

Its total exterior degree is $2m+|\lambda_R|+|\lambda_H|=14$. Thus the raw degree-zero term contains a nontrivial summand shifted by $A(-14)$, in addition to the trivial $A$ contribution. No conjecture or numerical approximation is involved in this obstruction.

## Exact enumeration

The [standard-library Python script](nine-middle-bott.py) exhausts the partition ranges above and records every surviving summand in [nine-middle-bott.json](nine-middle-bott.json). It computes the central Littlewood–Richardson coefficients through the Weyl-character identity: multiply the alternant for $\lambda_R'$ by the semistandard-tableau character for $\lambda_H'$, then read coefficients of strictly dominant exponents. The latter tableaux have at most six boxes and entries in $\{1,2,3\}$.

The complete result is:

| Homological degree | Number of surviving summand types |
| --- | ---: |
| 0 | 2 |
| 1 | 6 |
| 2 | 9 |
| 3 | 6 |
| 4 | 3 |
| 5 | 1 |

There are 120 nonacyclic root-pair choices before central cohomology and twenty-seven surviving types afterward. These are partition-type counts, not free-module ranks: the JSON separately retains child-choice and Littlewood–Richardson multiplicities.

There are no negative homological terms. The two degree-zero types are the completely trivial decoration and (6). The degree-one types have internal exterior degrees five, seven, or fifteen; the record retains this grading information for any later investigation of the full-frame open subset.

Run from the research unit:

    uv run python work/nine-middle-bott.py

The calculation was performed once to discover the obstruction, then extended to retain the internal degree and assert the exact obstruction data. The script now succeeds precisely when this two-term nonpositive list is reproduced. No prior certificate was rerun.

## What the calculation does not prove

The geometric complex concerns the affine representation-space incidence. The source needed for the quotient problem is obtained by restricting to jointly injective internal arrows, fixing the coordinate inclusions, taking the full-total-row-rank open subset, and dividing by the frame group.

A degree-zero contribution in the original complex does not by itself determine what survives those operations or in a generic fixed-kernel fiber. In particular, the test does not justify asserting that the Grassmannian shadow, its actual image, or its positive pair is nonnormal. The successful geometric replacement is kept separate in [the product-section proof](nine-middle-product-section.md).

## Closed positive recovery and proper face

The real-pair issue for this source is simple and does not depend on the failed test. For a positive external matrix, interval-rank preservation gives, on the entire closed positive source,

$$
\dim(Y\cap L_{123456})=2,\qquad
\dim(Y\cap L_{789})=1.
\tag{8}
$$

The six external rows on R and the three on H are each independent. The two intersections recover the source's direct-sum factors. Their images are disjoint as subspaces of Y, so the recovered H line lies outside $L_R$. Restrict to the algebraic open set where the dimensions in (8) hold and the recovered H line is not contained in $L_R$. This open contains the entire positive image. The two intersection maps are regular there, and their sum is Y. By density, the recovered factors satisfy the source's closed rank equations on this whole open part of the image closure.

Thus the source map is an algebraic isomorphism on a neighborhood of its whole closed positive pair, and the same holds for every source descendant. All source facets are noncollapsed. Its open positive cell maps to a smooth actual interior, irrespective of global singularities elsewhere in the complex image.

There are only three proper loop-free facets: merge one pair of the three rank-two parallel classes. Each resulting source is a direct sum of three rank-one blocks of sizes $(4,2,3)$. Its universal shadow is a Dynkin $D_4$ one-step image for arbitrary central witness dimension, so [generic-shadow-normality.md](generic-shadow-normality.md) proves generic normality and rational singularities. A further proper descendant has a loop; the established eight-row disjoint-product theorem and smaller invertible-row models close those branches. The wrapping merge can require a fixed diagonal reorientation, which leaves the complex rank equations unchanged.

Consequently this source has no additional positive-interior obstruction, and its proper recursion is structurally controlled. Its top global image normality and top-form vanishing must come from the separate geometric proof, not from $F_0=A$ for the incidence in (2).
