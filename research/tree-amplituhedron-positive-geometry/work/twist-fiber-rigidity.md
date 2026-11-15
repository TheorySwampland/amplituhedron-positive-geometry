# Twist formula for interval intersection and fiber dimension

Date: 2026-11-15. Status: current derivation in every rank; independent review pending. The positive Muller–Speyer twist makes intersections of cyclic-interval column spans combinatorial. Applied to the corank-one tree family $n=k+5$, this proves constant fiber dimension on every positive positroid cell, extending the earlier rank-three case argument. It does not prove normality of every image or the full amplituhedron proposition.

## Interval annihilator

Let $C$ be a full-rank $k\times n$ matrix. Extend its column labels periodically. Let $I_a$ be the forward cyclic greedy basis starting at $a$, represented by indices in $[a,a+n-1]$. Let $T=\overleftarrow\tau(C)$ be the Muller–Speyer left twist. Its nonloop column $T_i$ is the covector taking value one on $C_i$ and zero on the other columns in the backward cyclic greedy basis starting at $i$. At a loop, $T_i=0$.

For a cyclic interval $J=[a,b]$ of length at most $n$, define

$$
B_J=I_a\setminus[a,b],
$$

reducing its labels modulo $n$ when viewing it as a column-index set. Then

$$
\boxed{
\operatorname{span}(C_J)^\perp
=\operatorname{span}\{T_i:i\in B_J\}.
}
\tag{1}
$$

Moreover, the displayed twist columns are a basis of that annihilator.

**Proof.** Write the members of $B_J$ in forward order as $i_1<\cdots<i_s$. Greedy selection gives

$$
C_{i_t}\notin\operatorname{span}(C_a,\ldots,C_{i_t-1}).
$$

In the backward greedy basis at $i_t$, the columns selected from $[a,i_t-1]$ therefore form a basis of the entire prefix span: independence of $C_{i_t}$ from that span prevents it from replacing any of the prefix's independent directions. The defining left-twist covector $T_{i_t}$ annihilates that prefix, and hence annihilates $C_J$.

The same argument gives $\langle T_{i_t},C_{i_u}\rangle=0$ for $u<t$, while $\langle T_{i_t},C_{i_t}\rangle=1$. The pairing matrix is triangular with unit diagonal, so the $s$ covectors are independent. Forward greedy selection has taken exactly $r_C(J)$ columns by the end of J, giving $s=k-r_C(J)$. This is the dimension of the annihilator, proving (1).

