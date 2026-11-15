# Universal upper shadow and Chow–Lam locus

Research date: 2026-11-15. Status: exact identification of the relevant literature, an explicit obstruction to a positroid or matroid-stratum identification, and a smooth-descent reduction; independent review pending. No general normality theorem for these shadows is established here.

The current normality gap is Serre's condition \(S_2\), after the completed-graph and \(R_1\) arguments in [corank-one-normality-route.md](corank-one-normality-route.md). The prime linear-incidence counterexample in [linear-incidence-normality.md](linear-incidence-normality.md) rules out using normality of the graph and linear fibers alone.

## Literature identification

For an irreducible positroid variety \(\Pi\subset\operatorname{Gr}(k,n)\), define the reduced universal upper shadow

\[
\mathcal H_\Pi=\{H\in\operatorname{Gr}(k+1,n):\exists V\in\Pi,\ V\subset H\}.
\tag{1}
\]

When \(\dim\Pi=k(n-1-k)-1\), (1) is exactly the Chow–Lam locus of Pratt–Sturmfels with their parameter \(r=n-1\). Their Proposition 3.13 gives the projection formula by substituting twistor coordinates; Theorem 3.6 computes the hypersurface degree. Their construction is explicitly connected with Lam's universal amplituhedron variety. For other source dimensions, (1) remains the same incidence-image construction, but the paper's Chow–Lam hypersurface dimension hypothesis should not be silently imposed. [Pratt–Sturmfels, *The Chow-Lam Form*, §3](https://arxiv.org/html/2401.10795v2#S3).

Pratt's 2026 paper studies conormal ranks and principal Chow–Lam loci, including positroid examples. Those are incidence and tangency characterizations; the inspected results do not supply the missing general \(S_2\) or image-normality assertion. [Pratt, *Conormal Rank of Subvarieties of Grassmannians*, §1 and §7](https://arxiv.org/html/2609.24694v1).

## A shadow that is not a matroid variety

Take the rank-two positroid with three consecutive parallel classes

\[
12,\qquad34,\qquad56.
\]

Its variety is

\[
\Pi=V(\Delta_{12},\Delta_{34},\Delta_{56})
\subset\operatorname{Gr}(2,6),\qquad\dim\Pi=5.
\tag{2}
\]

Its universal upper shadow in \(\operatorname{Gr}(3,6)\) is the hypersurface

\[
p_{123}p_{456}-p_{124}p_{356}=0.
\tag{3}
\]

This is precisely the published computation in Pratt–Sturmfels, Example 4.1; no novelty is claimed for (2)–(3). Geometrically, the three lines joining column pairs 12,34,56 in \(\mathbb P^2\) must be concurrent. [*The Chow-Lam Form*, Example 4.1](https://arxiv.org/html/2401.10795v2#S4).

The following consequence isolates the obstruction relevant here. A generic point of the shadow has the uniform rank-three matroid, even though the shadow is proper. Indeed, choose a matrix representing a generic V in (2) and append a generic third row. Every three-element set contains a basis pair of V, so its resulting three-minor is a nonzero linear polynomial in the appended row. All twenty can therefore be made nonzero simultaneously.

For an explicit witness, use

\[
W=\operatorname{rowspan}
\begin{pmatrix}
1&1&1&1&1&1\\
0&0&1&1&2&2\\
1&2&4&8&32&64
\end{pmatrix}.
\tag{4}
\]

The first two rows span a positive point of (2). A triple with two equal slopes has nonzero determinant because the corresponding heights differ. A triple with three distinct slopes has determinant \(h_A-2h_B+h_C\), which is at least \(1-16+32>0\). Thus every three-minor of W is nonzero.

Consequently, \(\mathcal H_\Pi\) is not the closure of a matroid stratum: the only matroid stratum that could contain its generic point is the uniform stratum, whose closure is the whole \(\operatorname{Gr}(3,6)\). In particular it is not a positroid variety, even after permuting coordinates. The same observation excludes its being a standard projected Richardson variety in this Grassmannian, because these are precisely positroid varieties. The relevant normality theorem requires an actual Richardson model, not merely an arbitrary incidence image. [Knutson–Lam–Speyer, *Projections of Richardson Varieties*, Theorem 4.5 and Corollary 4.7](https://arxiv.org/abs/1008.3939); [*Positroid Varieties: Juggling and Geometry*](https://arxiv.org/abs/1111.3660).

This example is not a counterexample to shadow normality or amplituhedron positive geometry. Its source is a complete intersection, so it belongs to the already favorable class. It disproves only the proposed uniform identification with a matroid-stratum closure.

## Why elongation loses information

For a fixed realization V of a rank-k matroid M, append a generic row to obtain H. On every coordinate subset S, its generic rank is

\[
r_H(S)=\min\bigl(|S|,r_M(S)+1\bigr).
\tag{5}
\]

This follows directly from the rank of a matrix after adjoining one generic row. Formula (5) is the one-step matroid elongation, or union with the rank-one uniform matroid. It records the generic vanishing pattern of maximal minors of the shadow. It does not record whether H contains a single hyperplane simultaneously realizing all source rank constraints. That simultaneous lifting problem introduces equations such as (3) inside a fixed matroid stratum. Truncation, elongation, or a basis-poset calculation alone therefore cannot identify the shadow's scheme or establish \(S_2\).

For (2), every three-element subset has source rank two. Hence (5) gives the uniform rank-three matroid and forgets the entire quadratic equation (3).

## Reduction to the nonloop shadow

Let \(\mathcal H_\Pi^\circ\) be the open locus of H not contained in any coordinate hyperplane. Equivalently, H has no coordinate loop. Let T be the open coordinate torus of lines K with every coordinate nonzero. Form

\[
\mathcal J^\circ=
\{(H,K):H\in\mathcal H_\Pi^\circ,\ K\in T,\ K\subset H\}.
\tag{6}
\]

Projection to \(\mathcal H_\Pi^\circ\) is smooth and surjective: (6) is an open subset of the projective bundle of lines in the tautological rank-(k+1) bundle, and every H without a loop contains a vector with all coordinates nonzero. The latter follows because a vector space over \(\mathbb C\) cannot be the union of finitely many proper coordinate hyperplanes.

Fix \(K_0=[1:\cdots:1]\). Since the source positroid and its shadow are invariant under coordinate scaling, the diagonal action gives an isomorphism

\[
\mathcal J^\circ\simeq T\times W_{K_0},
\tag{7}
\]

where \(W_{K_0}\) is the reduced corank-one image, identified with the section of (1) consisting of H containing \(K_0\). The graph theorem guarantees this equality with the completed image, including indeterminacy limits. The inverse in (7) uses \(\operatorname{diag}(1,a_2,\ldots,a_n)^{-1}\) for \(K=[1:a_2:\cdots:a_n]\).

Normality and rational singularities are preserved by smooth base change and descend along smooth surjective maps in characteristic zero. Applying this to (6)–(7) gives

\[
W_{K_0}\text{ is normal}
\quad\Longleftrightarrow\quad
\mathcal H_\Pi^\circ\text{ is normal},
\tag{8}
\]

and the analogous equivalence for rational singularities. Thus full global normality of the universal shadow is a sufficient but stronger target; only its nonloop locus is needed for all-coordinate-nonzero kernels. This reduction does not assert either side of (8).

## Matched theorem with restricted scope

Brion proves that an irreducible subvariety of a flag variety is normal and Cohen–Macaulay when its Schubert-cycle expansion has only coefficients zero and one. This supplies a usable criterion for an individual shadow after its class is computed. It is not automatic here: (3) has class \(2\sigma_1\), already outside that hypothesis. [Brion, *Multiplicity-free subvarieties of flag varieties*, Theorem 1](https://arxiv.org/abs/math/0211028).

The expression “matroid Schubert variety” in the arrangement literature denotes the closure of one fixed linear subspace \(L\subset\mathbb A^N\) in \((\mathbb P^1)^N\). Ardila–Boocher prove Cohen–Macaulayness and explicit Gröbner properties for that compactification. This is a different ambient construction from (1); no identification of (1) with such a compactification has been provided. [Ardila–Boocher, *The closure of a linear space in a product of lines*, Theorem 1.1](https://arxiv.org/abs/1312.6874).

Finally, if a particular fixed-kernel image is a divisor in its smooth target Grassmannian, it is a hypersurface and hence Cohen–Macaulay. Combining this with the established corank-one \(R_1\) theorem proves normality in that case, without requiring a complete-intersection source. This observation fits the nondegenerate Chow–Lam hypersurface setup. The unresolved case remains higher-codimension image schemes, where hidden incidence equations and their syzygies must be controlled.
