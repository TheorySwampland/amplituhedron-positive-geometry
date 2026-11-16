# Generic shadow normality in arbitrary corank

Date: 2026-11-15. Status: current derivation, independent review pending. A normal, rationally singular universal shadow gives normal, rationally singular quotient images for kernels in a nonempty Zariski-open set, in arbitrary corank. The generic-fiber argument includes geometric irreducibility and exclusion of extra components. It does not claim the conclusion for every positive external matrix.

Concrete source classes covered below are two disjoint nested rank chains, more generally Dynkin-shaped laminar rank systems, laminar systems satisfying a total-defect bound, and all dual-laminar supported-intersection systems. No birationality hypothesis is needed for these complex image-normality statements.

## General shadow criterion

Let $E=\mathbb C^n$, let $1\leq k$, $1\leq c$, and $k+c\leq n$. Let $\Pi\subset\operatorname{Gr}(k,E)$ be a nonempty irreducible projective variety. Define its reduced c-shadow

$$
\mathcal H_c=
\{W\in\operatorname{Gr}(k+c,E):
\text{some }V\in\Pi\text{ satisfies }V\subset W\}.
\tag{1}
$$

The incidence of $(V,W)$ is a Grassmann bundle over $\Pi$, so $\mathcal H_c$ is closed and irreducible.

**Theorem.** Suppose $\mathcal H_c$ is normal and has rational singularities. There is a nonempty Zariski-open set

$$
U\subset\operatorname{Gr}(c,E)
$$

such that, for every $K\in U$, the reduced quotient-image closure

$$
X_K=\overline{\{(V+K)/K:V\in\Pi,\ V\cap K=0\}}
\subset\operatorname{Gr}(k,E/K)
\tag{2}
$$

is irreducible, normal, and has rational singularities. Moreover it is exactly the entire scheme fiber of the shadow incidence over K, under the natural Grassmannian identification. Thus no extra fiber component is omitted.

The normality of the total incidence alone would not establish geometric irreducibility of its fibers. For example, an integral finite étale cover can have disconnected geometric fibers. The transverse-source argument below supplies the additional input.

## Transverse source and geometric generic fiber

Form the projective Grassmann bundle

$$
\mathcal J=\operatorname{Gr}_{\mathcal H_c}(c,\mathcal S)
=\{(K,W):K\subset W,\ W\in\mathcal H_c\},
\qquad
f:\mathcal J\longrightarrow S=\operatorname{Gr}(c,E).
\tag{3}
$$

It is irreducible, normal, and has rational singularities, because it is locally a product of $\mathcal H_c$ with a smooth Grassmannian.

Consider also

$$
T=\{(V,K)\in\Pi\times S:V\cap K=0\}.
\tag{4}
$$

This is a nonempty open set, and there is a morphism over S

$$
g:T\longrightarrow\mathcal J,\qquad
(V,K)\longmapsto(K,V+K).
\tag{5}
$$

It is dominant. Indeed, introduce the projective incidence of triples $(V,W,K)$ with $V\in\Pi$, $V\subset W$, and $K\subset W$. Its projection to $\mathcal J$ is surjective. For every witness pair $(V,W)$, the c-planes K complementary to V form a nonempty dense open subset of $\operatorname{Gr}(c,W)$. The resulting transverse open is exactly (4), with $W=V+K$. Its image is therefore dense.

The map f is dominant as well: a fixed $V\in\Pi$ is transverse to a general c-plane K. Write $\eta$ for the generic point of S and $F=\mathbb C(S)$. The fiber $T_\eta$ is a nonempty open subset of $\Pi_F$, hence geometrically integral. The induced map $T_\eta\to\mathcal J_\eta$ is dominant.

This forces $\mathcal J_\eta$ to be geometrically integral. One way to see the geometric assertion is to choose affine opens on which dominance is an injection of coordinate rings, then extend scalars to an algebraic closure of F. Flatness of that field extension preserves the injection, and the source ring stays a domain because $T_\eta$ is geometrically integral. The target ring therefore stays a domain. Equivalently, a dominant rational image of a geometrically integral variety is geometrically integral in characteristic zero.

The constructible set $g(T)$ contains a dense open subset $O\subset\mathcal J$. Its generic fiber is dense in $\mathcal J_\eta$. This open will later identify the whole general fiber with the actual quotient image.