The argument is purely linear algebra and allows loops, rank-deficient intervals, and intervals crossing the cyclic cut. It is closely related to the prefix-annihilation argument in the proof of Muller–Speyer Theorem 6.7 and their specialized annihilator identity in Lemma 6.9. The left twist is defined in [Muller–Speyer, *The twist for positroid varieties*, §6.1](https://arxiv.org/html/1606.08383v1#S6.SS1).

## Positivity and the rank formula

Suppose now that C lies in the positive cell of a positroid $\mathcal M$. The left twist lies in the same positive cell. The needed input is stronger than preservation of the complex open positroid variety: [Muller–Speyer, Proposition 7.10](https://arxiv.org/html/1606.08383v1#S7.SS3) expresses each left-twisted Plücker coordinate as a sum of Laurent monomials in positive face Plücker coordinates. The matching set is nonempty precisely for a basis of $\mathcal M$. Thus every basis coordinate remains positive and every nonbasis coordinate remains zero. Preservation of the positroid envelope alone would not justify this step.

For any finite family $\mathcal F$ of cyclic intervals, put

$$
B(\mathcal F)=\bigcup_{J\in\mathcal F}B_J.
$$

Taking orthogonal complements in (1) gives

$$
\boxed{
\dim\bigcap_{J\in\mathcal F}\operatorname{span}(C_J)
=k-r_{\mathcal M}\bigl(B(\mathcal F)\bigr).
}
\tag{2}
$$

Both the greedy bases and the rank on the right depend only on $\mathcal M$. Consequently **every fixed family of cyclic-interval span intersections has constant dimension throughout a positive positroid cell, in every rank**. The empty family gives dimension k. The assertion is not made for arbitrary noninterval subsets or arbitrary complex points with the same positroid envelope.

An implementation needs only the matroid rank function: construct each forward greedy basis, discard its entries lying in J, take the union, and evaluate one final matroid rank. No representative matrix or numerical rank threshold is involved.

## Corank one tree fiber

Let $n=k+5$ and let $Z\in\mathbb R^{n\times(n-1)}$ have positive ordered maximal minors. Its kernel has a strictly alternating generator a. For a fixed target representative, all source lifts have the form

$$
C+u a^{\mathsf T},\qquad u\in\mathbb R^k.
$$

The [rank-one-update argument](global-obstruction.md#a-concrete-rank-drop-test-in-source-coordinates) identifies the direction space preserving a positroid's equations as

$$
U_{\mathcal M}(C)=
\bigcap_{\substack{J\ \mathrm{cyclic}\ \mathrm{interval}\\
r_{\mathcal M}(J)<\min(k,|J|)}}
\operatorname{span}(C_J).
\tag{3}
$$

For clarity, the positivity input in (3) is as follows. Rotate a cyclic interval to the beginning using the rank-k twisted cyclic action. For $n=k+5$, the same twist preserves positivity of the external matrix, so the restricted kernel remains strictly alternating. The rank-r row space of $C_J$ is nonnegative: append a fixed independent complementary set of $k-r$ columns outside J, so all its r-minors are common-sign k-minors of C. Its vectors have at most $r-1$ sign changes, whereas the restricted kernel has $|J|-1>r-1$. Thus the restricted kernel is outside that row space. A rank-one update preserves the deficient rank exactly when $u$ belongs to the column span. Intervals of full possible rank impose no constraint.

Let $\mathcal F_{\mathcal M}$ be the interval family in (3). Formula (2) now yields

$$
\boxed{
\dim U_{\mathcal M}(C)
=k-r_{\mathcal M}\bigl(B(\mathcal F_{\mathcal M})\bigr).
}
\tag{4}
$$

The dimension is therefore constant on every positive source cell for every k. Near a positive-cell point, all remaining basis inequalities are strict, so the actual cell fiber is relatively open in this affine direction space and has the same dimension.

This replaces the earlier restriction of the no-jump theorem to rank three. An interior fiber-dimension jump within a positive cell cannot supply a higher-rank counterexample in the corank-one tree family. It does not address projections with a kernel of dimension greater than one.

## Relative fiber on a boundary cell

The same method computes the full closed-parent fiber at a point of any positive descendant cell. Let $\Pi_{\mathcal N}\subset\Pi_{\mathcal M}$ and take C in the positive cell of $\mathcal N$. Choose cyclic-interval rank equations defining the parent. An interval contributes a constraint exactly when

$$
r_{\mathcal N}(J)=r_{\mathcal M}(J)<\min(k,|J|).
\tag{5}
$$

If the descendant rank is smaller than the parent bound, a rank-one update increases it by at most one and cannot violate that bound. If equality holds, the preceding alternating-kernel argument applies to the descendant interval span. Consequently the closed-parent affine fiber is the intersection of just the spans indexed by (5).

Use the forward greedy bases of $\mathcal N$ when forming the corresponding $B_J$. Formula (2), now with $\mathcal N$, computes its dimension. Thus the relative complex affine-fiber dimension of a fixed parent is also constant on each positive descendant cell, in every rank. This generalizes the relative rank-three catalog rule; it is distinct from the smaller fiber obtained by imposing all equations of the minimal descendant itself.

## A rank four illustration

Consider the rank-four positroid on nine labels whose only nonbases are

$$
1234,\qquad3456,\qquad5678,\qquad1789.
$$

The [exact combinatorial example](twist-fiber-example.py) verifies the Grassmann-necklace axiom and recovers exactly these 122 bases from the cyclic Gale inequalities. Its bounded affine permutation is

$$
(4,7,6,9,8,11,10,12,14),
$$

of length four, so the source dimension is sixteen. The only deficient cyclic intervals are the four displayed nonbases. Their twist-index sets are respectively $\{5\},\{7\},\{9\},\{2\}$. Their union $\{2,5,7,9\}$ is a matroid basis. Formula (4) therefore gives fiber dimension zero at every point of the positive cell, not merely at generic points.

In particular, trying to arrange a common nonzero intersection of those four interval hyperplanes while keeping this positive matroid cannot produce a fiber jump. The quotient image has the full complex ambient $\operatorname{Gr}(4,8)$ and the cell maps birationally and locally isomorphically onto its smooth positive image. This does not establish that image's full recursive positive geometry: its relevant descendant normality is still a separate requirement.

The computation used exact finite sets and integer ranks under uv. It illustrates the all-rank theorem and does not replace its twist proof.

## Smooth image and exact interior

The affine-linear scheme product lemma in [the image-structure note](global-obstruction.md) applies on the maximal coefficient-rank locus. By (4), every positive point of a fixed cell lies in that locus. The source open cell is smooth, so its target image lies in the smooth real locus of its complex image closure; the projection is locally a submersion from an affine-space bundle. In particular the cell image is open in that real locus and has dimension

$$
\dim\Pi_{\mathcal M}-\dim U_{\mathcal M}.
$$

The positive fibers are convex and admit local sections. A partition of unity combines them to a global section, and straight-line interpolation within the fibers gives a deformation retraction of the positive source cell onto a copy of its image. Thus every positive-cell image is smooth and contractible in the whole corank-one tree family.

The [completed-graph theorem](corank-one-normality-route.md) gives $R_1$ for all complex image closures, independently of rank. The [Vietoris–Begle argument](rank-three-u-closure.md) uses only that condition, the closed-ball source, compact convex positive fibers, and the smooth open cell image. Therefore its interior conclusion now extends to every k with $n=k+5$:

$$
\operatorname{int}_{W(\mathbb R)}\Phi_Z(\Pi_{\geq0})
=\Phi_Z(\Pi_{>0}).
\tag{6}
$$

When the projection is birational, its positive-cell fibers are singletons. The stronger boundary conclusion also extends: the entire Euclidean boundary is the image of the source boundary, and the recursively regularized first-boundary pairs are precisely the dimension-preserving source-facet images. With positive-dimensional generic fibers, (6) still holds but source boundary points can map to the target interior; the stronger boundary assertion is not made in that case.

## Normality reduction in every rank

**Conditional theorem.** Let $n=k+5$ and let a positroid variety project birationally under positive external data. If its image and all image closures reached along chains of dimension-preserving source facets are normal, then its entire closed positive image pair is a positive geometry, with the transported source canonical form.

The proof is the same dimension induction as in the rank-three frontier note. Equation (6) and its birational boundary version identify the complete real pairs. The [pole-center theorem](positroid-pole-center.md) controls all poles and supplies unit source residues. Every normal positive-dimensional corank-one image has $H^0(W,\omega_W)=0$ by the completed-graph argument, giving uniqueness. Oriented zero-dimensional residues are inherited from the source. Every ingredient now holds in arbitrary rank.

Since $R_1$ is already proved, normality of the needed images is equivalent to $S_2$. This extends the finite rank-three reduction to a uniform corank-one reduction. It still leaves the image-depth problem, the assembly of the full amplituhedron from suitable image regions, and the higher-corank part of the original universal proposition unresolved.
