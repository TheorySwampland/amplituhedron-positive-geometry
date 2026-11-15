# Laminar incidence and Dynkin branch

Research date: 2026-11-15. Status: complete geometric reduction and three worked branch examples, independent review pending. A normalized laminar family of coordinate-rank bounds has an exact one-step quiver model after restricting its internal arrows to be jointly injective. The fixed coordinate-inclusion slice inherits normality and rational singularities whenever the full affine one-step image has those properties. Dynkin quivers provide an immediate sufficient class, including new $D_4$, $D_5$, and $E_6$ descendant models for the $(4,9)$ separated source.

The geometric reduction applies to arbitrary laminar forests. A Dynkin condition is one available normality input, rather than a necessary condition or an obstruction to a stronger cohomological theorem.

## Rank family and normalization

Let $E=\mathbb C^n$, with $k<n$. Let $\mathcal F$ be a finite laminar family of nonempty coordinate subsets: any two members are disjoint or one contains the other. Give its inclusion forest the parent relation of immediate strict containment. Distinct children of a vertex $A$ are disjoint coordinate subsets of $A$.

Write

$$
a_A=|A|,\qquad 0\leq r_A\leq\min(k,a_A),\qquad e_A=a_A-r_A,
$$

and consider the reduced rank locus

$$
\Pi_{\mathcal F}=\{V\in\operatorname{Gr}(k,E):
\operatorname{rank}(V|_A)\leq r_A\text{ for every }A\in\mathcal F\}.
\tag{1}
$$

Assume it has a nonempty full-row-rank matrix locus. The compatibility hypothesis used below is

$$
e_A\geq\sum_{C\text{ child of }A}e_C.
\tag{2}
$$

This normalization can be reached by deleting redundant parent constraints. Indeed, for every matrix satisfying its child constraints,

$$
\ker(C|_A)\supset
\bigoplus_{C'\text{ child of }A}\ker(C|_{C'}).
$$

If $e_A$ is at most the sum of the child defects, the parent rank bound follows automatically. Deleting such a parent and reconnecting its children to its former parent preserves the rank locus. Repeat whenever the newly formed forest violates (2). An equality in (2) is allowed by the proof, although that parent constraint is also redundant. Residual coordinate labels in a parent but in none of its children remain unconstrained at that level.

## Exact compatible kernel lemma

Fix a vector space $U$ of dimension $k+1$, coordinate-block maps to $U$, and a line $\lambda\subset U$. For each node let

$$
K_A=\ker(E_A\longrightarrow U/\lambda).
$$

The quotient-rank inequalities $\operatorname{rank}(E_A\to U/\lambda)\leq r_A$ are equivalent to the existence of subspaces

$$
R_A\subset E_A,\qquad \dim R_A=e_A,
$$

satisfying

$$
\bigoplus_{C\text{ child of }A}R_C\subset R_A,
\qquad M_A(R_A)\subset\lambda.
\tag{3}
$$

For the forward implication, work from the leaves toward the roots. At a parent, the already chosen child subspaces lie in $K_A$ and have direct sum of dimension $\sum_Ce_C$, because their coordinate supports are disjoint. Hypothesis (2) and $\dim K_A\geq e_A$ permit extending this direct sum inside $K_A$ to the required $R_A$. This includes every rank-degenerate matrix. Conversely, (3) immediately gives $\dim K_A\geq e_A$ at every node.

The subspace-configuration space appearing in (3) is an iterated Grassmann bundle: after choosing the children, choose an $(e_A-\sum_Ce_C)$-plane in $E_A/\bigoplus_CR_C$. It is smooth, projective, and irreducible. Replacing the condition $M_A(R_A)\subset\lambda$ by annihilation of the root subspaces gives a vector-bundle incidence resolving the source matrix rank locus in (1) set-theoretically. Its proper image is the entire rank locus by the same kernel lemma. Thus that locus, and its nonempty Grassmannian frame quotient, are irreducible.

## One-step quiver

Append a central vertex $0$ to the forest. Orient every internal arrow from a child to its parent and add one arrow from each root to vertex $0$. Set