## Rational singularities of the retained fibers

Choose a projective resolution

$$
\rho:\widetilde{\mathcal J}\longrightarrow\mathcal J.
$$

Rational singularities give

$$
\mathcal O_{\mathcal J}\simeq R\rho_*\mathcal O_{\widetilde{\mathcal J}}.
\tag{6}
$$

After shrinking S, the following hold simultaneously.

* The map $\mathcal J\to S$ is flat, by [generic flatness, Stacks Tag 052A](https://stacks.math.columbia.edu/tag/052A).
* The map $\widetilde{\mathcal J}\to S$ is smooth. Its generic fiber is regular by localization of the regular total space; in characteristic zero it is smooth over F. The nonsmooth locus is closed, and its image is proper closed because this morphism is proper. Remove that image. The regular-to-smooth implication is [Stacks Tag 0B8X](https://stacks.math.columbia.edu/tag/0B8X).
* The fibers of both spaces are geometrically integral. Their generic fibers are geometrically integral, since the resolution is birational on the generic fiber. Geometric irreducibility and geometric reducedness spread after shrinking by [Tags 0559](https://stacks.math.columbia.edu/tag/0559) and [0578](https://stacks.math.columbia.edu/tag/0578).
* The isomorphism locus of $\rho$ meets every fiber densely, and so does O. Apply [Tag 054X](https://stacks.math.columbia.edu/tag/054X) to the complements of these generic-fiber-dense open sets. The corresponding upstairs complement may be treated the same way.

For a retained complex point $s\in S$, the map $\rho_s$ is therefore a proper birational map from a smooth integral variety to the integral scheme $\mathcal J_s$. It is an isomorphism over a dense open set.

The restriction of (6) to s is derived base change, not an assertion based only on the cohomology of set-theoretic fibers. Since S is smooth, local parameters at s form a regular sequence. Flatness over S makes their pullbacks regular sequences on both $\mathcal J$ and $\widetilde{\mathcal J}$. The associated Koszul complex shows the base-change square is Tor independent. [Stacks Tag 08IB](https://stacks.math.columbia.edu/tag/08IB) therefore gives

$$
\mathcal O_{\mathcal J_s}
\simeq R\rho_{s*}\mathcal O_{\widetilde{\mathcal J}_s}.
\tag{7}
$$

In particular, $\rho_{s*}\mathcal O=\mathcal O_{\mathcal J_s}$. On an affine open of $\mathcal J_s$, the right-hand side is the ring of regular functions on an open part of the smooth integral resolution, and is integrally closed. Thus $\mathcal J_s$ is normal. The higher direct images in (7) vanish, so it has rational singularities.

This proves the claimed good singularities on a nonempty base open. It does not require a blanket assertion that every fiber of a rationally singular total space is rationally singular.

## Equality with the actual image

For retained K, the scheme fiber $\mathcal J_K$ is integral, and $O_K$ is dense in it. By construction,

$$
O_K\subset g(T_K)\subset\mathcal J_K.
$$

Under

$$
\{W\in\operatorname{Gr}(k+c,E):K\subset W\}
\cong\operatorname{Gr}(k,E/K),
$$

the middle set is precisely the ordinary image in (2). Taking its closure therefore gives the entire fiber. The fiber is already reduced and normal by (7), so this is equality of the stated reduced image with the scheme fiber, not merely a component selection.

The density step is indispensable. Special kernels can create additional shadow-fiber components or lose transverse witnesses on a component. The theorem removes such kernels; it does not declare them harmless.

## Dynkin rank source

Let $\mathcal L$ be a laminar family of coordinate subsets with rank bounds $r_A$, and suppose

$$
\Pi=\{V\in\operatorname{Gr}(k,E):
\operatorname{rank}(V|_A)\leq r_A\ (A\in\mathcal L)\}
\tag{8}
$$

is nonempty. The whole rank locus is intended, not an arbitrarily selected component. It is irreducible by the compatible-kernel incidence in [laminar-shadow-normality.md](laminar-shadow-normality.md).

Normalize the defects $e_A=|A|-r_A$ as in that note so that

$$
e_A\geq\sum_{B\text{ child of }A}e_B.
\tag{9}
$$

The rooted graph has a vertex for each A and a central vertex 0, arrows from each child to its parent, and arrows from maximal sets to 0.

**Corollary.** If this graph is a finite Dynkin diagram, then (2) is normal with rational singularities for all K in a nonempty Zariski-open set, for every allowed c.

To prove it, choose a frame of $W\in\operatorname{Gr}(k+c,E)$ and put $F=W^*$. A k-plane $V\subset W$ is represented by its c-dimensional annihilator $L\subset F$. The source rank bound is exactly

$$
\dim\ker(E_A\longrightarrow F/L)\geq e_A.
\tag{10}
$$

The compatible kernel subspaces have dimensions $e_A$, as before. Hence the universal c-shadow is modeled by the one-step quiver incidence with

$$
\alpha_A=|A|,\quad\beta_A=e_A,
\qquad
\alpha_0=k+c,\quad\beta_0=c.
\tag{11}
$$

For a Dynkin quiver the irreducible one-step image is an orbit closure and is normal with rational singularities by [Lőrincz–Weyman, Theorem 3.6](https://arxiv.org/html/1801.00193v1). That theorem places no restriction that the central subspace have dimension one.

Restrict the internal arrows to jointly injective tuples and fix them to the coordinate inclusions. The change-of-basis action has algebraic local sections on this open injection locus, giving a local product with the fixed-inclusion slice. Adding unconstrained columns and taking the full-row-rank frame quotient preserves and descends normality and rational singularities. These are exactly the geometric steps proved in the laminar note; replacing the central line by a c-plane changes none of them. Thus $\mathcal H_c$ satisfies the general shadow criterion.

Two disjoint nested chains always give a type A graph. Therefore their generic quotient images are normal and rationally singular in every corank. Three disjoint unconstrained blocks give type $D_4$ and are also included. Longer branched presentations qualify when their actual graph is Dynkin.

An exact presentation is required. A crossing source cannot be treated as Dynkin by duplicating shared coordinate columns and then imposing arbitrary equality relations.

## A defect bound beyond Dynkin

There is a second sufficient condition that permits arbitrary branching. Put

$$
E_{\mathcal L}=\sum_{A\text{ maximal}}e_A.
$$

**Corollary.** If $E_{\mathcal L}\leq c+1$, the universal c-shadow of (8) is normal with rational singularities. Consequently its quotient images have these properties for generic K.

The mixed Bott inequality and telescoping calculation in [laminar-shadow-normality.md](laminar-shadow-normality.md#telescope-through-the-tree) remain unchanged at all noncentral vertices. Write $\lambda_A$ for the outgoing partitions and

$$
L_0=\sum_{A\text{ maximal}}\ell(\lambda_A)\leq E_{\mathcal L}.
$$

For any surviving summand, they give

$$
\sum_A(|\lambda_A|-j_A)\geq L_0.
\tag{12}
$$

Every nontrivial surviving decoration reaches a maximal block. At the central $\operatorname{Gr}(c,k+c)$, the factor is $S_\mu Q^*$ with $\mu_1\leq L_0$. Its Bott weight is

$$
(-\mu_k,\ldots,-\mu_1,\underbrace{0,\ldots,0}_{c}).
$$

The shifted entries from the first block are $c+i-1-\mu_i$; the final block consists of $0,\ldots,c-1$. Nonzero cohomology requires each index i to satisfy either

$$
\mu_i\geq c+i
\quad\text{or}\quad
\mu_i\leq i-1.
\tag{13}
$$

If there are p rows of the first kind, the cohomology degree is $h=cp$: each such row crosses all c final entries. For nonzero $\mu$, regularity forces $\mu_1\geq c+1$.

Since $\mu_1\leq L_0\leq c+1$, a nontrivial surviving summand has $L_0=\mu_1=c+1$ and $p=1$. Therefore its total homological degree is, by (12),

$$
\sum_A|\lambda_A|-\sum_Aj_A-h\geq(c+1)-c=1.
\tag{14}
$$

If $E_{\mathcal L}\leq c$, every nontrivial central factor is acyclic instead. In both cases, the geometric Koszul complex has no negative term and its only degree-zero contribution is the ambient coordinate ring. The same coordinate-ring surjectivity and higher direct-image argument as in the laminar note proves normality and rational singularities of the complete affine shadow. The jointly injective slice and frame quotient give the assertion for $\mathcal H_c$.

The defect condition is sufficient, not necessary. It is evaluated on a chosen exact normalized laminar presentation, after discarding redundant constraints such as the whole-ground rank-k bound.

## Every dual-laminar source

Suppose instead that the source is defined by supported-intersection lower bounds on a laminar family:

$$
\Pi=\{V\in\operatorname{Gr}(k,E):
\dim(V\cap E_A)\geq s_A\ (A\in\mathcal L)\}.
\tag{15}
$$

Assume it is nonempty. Put $d=n-k-c$ and $r_A=|A|-s_A$, and for each m define

$$
P_m=\{U\in\operatorname{Gr}(m,E^*):
\operatorname{rank}(U|_A)\leq r_A\ (A\in\mathcal L)\}.
\tag{16}
$$

Under annihilators, $\Pi=P_{d+c}$. The universal c-shadow is exactly the dual of $P_d$.

Here is the required extension argument. Let $U\in P_m$ with $m<d+c$. Retain the maximal sets saturated at U, meaning $\operatorname{rank}(U|_A)=r_A$. They are disjoint. The allowable extending-vector space is

$$
T_U=\{v\in E^*:v|_A\in U|_A
\text{ on every maximal saturated }A\}.
$$

It contains U, and

$$
\dim T_U=n-\sum_A(|A|-r_A)\geq d+c.
\tag{17}
$$

The last inequality follows by restricting any fixed member of $P_{d+c}$ to the disjoint saturated blocks and to their complement. A vector of $T_U\setminus U$ extends U by one dimension without violating any bound: smaller saturated blocks inherit the restriction, and an unsaturated bound can increase by at most one. Iterate to extend U to a member of $P_{d+c}$.

Thus every d-plane in $P_d$ extends, including all rank-degenerate ones. A $(k+c)$-plane W contains a source V exactly when $W^\perp$ belongs to $P_d$. This proves the asserted equality of shadows.

The laminar source corollary in [laminar-shadow-normality.md](laminar-shadow-normality.md#laminar-source-corollary) makes $P_d$ normal with rational singularities. Bounds $r_A>d$ are harmless redundant constraints when proving this lower-rank normality; the augmentation argument uses the original bounds. The case $d=0$ is immediate.

The general shadow criterion now gives:

**Dual corollary.** Every source with an exact dual-laminar presentation (15) has normal, rationally singular quotient-image closures for generic kernels of every allowed dimension c.

For a positroid, this condition may be checked by an exact laminar rank presentation of its dual matroid. Direct and dual laminarity are distinct conditions. Neither is inferred from the presence of only a few displayed rank equations.

## Real quantifier and finite recursion

When the source data are defined over $\mathbb R$, the good kernel open may be replaced by its intersection with its complex conjugate. The resulting nonempty open is defined over $\mathbb R$. Pull it back along the regular kernel map on full-rank external matrices

$$
\operatorname{Mat}_{n\times(n-c)}^{\mathrm{full\ rank}}
\longrightarrow\operatorname{Gr}(c,n).
$$

This gives a nonempty real Zariski-open set of external data. Strictly positive ordered maximal minors describe a nonempty Euclidean-open subset of the real full-rank matrix space, so this set is Zariski dense and meets the good open.

For finitely many source varieties, intersect their good opens. The intersection remains nonempty. Consequently all image-normality and rational-singularity conclusions for a finite verified descendant list hold simultaneously on one nonempty real Zariski-open set.

This matches the original exploration's generic-positive-data quantifier. It does not improve to every positive matrix merely because the exceptional set misses a chosen positive example. In corank one, the additional diagonal-torus transitivity gives the stronger all-full-support statement already proved elsewhere.

## Scope for positive geometry

These theorems supply complex normality and rational singularities. For a birational positroid source, rational singularities and rationality also supply the top-form uniqueness condition in [higher-corank-birational.md](higher-corank-birational.md). Its actual-interior or positive singular-locus hypothesis still needs proof, as does coverage of every required descendant by the chosen source classes.

The nine-point mixed middle source itself has two disjoint chains, $34\subset2345$ and $789$, so the theorem applies in corank two. Its top ambient normality was already known from its physical-divisor description. The new use is in exact lower source presentations and in taking one common generic external-data open across their finite recursion. No full positive-geometry theorem for that middle tile is claimed here.
