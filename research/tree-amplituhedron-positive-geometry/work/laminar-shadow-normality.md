# Laminar shadow normality

Date: 2026-11-15. Status: new uniform derivation, independent review pending. This note extends the [disjoint-block theorem](separated-descendant-normality.md) to arbitrary laminar coordinate-rank constraints, with unrestricted nesting and branching. Every full-support corank-one image of such a source is normal and has rational singularities. The main new step is a mixed Bott inequality at each internal vertex of the rank tree; it makes the geometric-complex estimate telescope to the one-dimensional central witness.

The theorem supplies a sufficient normality class for separated-facet descendants. It does not assert that all such descendants are laminar, or that arbitrary crossing rank conditions can be replaced by a laminar presentation.

## Statement

Let $E=\mathbb C^n$ and $1\leq k<n$. A family $\mathcal L$ of coordinate subsets is **laminar** if any two members are disjoint or one contains the other. Choose bounds $0\leq r_A\leq\min(k,|A|)$ and put

$$
\Pi_{\mathcal L}
=\{V\in\operatorname{Gr}(k,E):
\operatorname{rank}(V|_A)\leq r_A
\text{ for all }A\in\mathcal L\}.
\tag{1}
$$

Assume this locus is nonempty, and use its reduced structure. For every line $K\subset E$ with all coordinate entries nonzero, the reduced image closure

$$
X_K=\overline{\{(V+K)/K:
V\in\Pi_{\mathcal L},\ K\not\subset V\}}
\subset\operatorname{Gr}(k,E/K)
\tag{2}
$$

is irreducible, normal, and has rational singularities.

The conclusion includes all rank degenerations and makes no assumption about the generic source fiber dimension. The kernel is one dimensional throughout; arbitrary $n$ in this statement does not mean arbitrary external corank.

## Normalize the rank tree

Order $\mathcal L$ by inclusion. Each nonmaximal member has a unique parent, and the children of a member $A$ are pairwise disjoint. Write

$$
a_A=|A|,\qquad e_A=a_A-r_A.
$$

Process the family from its leaves toward its roots, replacing each bound by

$$
r_A\ \longleftarrow\
\min\left(r_A,
a_A-\sum_{B\text{ child of }A}a_B
+\sum_{B\text{ child of }A}r_B\right).
\tag{3}
$$

This does not change (1). The rank on $A$ is bounded by the sum of its children's ranks plus the number of remaining coordinate columns. After this normalization,

$$
e_A\geq\sum_{B\text{ child of }A}e_B.
\tag{4}
$$

The bound remains nonnegative. Redundant constraints and vertices with zero defect can be retained; neither causes a problem in the argument.

For a linear map $N:E\to\mathbb C^k$, the conditions $\dim\ker(N|_A)\geq e_A$ are equivalent to the existence of compatible subspaces

$$
R_A\subset E_A\cap\ker N,\qquad
\dim R_A=e_A,\qquad
\bigoplus_{B\text{ child of }A}R_B\subset R_A.
\tag{5}
$$

Choose these from the leaves upward. The child subspaces form a direct sum because their coordinate supports are disjoint. Equation (4) permits extending their sum to dimension $e_A$ inside the parent kernel. This proves the equivalence at every rank-degenerate point.

The parameter space of the compatible subspaces in (5), before imposing the kernel condition, is an iterated Grassmannian bundle. At a parent, choose an $(e_A-\sum_B e_B)$-plane in $E_A/\bigoplus_B R_B$. It is smooth and irreducible. Requiring $N$ to annihilate the subspaces at the maximal blocks is a vector-bundle condition over that parameter space. Its proper image is the entire affine rank locus. Restricting to total row rank $k$ and taking the row-frame quotient proves that (1) is irreducible.

## Universal shadow and quiver incidence

Let

$$
\mathcal H=\{W\in\operatorname{Gr}(k+1,E):
\text{some }V\in\Pi_{\mathcal L}\text{ satisfies }V\subset W\}.
\tag{6}
$$

