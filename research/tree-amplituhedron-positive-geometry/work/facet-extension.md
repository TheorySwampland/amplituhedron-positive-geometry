# Extension from canonical facet forms

For the tree amplituhedron, the remaining positive-geometry problem can be reduced to its actual oriented facet pairs. Once those pairs satisfy the full recursive axioms, their forms glue and lift uniquely to the ambient Grassmannian. This note proves the reduction; it does not assume that the required facet hypotheses are already known for general $k,n$.

Status: complete derivation at the stated hypotheses, 2026-11-15; independent review pending. The reduction strengthens [the earlier dualizing-sheaf formulation](base-reduction.md#gluing-formulation).

## Geometric hypothesis

Let $X$ be a smooth irreducible projective real variety of complex dimension $d\geq2$. Let $S\subset X(\mathbb R)$ be a compact, full-dimensional, regular closed semialgebraic region with an oriented smooth interior. Let

\[
D=D_1\cup\cdots\cup D_r
\]

be its nonempty reduced algebraic boundary, with $r\geq1$. Assume:

1. Every $D_i$ is normal.
2. At the generic point of every codimension-two intersection component $W\subset X$, the components $D_i$ containing $W$ are smooth and pairwise transverse.
3. Every actual facet pair $(D_i,S_i)$ is a positive geometry with the orientation induced from $S$ and with the original boundary conventions.
4. $H^0(X,\omega_X)=H^1(X,\omega_X)=0$.

For clarity, the regularized region $S_i$ is the one in the boundary definition. It is not replaced by the entire set $D_i(\mathbb R)\cap S$, which can contain lower-dimensional appendages.

**Proposition.** Under these assumptions, $(X,S)$ is a positive geometry.

The facets in assumption 3 must already satisfy their entire recursive axioms. Merely constructing their top forms or proving positivity of their unoriented regions is insufficient.

## Where a facet form can have a pole

Write $\eta_i=\Omega(D_i,S_i)$. Its poles are simple and supported on its actual codimension-one boundary components.

Any such boundary component is contained in some $D_i\cap D_j$, $j\ne i$. Indeed, at a real point smooth on $D_i$ and outside the other $D_j$, a small ambient ball is divided by $D_i$ into two chambers. The global boundary has no point in either chamber, so membership in the interior of $S$ is constant on each chamber. At a point of the actual facet one side is selected, and the neighboring divisor patch is facet interior. It cannot be a boundary of $S_i$. The singular locus of normal $D_i$ has codimension at least two in $D_i$, so cannot itself support a facet-form pole.

Thus the possible poles of the tuple $(\eta_i)$ on the normalization of $D$ occur only above codimension-two loci in $X$.

## Residue balance

Fix an irreducible codimension-two locus $W$, and put

\[
\rho_i=\operatorname{Res}_{W}\eta_i
\]

for each component containing it, with $\rho_i=0$ if $W$ is not an actual boundary of $(D_i,S_i)$. Nonzero $\rho_i$ are canonical forms of positive boundary pairs with complex ambient variety $W$.

The induced oriented boundary regions on $W$ interior-triangulate the empty set:

\[
\sum_i [S_{i,W}]=0
\quad\text{as oriented full-dimensional regions in }W(\mathbb R).
\tag{1}
\]

To see this locally, take a generic real point of $W$ away from all lower boundary loci and a transverse real two-dimensional slice. The branches $D_i$ are transverse smooth arcs through the origin. The oriented region $S$ is a union of sectors there. Each sector contributes two oriented boundary rays, and their endpoint contributions cancel. This is the elementary boundary-of-boundary identity for the local oriented two-chain. It gives (1) with precisely the orientations induced by the normal-last residue convention.

If no boundary region has a relatively open real part on $W$, all the $\rho_i$ are zero. Otherwise it suffices to check (1) on a dense subset of those real regions. The signed-triangulation theorem of [Arkani-Hamed–Bai–Lam, §3.2 and Appendix B](../input/arxiv-1703.04541v2/source/positive.tex) then gives the rational-form identity

\[
\boxed{\ \sum_i\rho_i=0.\ }
\tag{2}
\]

This step uses the established positive geometries on the facets and their boundaries. It does not try to infer equality of rational forms from numerical cancellation at isolated real points.

## A local extension calculation

Work at the generic point of $W$, with coefficient field $K=\mathbb C(W)$. After completion, the transverse ambient local ring is $K[[x,y]]$. The branches are $f_i=0$, where each $f_i$ is a regular parameter and the branches meet pairwise with multiplicity one.

Choose a rational top form $\theta$ on $W$. Suppressing this common factor, each $\eta_i$ is a meromorphic one-form on its branch with at most a simple pole at the origin. Write its residue as $c_i\in K$. Equation (2) gives $\sum_i c_i=0$.

Pick branch 1. The rational two-form

\[
\sigma_0=\sum_{i\ne1}c_i\,d\log f_1\wedge d\log f_i
\tag{3}
\]

has residue $c_i$ at the origin on branch $i\ne1$, and residue $-\sum_{i\ne1}c_i=c_1$ on branch 1. Transversality is what gives coefficient one on restricting $d\log f_j$ to another branch. It has at most simple poles on the reduced union.

Subtract the branch residues of $\theta\wedge\sigma_0$ from the prescribed $\eta_i$. Every remaining branch form is holomorphic at the origin. Such a branch form lifts independently: in local coordinates $(t_i,f_i)$, extend its regular coefficient to the ambient ring and use a form of the type

\[
h_i(t_i,f_i)\,\theta\wedge dt_i\wedge\frac{df_i}{f_i}.
\tag{4}
\]

Its residue is the desired holomorphic correction on branch $i$ and zero on every other branch. Summing (3) and (4) produces a local section of $\omega_X(D)$ with all the prescribed facet residues. Faithful flatness of completion gives the same membership in the uncompleted local dualizing module.

This is an explicit sufficient extension calculation. It is consistent with the usual Rosenlicht residue characterization of regular dualizing differentials, recalled for example in [Battistella–Bozlee, proof of Corollary 3.8](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/hyperelliptic-gorenstein-curves-and-logarithmic-differentials/65CD261998F6F4C3A71626FA564D16B5). No general pushforward conjecture is used.

## Global extension

The tuple $(\eta_i)$ defines a rational section of the dualizing sheaf $\omega_D$. At the generic point of each $D_i$ it is regular. The local calculation proves regularity at every codimension-one point of $D$, including all its branch-intersection loci.

Because $D$ is a reduced Cartier divisor in smooth $X$, it is Cohen–Macaulay, in particular $S_2$, and $\omega_D$ is invertible. A section of an invertible sheaf on such a scheme extends across a subset of codimension at least two once it is regular in codimension one. Hence the tuple gives a global section

\[
\eta\in H^0(D,\omega_D).
\]

Adjunction provides

\[
0\longrightarrow\omega_X\longrightarrow\omega_X(D)
\longrightarrow\omega_D\longrightarrow0.
\]

Assumption 4 makes the induced map

\[
H^0(X,\omega_X(D))\xrightarrow{\;\sim\;}H^0(D,\omega_D)
\tag{5}
\]

an isomorphism. The unique inverse image $\Omega$ has no poles outside $D$, at most simple poles on $D$, and residue $\eta_i$ on every facet. Since every $\eta_i$ is nonzero, every actual boundary component is a genuine pole and $\Omega\ne0$.

Its residues are the canonical forms of the full positive facet pairs from assumption 3. Their recursive axioms give the required further residues and oriented unit values at points. Uniqueness also follows directly by subtracting two forms and using $H^0(X,\omega_X)=0$. This proves the proposition.

## Application to the tree amplituhedron

For $X=\operatorname{Gr}_{\mathbb C}(k,k+4)$, the real-pair prerequisites are established for the amplituhedron. Its interior lies in the affine Grassmannian chart complementary to any fixed physical four-plane: the corresponding boundary bracket is nonzero on the interior. This provides an orientation.

The actual algebraic boundary components are physical Schubert divisors. They are normal and smooth in codimension one. The [two-divisor classification](two-divisor-geometry.md) shows that every pair intersection is reduced and generically transverse on each of its codimension-two components. Thus assumptions 1 and 2 hold for every positive external matrix, including when several physical divisors share a codimension-two component.

Finally,

\[
K_X=-(k+4)H,\qquad
H^0(X,K_X)=H^1(X,K_X)=0.
\]

The first vanishing is anti-ampleness; the second follows by Serre duality from the vanishing of higher structure-sheaf cohomology on the Grassmannian. Thus assumption 4 holds.

It follows that, for this family, proving the full positive-geometry axioms on every actual oriented facet pair is sufficient to prove them on the entire amplituhedron. The converse is part of the definition. The remaining difficulty is therefore geometric and recursive on the facets, rather than a separate top-form existence obstruction.

This does not weaken the requirement on orientations. If a proposed facet has an induced orientation reversal or an internal boundary with nonunit multiplicity, assumption 3 fails. Nor does the theorem replace a regularized facet region by a raw complex incidence intersection. Both distinctions remain essential in applying the reduction.
