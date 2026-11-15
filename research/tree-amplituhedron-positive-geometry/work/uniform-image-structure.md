# Uniform structure of corank-one positroid images

Date: 2026-11-15. Status: literature hypotheses matched, a shadow reduction and a finite relative-syzygy criterion proved below, and a structural disjoint-block theorem linked; independent review pending. A uniform normality theorem for every positroid image is not asserted. The completed eight-point theorem and the optional residual computation were not rechecked.

## Result

The relevant universal image is a Chow–Lam incidence locus, generally not a positroid variety or a matroid-stratum closure. Normality of its nonloop locus is equivalent to normality of the fixed-full-support-kernel image. This identifies the geometric object to which a literature theorem would have to apply.

The normality theorems for projected Richardson varieties, matrix orbit closures, and Dynkin quiver orbit closures do not automatically apply to this object. The missing hypotheses are actual variety or orbit identifications; normality of the completed incidence graph does not supply them. The latest inspected global-positroid, conormal-rank, and standard-monomial results also do not provide the required image-depth statement.

There are two positive structural conclusions. Every image of codimension at most one is normal, using the established \(R_1\) theorem. More generally, the relative-syzygy criterion below proves degree-zero descent and normality from a condition on only the first k terms of a resolution on the projective-fiber bundle. The new [disjoint-block theorem](separated-descendant-normality.md) establishes the analogous cohomological vanishing for arbitrarily many disjoint rank constraints, without a Dynkin or single-orbit assumption. Extending that mechanism to intersecting interval constraints is a concrete remaining direction.

## The exact universal object

Let \(E=\mathbb C^n\), let \(\Pi\subset\operatorname{Gr}(k,E)\) be a positroid variety, and let K be a line with every coordinate nonzero. Write

\[
W_K=\overline{\{(V+K)/K:V\in\Pi,\ K\not\subset V\}}.
\]

Define its reduced upper incidence image

\[
\mathcal H_\Pi=
\{H\in\operatorname{Gr}(k+1,E):\exists V\in\Pi,\ V\subset H\}.
\tag{1}
\]