The flag incidence is a projective bundle over $\Pi_{\mathcal L}$, so $\mathcal H$ is closed and irreducible. Choose a frame of $W$, put $F=W^*\simeq\mathbb C^{k+1}$, and write the coordinate restriction maps as $M_A:E_A\to F$.

A hyperplane $V\subset W$ corresponds to an annihilator line $\ell\subset F$. Its rank bound on $A$ is equivalent to

$$
\dim\ker(E_A\xrightarrow{M_A}F/\ell)\geq e_A.
\tag{7}
$$

By the same construction as (5), this is equivalent to compatible subspaces $R_A$ of dimensions $e_A$, with $M_A(R_A)\subset\ell$.

Introduce a vertex for every $A\in\mathcal L$ and one central vertex $0$. Draw arrows from a child to its parent, and from each maximal block to $0$. The graph is an arbitrary rooted tree, possibly with many branches at many vertices. Its ambient and subrepresentation dimensions are

$$
\alpha_A=a_A,\qquad\beta_A=e_A,
\qquad\alpha_0=k+1,\quad\beta_0=1.
\tag{8}
$$

At a block vertex put $\gamma_A=\alpha_A-\beta_A=r_A$; at the central vertex put $\gamma_0=k$. Allow all quiver arrows to vary for the moment. The ordinary one-step incidence is a vector bundle $Z$ over

$$
\mathcal B=\prod_{v}\operatorname{Gr}(\beta_v,\alpha_v).
$$

It consists of representations preserving a chosen collection of subspaces of dimensions $\beta_v$. The projection $q:Z\to\operatorname{Rep}(Q,\alpha)$ is proper, and $Z$ is smooth and irreducible. We will prove that its entire affine image is normal with rational singularities. No finite-orbit or Dynkin assertion will be used.

## Mixed Bott inequality

Let $R,Q$ denote the tautological and quotient bundles on $\operatorname{Gr}(e,e+r)$. Let $\lambda$ have at most $e$ parts and $\nu$ have at most $r$ parts. Suppose

$$
q=\nu_1\leq e,
$$

with $q=0$ when $\nu=0$. If $S_\lambda R\otimes S_\nu Q^*$ has nonzero cohomology, that cohomology is in a single degree $j$, and

$$
|\lambda|-j\geq
\max(0,\ell(\lambda)-q).
\tag{9}
$$

Here is an elementary Bott proof with the bundle conventions fixed. The weight is $(-\nu_r,\ldots,-\nu_1,\lambda_1,\ldots,\lambda_e)$. After adding the decreasing staircase, the entries of its left block, indexed in reverse order, are

$$
a_t=e+t-1-\nu_t\quad(1\leq t\leq r),
$$

and those of its right block are

$$
b_i=\lambda_i+e-i\quad(1\leq i\leq e).
$$

Each block is internally strictly ordered. Nonzero cohomology means no left entry equals a right entry. The cohomology degree counts precisely the cross inversions:

$$
j=\sum_i p_i,\qquad
p_i=\#\{t:a_t<b_i\}.
\tag{10}
$$

All entries are nonnegative because $a_t\geq e-q\geq0$. Below $b_i$ there are exactly $e-i$ other right entries. Distinctness therefore gives

$$
p_i+(e-i)\leq b_i,\qquad p_i\leq\lambda_i.
\tag{11}
$$

If $i>q$ and $\lambda_i>0$, this inequality is strict. Set $d=e-q$. If $b_i<d$, there are no left entries below $b_i$, so $p_i=0<\lambda_i$. If $b_i\geq d$, the $d$ integers $0,\ldots,d-1$ contain no left entry and at most $e-i<d$ right entries. At least one slot below $b_i$ is unoccupied. Thus $p_i+(e-i)\leq b_i-1$, again giving $p_i\leq\lambda_i-1$. Summing over the $\max(0,\ell(\lambda)-q)$ positive rows with $i>q$ proves (9).

One further observation will prevent a decoration from disappearing before reaching the central vertex. If $\lambda=0$ and $\nu\ne0$ with $\nu_1\leq e$, the left entry $a_1=e-\nu_1$ repeats one of the right entries $0,\ldots,e-1$. Hence

