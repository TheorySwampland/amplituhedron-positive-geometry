# Rank-three fiber rigidity

Date: 2026-11-15. Scope: the corank-one case \((k,n,m)=(3,8,4)\). Status: complete case argument for constancy of the positive-cell fiber dimension, with geometric consequences; independent review pending. No novelty claim is made.

The later [positive-twist argument](twist-fiber-rigidity.md) extends this conclusion to every rank in the corank-one tree family and gives a uniform matroid formula. The present note retains the explicit rank-three polygon and antiparallel case analysis.

## Result

Let \(\Pi_{\mathcal M}^{>0}\) be any positive rank-three positroid cell, and let \(Z\) be any positive \(8\times7\) external matrix. The dimension of the fiber of

\[
\widetilde Z:\Pi_{\mathcal M}^{>0}\longrightarrow
\operatorname{Gr}(3,7)
\]

is constant throughout the cell and is determined by the positroid rank function. Thus the proposed mechanism of a fiber-dimension jump inside one positive source cell does not occur for \(k=3,n=8\).

More precisely, define

\[
U(C)=
\bigcap_{\substack{J\text{ cyclic interval}\\
r_{\mathcal M}(J)<\min(3,|J|)}}
\operatorname{colspan}(C_J).
\tag{1}
\]

Then \(\dim U(C)\) is constant on every positive rank-three positroid cell. The proof of this linear-algebra statement works for every number of labels. Its interpretation as the fiber direction for the present task uses the corank-one normalization at \(n=8\).

Every positive-cell image in this family is consequently a smooth, contractible semialgebraic manifold, open in the smooth real locus of its complex image closure. The map onto that image is a constant-rank submersion with convex fibers. This does not establish a frontier stratification, the recursive boundary pairs, or their canonical forms.

## Input from the previous route