$$
\alpha_0=k+1,\quad\beta_0=1,\qquad
\alpha_A=a_A,\quad\beta_A=e_A.
$$

For arbitrary arrows, the one-step incidence parametrizes a $\beta$-dimensional subrepresentation inside an $\alpha$-dimensional representation. Its image $Y_Q$ in the affine representation space is closed and irreducible.

The standard geometric-complex bundle on

$$
\mathbb P(U)\times\prod_{A\in\mathcal F}\operatorname{Gr}(e_A,E_A)
$$

is

$$
\xi=
\bigoplus_{C\to A}R_C\otimes Q_A^*
\ \oplus\!
\bigoplus_{A\text{ root}}R_A\otimes(U/\lambda)^*.
\tag{4}
$$

This formulation is useful for an independent normality proof by the geometric complex. The present note establishes exactly how the coordinate-rank problem is recovered from $Y_Q$.

## Joint injection slice

Let $\mathcal O$ be the open locus of internal arrow tuples such that, at every parent,

$$
\bigoplus_{C\text{ child of }A}E_C\longrightarrow E_A
\tag{5}
$$

is injective. Individual arrow injectivity is insufficient: the images of distinct children must also have zero intersection.

The product of the general linear groups at all forest vertices acts transitively on $\mathcal O$. To prove this, choose bases recursively from the leaves upward. At a parent, concatenate the images of the chosen child bases, which are independent by (5), and complete them to a basis of $E_A$. In these bases every internal arrow is the standard coordinate inclusion. Thus every jointly injective tuple is equivalent to the fixed coordinate forest.

This orbit map has algebraic local sections. On a chart where chosen minors of the concatenated child maps are nonzero, the same procedure completes the columns by fixed coordinate vectors and uses matrix inversion. Iterating gives bases whose entries are regular on that chart. Consequently there is a local product isomorphism

$$
Y_Q\big|_{\mathcal O}\ \cong\
\mathcal O\times Y_{\mathrm{coord}},
\tag{6}
$$

where $Y_{\mathrm{coord}}$ is the slice with all internal arrows fixed to their coordinate inclusions. The transformations act on the root-to-central maps as well, so (6) respects the one-step image condition.

By the compatible kernel lemma, $Y_{\mathrm{coord}}$ is exactly the affine universal shadow of (1): it consists of coordinate matrices for which a line $\lambda$ makes every quotient block satisfy its prescribed rank bound. Hence normality and rational singularities of $Y_Q$ imply the same properties for the coordinate shadow by the smooth local product (6). This uses an open homogeneous slice and its explicit trivialization, rather than a generic-section assertion.

## Grassmannian and fixed kernel

Unused coordinate labels outside the forest roots give a free affine factor. Restrict the full coordinate matrix to rank $k+1$ and quotient by row frames. The frame bundle is locally a product with $\operatorname{GL}_{k+1}$, so the resulting universal Grassmannian shadow

$$
\mathcal H=\{W\in\operatorname{Gr}(k+1,E):
\text{some }V\in\Pi_{\mathcal F}\text{ satisfies }V\subset W\}
$$

inherits normality and rational singularities from the affine shadow.