$$
S_0R\otimes S_\nu Q^*
\text{ is acyclic whenever }0<\nu_1\leq e.
\tag{12}
$$

The cases $e=0$ or $r=0$ are included by omitting the corresponding empty block. When $r=0$, $\nu=0$ and the Grassmannian is a point; (9) reduces to $|\lambda|\geq\ell(\lambda)$.

## Telescope through the tree

For each arrow $A\to\operatorname{parent}(A)$, choose a Cauchy partition $\lambda_A$. Its rows are bounded by $e_A$ and its columns by the quotient dimension at the head. At a noncentral vertex $A$, the outgoing factor is $S_{\lambda_A}R_A$. Decomposing the incoming tensor product gives factors $S_{\nu_A}Q_A^*$, where $\nu_A$ occurs in the Littlewood–Richardson product of the $\lambda_B'$ for the children $B$ of $A$.

Write $l_A=\ell(\lambda_A)$. The first-row bound in a Littlewood–Richardson product and (4) give

$$
(\nu_A)_1\leq\sum_{B\text{ child of }A}l_B
\leq\sum_{B\text{ child of }A}e_B
\leq e_A.
\tag{13}
$$

Thus the mixed inequality applies at every block vertex. If its nonzero cohomology degree is $j_A$, then

$$
|\lambda_A|-j_A
\geq l_A-(\nu_A)_1
\geq l_A-\sum_{B\text{ child of }A}l_B.
\tag{14}
$$

Summing over the entire forest cancels every nonmaximal length:

$$
\sum_A(|\lambda_A|-j_A)
\geq\sum_{A\text{ maximal}}l_A.
\tag{15}
$$

At the central vertex the Grassmannian is $\mathbb P^k$. Its factor is $S_\mu Q_0^*$, where $\mu$ occurs in the product of $\lambda_A'$ over the maximal blocks. Thus

$$
\mu_1\leq\sum_{A\text{ maximal}}l_A.
$$

For nonzero $\mu$, the Bott calculation on $\mathbb P^k$ gives, whenever its cohomology survives,

$$
h\leq\mu_1-1
\leq\sum_{A\text{ maximal}}l_A-1.
\tag{16}
$$

For completeness, the shifted weight entries are $i-\mu_i$ and a final zero. If they are distinct, $h=\#\{i:\mu_i>i\}$; nonzero $\mu$ requires $\mu_h\geq h+1$.

Every nontrivial surviving decoration reaches a maximal block. Otherwise, choose a nonzero arrow partition highest in the tree whose parent has zero outgoing partition. Its parent has nonzero incoming Littlewood–Richardson partition, so (12) kills the summand. Consequently a surviving nontrivial decoration has $\mu\ne0$ at the central vertex, and (16) applies.

If the total exterior degree is $t=\sum_A|\lambda_A|$ and total cohomology degree is $j=h+\sum_Aj_A$, equations (15)–(16) prove

$$
t-j\geq1
\qquad\text{for every nontrivial surviving summand.}
\tag{17}
$$

This strict inequality is independent of the number of branches or their lengths. The condition needed at an internal vertex is the defect inequality (4), not positivity of a Dynkin quadratic form.

## Affine image normality

Let $P$ be the polynomial coordinate ring of the quiver representation space. The dual quotient bundle of the incidence $Z$ is

$$
\xi=\bigoplus_{A\to\operatorname{parent}(A)}
R_A\otimes Q_{\operatorname{parent}(A)}^*.
$$

The vector-bundle Koszul construction gives a complex for the proper derived pushforward with homological terms

$$
F_d=\bigoplus_{j\geq0}
H^j(\mathcal B,\bigwedge^{d+j}\xi)
\otimes P(-d-j).
\tag{18}
$$