After positive row scaling of \(Z\), the kernel vector can be chosen strictly alternating. For a fixed target representative, lifts have the form \(C+ua^{\mathsf T}\), \(u\in\mathbb R^3\). The [global obstruction route](global-obstruction.md#a-concrete-rank-drop-test-in-source-coordinates) proves that the fiber directions preserving the source positroid equations are exactly (1). Near a point of the positive cell, the remaining Plücker inequalities are strict, so its fiber is relatively open in this affine direction space.

The geometric description of nonnegative rank-three configurations used below appears in [Ardila–Rincón–Williams, *Positively oriented matroids are realizable*, Example 3.3](https://arxiv.org/html/1310.4159v3). A loop-free configuration either normalizes to points on a convex polygon boundary, or has an antiparallel pair whose two cyclic arcs lie in two planes. The argument below explains how these alternatives control (1), including parallel-column degenerations.

## Loop or line constraint

If \(C_i=0\), the singleton interval \(\{i\}\) contributes the zero subspace to (1). Therefore \(U(C)=0\).

Suppose next that a cyclic interval \(J\) has \(|J|\geq2\) and rank one. Its column span is a line \(L\), and \(U(C)\subseteq L\). There are only two possibilities:

* If every other deficient interval span contains \(L\), then \(U(C)=L\).
* Otherwise \(U(C)=0\).

This decision is matroidal. Choose a nonloop label \(i\in J\). For any other interval \(J'\),

\[
L\subseteq\operatorname{colspan}(C_{J'})
\quad\Longleftrightarrow\quad
r_{\mathcal M}(J'\cup\{i\})=r_{\mathcal M}(J').
\tag{2}
\]

In particular, two distinct line constraints force dimension zero. Both the existence of a rank-one interval and all containments in (2) are constant on the cell.

It remains to treat loop-free configurations with no rank-one interval of size at least two. Such configurations have no cyclically adjacent parallel columns.

## Parallel columns without a line constraint

Assume this remaining configuration has a parallel pair. We first show that the two columns must be antiparallel.

Suppose \(C_j=\lambda C_i\), with \(\lambda>0\), and cyclically rotate so \(i<j\). For \(i<r<j<s\), nonnegativity gives

\[
\det(C_i,C_r,C_s)\geq0,
\qquad
\det(C_r,C_j,C_s)
=-\lambda\det(C_i,C_r,C_s)\geq0.
\]

Hence all these determinants vanish. If each open arc between \(i\) and \(j\) contains a column not parallel to \(C_i\), choose such a column on each arc. The vanishing equations force every column on both arcs into the same plane through \(C_i\), contradicting rank three. Thus one open arc consists entirely of columns parallel to \(C_i\). This produces cyclically adjacent parallel columns, which were excluded. Therefore no positively proportional pair exists.

Choose an antiparallel pair \(C_j=-\lambda C_i\), \(\lambda>0\), and put \(L=\operatorname{span}(C_i)\). For \(i<r<s<j\), positivity gives

\[
\det(C_i,C_r,C_s)\geq0,
\qquad
\det(C_r,C_s,C_j)
=-\lambda\det(C_i,C_r,C_s)\geq0.
\]

Consequently the closed cyclic arc \([i,j]\) spans a plane \(H_1\) of dimension at most two. The complementary closed arc spans another such plane \(H_2\). Their union spans all columns, so rank three forces

\[
\dim H_1=\dim H_2=2,\qquad
H_1\ne H_2,\qquad
H_1\cap H_2=L.
\tag{3}
\]

Both closed arcs contain at least three labels, so each is itself a deficient rank-two interval in (1).

Any other deficient rank-two interval has its column span equal to either \(H_1\) or \(H_2\). Indeed, an interval containing a non-\(L\) column from both arcs must pass through one of the endpoint columns in \(L\); those three directions span dimension three. Thus a rank-two interval cannot cross the two planes in this way. There are no line constraints by assumption.

It follows that

\[
U(C)=H_1\cap H_2=L,\qquad \dim U(C)=1.
\tag{4}
\]

This case is recognized from the matroid by the existence of a parallel pair after excluding loops and deficient rank-one intervals. No metric or cross-ratio condition can change its fiber dimension.

## Simple configuration

The final case has no loops and no parallel columns. It lies in an open half-space. One direct justification is that a minimal positive dependence among rank-three columns has at most four terms. Four terms contradict positivity by taking the determinant with its first two columns. Three independent directions contradict positivity after adjoining a column outside their plane and taking an appropriate determinant. A two-term positive dependence would be an antiparallel pair, already excluded. Separation then gives a functional positive on every column.

Normalize by that functional and apply a row basis change, writing

\[
C_i=\lambda_i(1,p_i)^{\mathsf T},
\qquad
\lambda_i>0,\quad p_i\in\mathbb R^2.
\]

The points \(p_i\) are distinct and occur in cyclic order on the boundary of a full-dimensional convex polygon. The positive scalings do not change any column span.

A deficient rank-two interval contains at least three distinct collinear points of this polygon boundary. Such points lie on one supporting edge. Thus its column span is the homogeneous plane over that edge line. Let \(p\) be the number of distinct planes obtained from all deficient rank-two intervals.

Any three distinct edge-supporting lines of a convex polygon are not concurrent in the real projective plane. To see this including points at infinity, translate the polygon so the origin is interior and take its polar polygon. Its edge-supporting lines correspond to distinct vertices of the polar. Concurrency is equivalent to collinearity of the corresponding polar vertices. Three vertices of a convex polygon cannot be collinear, since the middle one would not be extreme.

Therefore the intersection of \(p\) distinct edge planes has dimension

\[
\boxed{\dim U(C)=\max(3-p,0).}
\tag{5}
\]

The number \(p\) is determined by the matroid. For deficient rank-two intervals \(J,J'\),

\[
\operatorname{colspan}(C_J)=\operatorname{colspan}(C_{J'})
\quad\Longleftrightarrow\quad
r_{\mathcal M}(J\cup J')=2.
\tag{6}
\]

Hence the equivalence classes of interval planes, and therefore (5), remain constant throughout the cell.

## Combinatorial rule

The proof yields the following finite rule using only \(\mathcal M\):

| Condition | Fiber dimension |
| --- | --- |
| A loop exists | \(0\) |
| A deficient rank-one interval exists | \(1\) if its line is contained in every deficient interval span; otherwise \(0\) |
| Neither of the above, but a parallel pair exists | \(1\) |
| The matroid is simple | \(\max(3-p,0)\), with \(p\) defined by (6) |

In the second row, containment is evaluated by (2). If there are several line constraints, the same rule automatically checks that they coincide.

This proves constancy on every positive rank-three cell, rather than only on generic points or a selected class of cells.

## Image consequence

Let \(S=\widetilde Z(\Pi_{\mathcal M}^{>0})\), and let \(W\) be its complex Zariski closure. Write \(d=\dim U(C)\), now independent of \(C\) in the cell.

The coefficient rank of the affine fiber system is \(3-d\) at every positive source point. Since the positive cell is Zariski dense in its positroid variety, this is the generic coefficient rank as well. Thus every point of \(S\) lies in the maximal-rank image locus treated by [the scheme product lemma](global-obstruction.md#product-structure-at-generic-coefficient-rank).

Locally on that target locus, the closed positroid projection domain is a product

\[
W_f\times\mathbb A^d.
\tag{7}
\]

Every point of the positive source cell lies in the smooth open positroid variety; see [Knutson–Lam–Speyer, Theorem 5.9](https://arxiv.org/abs/1111.3660). Smoothness of the product at the source point implies smoothness of \(W_f\) at its image. Restricting (7) to the positive cell gives an open subset of a real affine-space bundle. The projection is therefore a submersion and is open onto \(W_f(\mathbb R)\). In particular,

\[
\dim S=\dim\Pi_{\mathcal M}-d,
\]

and \(S\) is a smooth semialgebraic manifold, open in \(W(\mathbb R)\) along its image.

This statement does not mean that closures of different cell images are disjoint or that their frontiers are unions of entire cell images.

## Contractibility

The positive source cell is contractible. Its fiber over each point of \(S\) is a nonempty relatively open convex polyhedron in the affine fiber (7): the nonbasis equations are affine equalities, and every basis inequality is strict and affine-linear in the lift variables.

These fibers admit local continuous sections. In an affine-bundle trivialization, choose a point of the positive fiber over a base point; keeping its coordinates fixed remains positive in a sufficiently small neighborhood. The smooth manifold \(S\) is paracompact. Combine these local sections using a partition of unity and affine combinations inside the fibers. Convexity ensures that the resulting global section remains in the positive source cell.

Fiberwise straight-line interpolation from a point to this section stays inside the positive fiber. It gives a deformation retraction of the positive source cell onto a copy of \(S\). Since the source cell is contractible, \(S\) is contractible.

The affine charts here use target representatives compatible with the positive source orientation. All positive lifts of one target point induce the same orientation: its projective positive fiber is connected and avoids the projection hyperplane, as established in the vertex-chart argument. Thus the convex-fiber construction patches consistently.

## Exact illustration

The proof is geometric, not an enumeration. [The small exact script](rank-three/fiber.py) illustrates its principal cases and writes [the example data](rank-three/example.json). It compares two independently specified linear systems: all zero-Plücker fiber equations and all deficient cyclic-interval span constraints.

Run from the repository root:

~~~sh
uv run --with sympy==1.14.0 python research/tree-amplituhedron-positive-geometry/work/rank-three/fiber.py
~~~

The sample dimensions are:

| Configuration | Fiber dimension |
| --- | ---: |
| Simple polygon, no constrained edge | 3 |
| Simple polygon, one constrained edge | 2 |
| Simple polygon, two parallel constrained edges | 1 |
| Simple polygon, three constrained edges | 0 |
| Two-plane configuration with an antiparallel pair | 1 |

All ordered \(3\times3\) minors and all ranks are computed exactly over the rationals. The examples illustrate the theorem and do not substitute for its all-cell proof.

## Remaining obstruction

This closes the proposed interior rank-jump search at \(k=3,n=8\). Rank changes for a fixed larger positroid variety can still occur when the source approaches one of its boundary cells; the theorem concerns each cell with its own minimal positroid variety.

Subsequent work resolves the frontier and recursive-region identification for birational images through the [Vietoris–Begle theorem](rank-three-u-closure.md). The positive-twist argument excludes this interior fiber-jump mechanism in every rank of the corank-one tree family. Normality of the relevant image closures, gluing for positive-dimensional generic fibers, and higher-corank projections remain unresolved in general; smooth contractible cell images alone do not prove the full positive-geometry proposition.