For completeness, pass to $\mathbb P(\mathcal S_{\mathcal H})$, the incidence of kernel lines $K\subset W$. Diagonal coordinate changes preserve all laminar rank conditions and act transitively on the lines with all coordinates nonzero. Normalizing one kernel coordinate to one gives an algebraic product of this torus with any fixed-kernel fiber. The witness locus $K\not\subset V$ is dense; the product trivialization transports that density to each full-support kernel. Thus the fiber is the reduced quotient-image closure of (1), not an extraneous incidence completion. Normality and rational singularities descend through this product, as in [the fixed-kernel argument](rank-three-four-block.md#fixed-external-kernel).

We have therefore proved the following transfer statement: **if the full affine one-step image for the augmented laminar quiver is normal with rational singularities, then every full-support corank-one image of (1) has the same properties.** This implication is independent of the Dynkin classification.

## Dynkin corollary

If the augmented underlying tree is Dynkin, its representation space has finitely many orbits, so the irreducible one-step image is a single orbit closure. [Lőrincz–Weyman, *Free resolutions of orbit closures of Dynkin quivers*, Definition 1.1 and Theorem 3.6](https://arxiv.org/html/1801.00193v1), proves that this image is normal with rational singularities. The transfer statement therefore applies.

Two disjoint chains give type A, recovering [the two-chain theorem](separated-quiver-extension.md). A genuine branch can instead give type D or E. No birationality of the quiver incidence map is required. The corollary is sufficient; a tree outside the Dynkin list can still satisfy the needed geometric-complex vanishings.

## Rank four branch example

Retain the separated parent

$$
\Pi_0=\{V\in\operatorname{Gr}(4,9):
\operatorname{rank}C_{34}\leq1,\quad
\operatorname{rank}C_{789}\leq2\}.
$$

The following descendant sources have genuinely branched normalized forests. Every rank bound in the displayed forest is retained; the E₆ example implies the parent's $789$ bound through its larger $6789$ block.

| Type | Coordinate rank constraint | Source and image dimension | Bounded affine permutation |
| --- | --- | --- | --- |
| $D_4$ | $r_{34}\leq1$, $r_{789}\leq1$, $r_{3456789}\leq3$ | 10 | $[6,10,4,7,11,12,8,9,14]$ |
| $D_5$ | $r_{12}\leq1$, $r_{34}\leq1$, $r_{123456}\leq3$, $r_{789}\leq2$ | 11 | $[2,6,4,8,10,12,9,14,16]$ |
| $E_6$ | $r_{12}\leq1$, $r_{34}\leq1$, $r_{78}\leq1$, $r_{6789}\leq2$, $r_{3456789}\leq3$ | 8 | $[2,10,4,7,12,9,8,14,15]$ |

Here $r_A$ in the table abbreviates $\operatorname{rank}C_A$.

For $D_4$, the block $3456789$ has children $34$ and $789$, and its third incident edge points to the central five-dimensional space. The defects at the two children and the parent are $(1,2,4)$; thus $4>1+2$ and the parent bound is not a consequence of the child bounds.

For $D_5$, the block $123456$ has children $12$ and $34$, while $789$ is the other root. The three arms at $123456$ have lengths $(1,1,2)$. The parent defect is three, strictly larger than the sum $1+1$ of its child defects. Its ambient and subrepresentation dimensions along the nontrivial arm are

$$
\mathbb C^6\longrightarrow\mathbb C^5\longleftarrow\mathbb C^3,
\qquad (\beta_{123456},\beta_0,\beta_{789})=(3,1,1).
$$

For $E_6$, the root $3456789$ has children $34$ and $6789$; the latter has child $78$. The other root is $12$. The arms at $3456789$ have lengths $(1,2,2)$, giving the E₆ diagram. Its noncentral defects are

$$
e_{12}=e_{34}=e_{78}=1,\qquad e_{6789}=2,\qquad
e_{3456789}=4.
$$

Both branching inequalities are strict: $2>1$ and $4>1+2$.

The generic source fiber is zero in all three examples. Each has two independent nonzero parallel-class lines among its constrained blocks, and the corank-one fiber direction must belong to both. The established affine linear-fiber calculation consequently makes each projection birational. The table's dimensions therefore agree on source and image.

An exact finite calculation supplied 51, 75, and 46 bases respectively. For each example, take the four-subsets satisfying all displayed rank-count inequalities, form the nine cyclic greedy bases, and reconstruct the basis set from their Gale inequalities. The reconstructed set agreed exactly with the original set, certifying the indicated positroid. The affine lengths are respectively $10,9,12$, yielding dimensions $20-10,20-9,20-12$. Thus these are actual nonnegative positroid descendants of the separated parent, not merely formal matrix-incidence examples.

The Dynkin corollary proves that all three image closures are normal with rational singularities for every positive $9\times8$ external matrix. This addresses their ambient complex geometry, including rank-degenerate points. Their closed positive regions and their place in a complete facet residue recursion still require the corresponding source-to-image argument; no full rank-four amplituhedron theorem is asserted here.