The bundle convention, Cauchy decomposition, and geometric complex are the general construction in [Lőrincz–Weyman, Section 2, equations (2)–(3) and Theorem 2.2](https://arxiv.org/html/1801.00193v1). The new calculation above supplies its strict degree bound for this class of arbitrary trees.

By (17), the only contribution in nonpositive homological degree is the trivial exterior summand. Therefore

$$
F_d=0\quad(d<0),\qquad F_0=P.
\tag{19}
$$

Exactly as in the [disjoint-block argument](separated-descendant-normality.md#coordinate-ring-and-rational-singularity), this proves both

$$
P\twoheadrightarrow\Gamma(Z,\mathcal O_Z),\qquad
R^i q_*\mathcal O_Z=0\quad(i>0).
\tag{20}
$$

The first map identifies the reduced image coordinate ring with $\Gamma(Z,\mathcal O_Z)$, which is integrally closed because $Z$ is smooth and integral. The image is therefore normal. The proper map from smooth $Z$ satisfies $\mathcal O_Y\simeq Rq_*\mathcal O_Z$, so [Kovács's rational-singularity criterion, Theorem 1](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs__A_characterization_of_rtl_singularities.pdf) proves rational singularities of the image. No birational incidence assumption is required.

In particular, this is an image theorem and not merely a theorem about the normalization of an image.

## Fix the coordinate inclusions

The internal arrows of the quiver must now be the coordinate inclusions $E_B\hookrightarrow E_A$. At every block vertex restrict the tuple of incoming internal arrows to the open locus where

$$
\bigoplus_{B\text{ child of }A}E_B\longrightarrow E_A
\text{ is injective.}
\tag{21}
$$

This is **joint** injectivity. Separate injectivity of each child arrow would allow their images to intersect and would not model disjoint coordinate children.

The product of general linear groups at the block vertices acts transitively on the space of these tuples of injections. To construct the change of basis, choose bases at the leaves, extend their images jointly to a basis at each parent, and continue upward. On matrix-minor charts these basis and complement choices are algebraic, providing local sections of the orbit map. Thus the quiver incidence image over this open injection space is locally the product of that smooth space with the slice where all internal arrows are the specified coordinate inclusions.

Normality and rational singularities descend through this product to the fixed-inclusion slice. By (5)–(7), the slice is exactly the affine universal shadow for the prescribed laminar rank constraints, with every rank degeneration included. Adding unconstrained coordinate columns gives a free affine factor. Restricting to total row rank $k+1$ and quotienting its frame bundle proves normality and rational singularities of $\mathcal H$.

This step uses an open homogeneous slice with local product structure; it is not a normality assertion for arbitrary closed linear sections.

## Fix the external kernel

Form the projective bundle

$$
\mathcal J=\mathbb P(\mathcal S_{\mathcal H})
=\{(K,W):K\subset W,\ W\in\mathcal H\}.
$$

It is irreducible, normal, and has rational singularities. All coordinate-rank conditions are preserved by diagonal coordinate rescaling. Restricting to lines $K$ of full coordinate support and normalizing their last coordinate therefore gives

$$
\mathcal J^\circ\simeq
(\mathbb C^*)^{n-1}\times\mathcal H_{K_0},
\qquad K_0=\mathbb C(1,\ldots,1).
\tag{22}
$$

The product is explicit: apply the inverse diagonal matrix with diagonal $(k_1,\ldots,k_{n-1},1)$ to $W$. The full-support fibers $\mathcal H_K$ inherit irreducibility, normality, and rational singularities.

Under $\{W:K\subset W\}\simeq\operatorname{Gr}(k,E/K)$, the fiber $\mathcal H_K$ equals (2). One inclusion comes from $W=V+K$ for a transverse witness. For the other, transverse witness lines are dense in $\mathbb P(W)$ for every $W$ with a witness $V\subset W$. Their condition is torus invariant, so the product (22) transports the density to every full-support kernel fiber. This proves the equality of reduced closures and finishes the theorem.

## Laminar source corollary

The same argument proves normality and rational singularities of the laminar rank locus (1) itself, without a positroid hypothesis. Use a central vector space of dimension $k$ and put $\beta_0=0$ instead of one. The root incidence condition now requires each $R_A$ to map to zero. The central Grassmannian is a point, so its cohomology degree is zero. The telescoping inequality (15) gives

$$
t-j\geq\sum_{A\text{ maximal}}l_A\geq1
$$

for every nontrivial surviving decoration, since the same argument (12) forces it to reach a maximal block. Thus (19)–(20) hold again. The jointly injective slice and row-frame quotient give the asserted source normality and rational singularities.

This corollary is useful when a source is described dually by lower bounds on intersections with a laminar family of coordinate subspaces. It supplies normality of the lower-rank laminar variety used in a fixed-hyperplane incidence; the separate question of extending a lower-dimensional plane must still be justified.

## Use in separated-facet recursion

For $n=k+5$, every positive external matrix has a full-support kernel line. Consequently any required positroid descendant with an exact laminar coordinate-rank presentation has a normal complex image for every positive external matrix. Together with the [uniform source-to-image reduction](twist-fiber-rigidity.md), this removes its ambient normality obstruction. A closed recursion consisting entirely of such descendants is therefore sufficient for full positive geometry of its birational parent image.

The theorem contains the prior disjoint-block and two-chain normality classes, but its new content includes arbitrary branching and arbitrary many nested chains. Concrete new branched rank-four examples and the compatible-inclusion geometry are developed in [the laminar incidence note](laminar-dynkin-incidence.md). The proof here does not restrict them to Dynkin graphs.

The [local rank-four boundary computation](rank-four/separated-boundary.json) supplies the following four actual thirteen-dimensional descendants of $\operatorname{rank}C_{34}\leq1$, $\operatorname{rank}C_{789}\leq2$. Each row gives a complete laminar rank presentation, and each source projection is birational:

| Rank presentation | Branch |
| --- | --- |
| $r(34)\leq1$, $r(89)\leq1$, $r(123489)\leq3$ | The first two blocks are children of the third. |
| $r(34)\leq1$, $r(789)\leq2$, $r(1234789)\leq3$ | The two original gaps are children of the larger block. |
| $r(34)\leq1$, $r(78)\leq1$, $r(345678)\leq3$ | Reflection of the first presentation. |
| $r(34)\leq1$, $r(789)\leq2$, $r(3456789)\leq3$ | Reflection of the second presentation. |

Their image normality now follows uniformly, with no image equations or chart computation. This is an application to actual separated-facet boundary needs, rather than only to abstract laminar rank systems.

## First crossing obstruction

The same local computation contains the thirteen-dimensional birational source

$$
r(34)\leq1,\qquad
r(567)\leq2,\qquad
r(789)\leq2,\qquad
r(56789)\leq3,
\tag{23}
$$

with affine permutation $[6,8,4,10,7,11,9,12,14]$ and 92 bases. This source is intrinsically outside the laminar class, not merely displayed in an inconvenient presentation. At its generic point, $567$ and $789$ are circuits with closures exactly $567$ and $789$. They intersect in label $7$, and neither closure contains the other. The circuit-closure criterion in [Fife–Oxley, *Laminar Matroids*, Theorem 1.1](https://www.math.lsu.edu/~oxley/LaminarMatroids_revised.pdf) therefore excludes a laminar presentation of its matroid under any coordinate relabeling.

An exact laminar rank presentation of this source would force its generic matroid to be laminar: a $k$-subset is allowed precisely when it satisfies the block capacities, since its coordinate $k$-plane then belongs to the rank locus. Irreducibility makes every such allowed coordinate minor generically nonzero. Thus the matroid obstruction genuinely rules out direct application of the theorem to (23).

Geometrically, the issue is already visible in the attempted kernel flag. The blocks $567$ and $789$ share a coordinate, so their chosen kernel subspaces need not have a direct sum. Their common coordinate inclusions form a diagram with overlap and a compatibility relation, rather than the open joint-injection tree of (21). A new incidence model or a different normality proof is required. This is not evidence that the image of (23) is nonnormal.

More generally, the appearance of a crossing pair alone is insufficient to prove an intrinsic obstruction: a different laminar presentation can sometimes exist. The explicit circuit witness above is what separates this case from a mere choice of notation.

The full higher-rank separated-facet recursion remains open until every actual required descendant is covered by this theorem, another normality model, or a justified geometric reduction.