For \(\dim\Pi=k(n-1-k)-1\), this is the Chow–Lam locus with parameter \(r=n-1\) in Pratt–Sturmfels. Their projection formula substitutes twistor coordinates into its equation. Outside that dimension hypothesis, (1) remains the same incidence construction, but should not be called a hypersurface merely because the Chow–Lam form is a single polynomial in the hypersurface setting. [Pratt–Sturmfels, *The Chow-Lam Form*, §3](https://arxiv.org/html/2401.10795v2#S3).

Let \(\mathcal H_\Pi^\circ\) be the open part with no coordinate loop, and let \(T\subset\mathbb P(E)\) be the coordinate torus of full-support lines. Consider

\[
\mathcal J^\circ=
\{(H,K):H\in\mathcal H_\Pi^\circ,\ K\in T,\ K\subset H\}.
\tag{2}
\]

The projection to \(\mathcal H_\Pi^\circ\) is smooth and surjective: it is an open subset of a rank-(k+1) projective bundle. Every loop-free H contains a full-support vector, because finitely many proper coordinate hyperplanes cannot cover a vector space over \(\mathbb C\).

Fix \(K_0=[1:\cdots:1]\). Diagonal coordinate changes preserve \(\Pi\) and (1), and give the scheme isomorphism

\[
\mathcal J^\circ\cong T\times W_{K_0}.
\tag{3}
\]

There is no hidden reducedness assumption in this assertion. The projective-bundle open set (2) is reduced. The diagonal action first trivializes it over T with its scheme-theoretic fiber over \(K_0\); reducedness of the product makes that fiber reduced. Its point set is the section of (1) by H containing \(K_0\), which equals the completed quotient image by the [graph theorem](corank-one-normality-route.md). Thus the fiber is exactly the reduced \(W_{K_0}\).

Normality, Cohen–Macaulayness, and \(S_2\) are smooth-local properties and descend along this smooth surjective map. Therefore, separately for each of these properties,

\[
W_{K_0}\text{ has the property}
\quad\Longleftrightarrow\quad
\mathcal H_\Pi^\circ\text{ has the property}.
\tag{4}
\]

The same equivalence holds for rational singularities in characteristic zero. The detailed shadow derivation is in [uniform-shadow-route.md](uniform-shadow-route.md).

If \(d=\dim W_{K_0}\), dimensions in (2)–(3) give

\[
\dim\mathcal H_\Pi=d+n-1-k,
\qquad
\operatorname{codim}_{\operatorname{Gr}(k+1,n)}\mathcal H_\Pi
=\operatorname{codim}_{\operatorname{Gr}(k,n-1)}W_{K_0}.
\tag{5}
\]

Thus an \(S_2\) theorem for the nonloop Chow–Lam incidence image would solve the corank-one normality question, using the already established \(R_1\). It would be a theorem about the image scheme, not merely its normal incidence resolution.

## Why the familiar normality theorem does not identify the image

The rank-two positroid with consecutive parallel pairs \(12,34,56\) is

\[
\Pi=V(\Delta_{12},\Delta_{34},\Delta_{56})\subset\operatorname{Gr}(2,6).
\]

Pratt–Sturmfels compute its upper image in \(\operatorname{Gr}(3,6)\) as

\[
p_{123}p_{456}-p_{124}p_{356}=0.
\tag{6}
\]

Their geometric interpretation is concurrence of the three projective lines determined by the column pairs. [*The Chow-Lam Form*, Example 4.1](https://arxiv.org/html/2401.10795v2#S4).

A generic point of (6) has every three-minor nonzero. Indeed, append a generic row to a generic source matrix: every triple contains a source basis pair, so its extended three-minor is a nonzero linear function of that row. All twenty can be nonzero simultaneously. The shadow is nevertheless a proper eight-dimensional subvariety of the nine-dimensional Grassmannian.

This gives exact failures of several proposed identifications:

* Its generic matroid is uniform, whose stratum closure is the whole Grassmannian. Thus the shadow is not a matroid-stratum closure or a positroid, including after any coordinate permutation. In fact, no linear change of basis in E makes it a positroid divisor: a prime positroid divisor is a Plücker-coordinate hyperplane, of class \(\sigma_1\), while (6) has class \(2\sigma_1\), and a basis change preserves that class. The projected-Richardson normality theorem cannot be invoked without a different, actually established Richardson presentation. [Knutson–Lam–Speyer, *Projections of Richardson Varieties*](https://arxiv.org/abs/1008.3939).
* The generic one-row extension has rank function \(r_H(S)=\min(|S|,r_\Pi(S)+1)\). This matroid elongation forgets the simultaneous incidence equation (6). Rank-pattern data alone do not recover the image ideal.
* A torus orbit in \(\operatorname{Gr}(3,6)\) has dimension at most five, whereas this shadow has dimension eight. Its full-row-rank matrix pullback therefore is not one \(\operatorname{GL}_3\times(\mathbb C^*)^6\) orbit closure. The rational-singularity theorem for matrix orbit closures has a genuine unmatched hypothesis here. [Berget–Fink, *Equivariant K-theory classes of matrix orbit closures*](https://arxiv.org/abs/1904.10047).
* Its class is \(2\sigma_1\), so the shadow does not meet Brion's multiplicity-free hypothesis. The multiplicity-free criterion remains useful for individual cases; it is not uniform. The 2026 strengthening to geometric \(F\)-rationality still retains that hypothesis. [Larson, *F-rationality of multiplicity-free subvarieties*, Proposition 1.1 and Theorem 1.2](https://arxiv.org/html/2608.16999v1).

The example itself is favorable: its source is a complete intersection. It is not a counterexample to normality. Its role is to show precisely which automatic identifications are false.

The arrangement construction called a “matroid Schubert variety” is also different: it compactifies one fixed linear space \(L\subset\mathbb A^N\) inside \((\mathbb P^1)^N\). Its Cohen–Macaulay theorem does not identify the varying-hyperplane incidence image (1). [Ardila–Boocher, *The closure of a linear space in a product of lines*](https://arxiv.org/abs/1312.6874).

## The quiver hypothesis

For a frame of \(H\), put \(F=H^*\), of dimension k+1. A hyperplane \(V\subset H\) is given by an annihilator line \(\ell\subset F\). If \(M_I:\mathbb C^I\to F\) is the block of coordinate functionals, a source rank condition is exactly

\[
\operatorname{rank}(M_I\bmod\ell)\leq r_I.
\tag{7}
\]

Equivalently, one can choose a subspace \(R_I\subset\mathbb C^I\) of dimension \(|I|-r_I\) with \(M_I(R_I)\subset\ell\). This holds at deficient block ranks too; it is not only a generic common-intersection statement.

For pairwise disjoint I, the maps \(M_I\) are independent matrix blocks. This is the inward-star incidence with central subrepresentation dimension one. For intersecting intervals, the maps share literal columns. Treating them as independent quiver arrows introduces a larger representation space; imposing the shared-column equalities afterwards is an additional section operation whose preservation of depth must be proved.

The primary quiver theorems have stronger hypotheses than the existence of (7). Kinser–Rajchgot identify actual type-A orbit closures with Schubert patches. Lőrincz–Weyman prove normality with rational singularities for one-step orbit closures of Dynkin quivers. A star with four leaves is already outside the Dynkin class, and a general incidence image need not be a single orbit closure. Neither theorem permits an arbitrary shared-column section of a normal quiver variety. [Kinser–Rajchgot, *Type A quiver loci and Schubert varieties*](https://arxiv.org/abs/1307.6261); [Lőrincz–Weyman, *Free resolutions of orbit closures of Dynkin quivers*, Theorem 3.6](https://arxiv.org/html/1801.00193v1).

The recent cyclic-quiver approach to global positroid varieties is not a missing image-normality theorem. Feigin's Theorem 1.1 proves flatness of a family whose general fiber is the source positroid variety; special-fiber scheme reducedness remains a stated issue. No identification with (1), or descent of source depth through our projection, is supplied by that flatness statement. [Feigin, *Global positroid varieties*, version 2, October 2026](https://arxiv.org/html/2509.07476v2).

There is, however, a genuine uniform application of the geometric technique. The new [disjoint-block normality theorem](separated-descendant-normality.md) proves normality and rational singularities whenever the actual source is defined by arbitrary rank bounds on disjoint coordinate blocks. It allows any number of blocks and any generic fiber dimension. Its proof computes on

\[
\mathbb P(F)\times\prod_I\operatorname{Gr}(|I|-r_I,\mathbb C^I)
\]

and proves the needed Bott vanishing and degree-zero generation directly. This is the useful part of the quiver literature here: the incidence/Koszul construction works beyond the orbit-closure hypotheses, provided its cohomology is actually controlled. No full Bott calculation is duplicated in this note.

## A finite relative-syzygy criterion

The following criterion isolates one sufficient algebraic replacement for a case catalog. It extends the mechanism of the complete-intersection argument; the condition is not asserted for every positroid.

Let \(q_0:P\to X\) be a \(\mathbb P^k\)-bundle over a smooth target chart, let \(\Gamma\subset P\) be the completed positroid graph, and assume a locally free resolution

\[
0\longrightarrow F_s\longrightarrow\cdots\longrightarrow F_1
\longrightarrow\mathcal O_P\longrightarrow\mathcal O_\Gamma
\longrightarrow0
\tag{8}
\]

with

\[
F_i=\bigoplus_j q_0^*E_{ij}\otimes\mathcal O_{q_0}(-d_{ij}),
\qquad d_{ij}\geq1.
\]

The bundles \(E_{ij}\) are on X; twists pulled back from X can be absorbed into them. Assume the finite degree condition

\[
i\leq k\quad\Longrightarrow\quad d_{ij}\leq k.
\tag{9}
\]

**Proposition.** Under (8)–(9), the reduced image W is normal. If the graph map to W is birational, W has rational singularities. More precisely,

\[
q_*\mathcal O_\Gamma=\mathcal O_W,
\qquad R^a q_*\mathcal O_\Gamma=0\quad(a>0).
\tag{10}
\]

**Proof.** For positive d, the only possible fiber cohomology of \(\mathcal O_{\mathbb P^k}(-d)\) is in degree k, and it vanishes unless \(d\geq k+1\). Thus, for \(i\leq k\), every derived direct image of \(F_i\) vanishes by (9). For \(i>k\), its only possible contribution after pushing (8) has total cohomological degree \(k-i<0\). The degree-zero term \(\mathcal O_P\) contributes exactly \(\mathcal O_X\).

Consequently the derived pushforward is represented by a complex with no positive-degree term and with only \(\mathcal O_X\) in degree zero. Its degree-zero cohomology is a quotient of \(\mathcal O_X\), and all positive cohomology vanishes. Since \(\Gamma\) is integral, that quotient's kernel is the reduced scheme-theoretic image ideal. This proves (10).

The graph is normal by the completed-graph theorem. On an affine U in W, the ring \(H^0(q^{-1}U,\mathcal O_\Gamma)\) is integrally closed: an element of its fraction field integral over it is integral over every local normal ring of \(q^{-1}U\), hence regular everywhere. By (10) that ring is \(\mathcal O_W(U)\). This proves normality. In the birational case, compose q with a rational resolution of the rational-singular graph. Equation (10) gives the required vanishing for a resolution of W, proving rational singularities. ∎

Only the first k resolution terms are restricted; arbitrary later twists cannot contribute degree zero or positive degree. In the complete-intersection case the Koszul resolution has \(d_{ij}=i\), so (9) recovers the earlier theorem. For a general positroid, the nonbasis equations are linear in the projective fiber variables, but this controls only the generators. It does not prove (9) for their higher syzygies.

There is a second issue if one starts from a resolution on the source Grassmannian: its pullback to the fixed-K incidence bundle must remain exact. The map to the source is not flat across planes containing K. Criterion (8) deliberately requires an actual resolution of the completed graph, rather than silently making that pullback.

The [prime linear-incidence counterexample](linear-incidence-normality.md) explains why a condition of this kind is needed. Its smooth projective incidence scheme and prime linear ideal still map to a nonnormal image. Therefore neither linear generators nor the normal graph can force a descent condition such as (9). Likewise, the 2026 standard-monomial theorem controls source coordinate rings and their Hodge degeneration, not automatically the first k relative syzygies of (8). [Almousa–Gao–Huang, *Standard Monomials for Positroid Varieties*, version 3](https://arxiv.org/abs/2309.15384).

## A uniform application without the source complete-intersection hypothesis

Every corank-one positroid image W of codimension zero or one in its target Grassmannian is normal. Codimension zero gives the smooth target. In codimension one, W is a prime Cartier divisor in a smooth variety, hence Cohen–Macaulay; the established \(R_1\) then implies normality. The source may have many more nonbasis equations than its codimension.

For example, let \(k\geq2\), \(n\geq k+3\), and let \(L=\langle e_1,\ldots,e_{n-k-1}\rangle\). Take the Schubert positroid

\[
\Pi=\{V\in\operatorname{Gr}(k,n):V\cap L\ne0\}.
\]

It has codimension two. Its degree-one nonbasis ideal has k+1 independent generators, the k-minors on the complementary k+1 coordinates, so it does not satisfy the earlier hypothesis of being cut out by two nonbasis Plücker coordinates.

A full-support K is disjoint from L. Its quotient image is exactly

\[
W_K=\{Y\in\operatorname{Gr}(k,E/K):Y\cap\bar L\ne0\},
\]

a divisor. Inclusion is immediate. Conversely, lift a nonzero line in \(Y\cap\bar L\) to L, then extend it to a lift of Y; this yields a source plane in \(\Pi\) avoiding K. Thus the image equality holds throughout the divisor. The preceding argument proves normality without the source complete-intersection hypothesis. This application is elementary, but it separates an actual sufficient image hypothesis from an unsupported source-resolution shortcut.

## Remaining structural question

The checked primary results do not give a uniform \(S_2\) theorem for all higher-codimension corank-one positroid images. This is a statement about the inspected hypotheses, not a claim that no relevant theorem can exist elsewhere. Lam's earlier projective-normality conjecture for dimension-preserving generic images frames the same broader issue. [Lam, *Totally nonnegative Grassmannian and Grassmann polytopes*, Conjecture 21.2](https://intlpress.com/site/pub/files/_fulltext/journals/cdm/2014/2014/0001/CDM-2014-2014-0001-a002.pdf).

The next substantive target is overlapping interval constraints in (7). One needs either an actual type-A/flag presentation with exact shared-column compatibility, a cohomological collapse extending the disjoint-block theorem, or a graph resolution satisfying the finite degree window (9). The normal completed graph, generic matroid elongation, and a collection of normal ambient rank varieties each fall short of that missing image-depth statement.
