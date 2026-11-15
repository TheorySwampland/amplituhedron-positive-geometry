# Birational boundary transfer in arbitrary corank

Research date: 2026-11-15. Status: complete conditional theorem and proof; independent review pending. This note gives a replacement for the constant-fiber argument that failed in [higher-corank-fiber.md](higher-corank-fiber.md). It does not prove the required normality, real-singular-locus condition, or canonical-sheaf vanishing for every amplituhedron image.

**Main result.** A birational positive positroid projection to a normal image has exactly the expected codimension-one real boundary pairs: they are the compact positive images of its dimension-preserving source facets. This conclusion holds in every corank, without constant fiber dimension, convex fibers, or the identity “open source image equals target interior.” The existing pole-center theorem then supplies exactly their simple poles and unit residues.

For a full recursive positive-geometry theorem, two additional checks remain explicit: the actual positive interior must satisfy the real-manifold requirement, and the normal image must have no regular top forms. A concrete sufficient real condition is that every positive singular target point has a positive lift on a noncollapsed source facet.

## Setting and distinct hypotheses

Let \(\Pi\) be a d-dimensional projective positroid variety, let

\[
B=\Pi_{\geq0},\qquad S=\Pi_{>0},
\]

and let \(f=\Phi_Z|_\Pi\) be the amplituhedron projection under positive external data, with arbitrary kernel dimension. The map is regular on a Zariski-open neighborhood of the compact set B. Put

\[
Q=f(B),\qquad W=\overline{f(\Pi)}^{\,\mathrm{Zar}}.
\]

Assume that \(f:\Pi\dashrightarrow W\) is **birational as a complex rational map**, and that W is normal. Generic injectivity only on the positive real points is not substituted for function-field degree one.

A source facet D is called noncollapsed when \(\dim f(D)=d-1\). Write

\[
F_D=\overline{f(D)}^{\,\mathrm{Zar}},\qquad
Q_D=f(D_{\geq0}),\qquad
K=\bigcup_{D\text{ noncollapsed}}Q_D.
\tag{1}
\]

All these are the actual compact source-image regions. An incidence equation for \(F_D\) does not replace \(Q_D\) by its entire intersection with a larger amplituhedron.

## A common isomorphism locus

Let \(\Gamma\) be the normalization of the closed graph, with projections

\[
\Pi\xleftarrow{p}\Gamma\xrightarrow{q}W.
\]

Both maps are projective and birational. Since \(\Pi\) is normal, p is an isomorphism over the domain where f is defined, in particular over B.

The maximal open subset of W over which q is an isomorphism contains every codimension-one point of W. This is [Stacks Project, Lemma 33.17.3, Tag 0BFP](https://stacks.math.columbia.edu/tag/0BFP), applied to the proper birational morphism q and the normal target. Enlarge its closed complement by \(\operatorname{Sing}W\), and call the resulting subset T. Then

\[
\operatorname{codim}_W T\geq2.
\tag{2}
\]

For a positive image point \(y\in Q\setminus T\), its graph lift is unique. Its source point lies in B, where p is an isomorphism. Thus f and its inverse are complex isomorphisms on neighborhoods of these two points. Compactness prevents a second positive lift elsewhere from filling an additional side of a boundary patch; in fact the completed graph already gives uniqueness of the entire fiber over this neighborhood.

This argument is only used away from T. No assertion about fibers over T is needed.

## Regular closure is automatic

The subset of S lying over \(W\setminus T\) is dense in S: the excluded set is proper algebraic, while S is a smooth real open cell and Zariski dense in \(\Pi\). Its image O is an open subset of \(W(\mathbb R)\), by the preceding local isomorphisms.

Every point of B is a limit of points in this dense subset. Continuity and compactness give

\[
Q=\overline O.
\]

Since \(O\subset\operatorname{Int}_{W(\mathbb R)}Q\subset Q\), this proves

\[
Q=\overline{\operatorname{Int}_{W(\mathbb R)}Q}.
\tag{3}
\]

In particular, regular closure does not require convexity or a fiber-dimension theorem. It also does not imply that all of \(f(S)\) is interior: points of S over T remain unrestricted.

## Divisorial boundary theorem

**Theorem.** Under the setting above, the codimension-one components of the complex Zariski closure of \(\partial Q\) are exactly the distinct \(F_D\) in (1). Their regularized positive boundary regions are exactly \(Q_D\). Each \(D\dashrightarrow F_D\) is birational.

**Proof.** Let F be a codimension-one algebraic boundary component. Its full-dimensional real boundary part is Zariski dense, so a generic such point y lies outside T. The unique inverse point x belongs to B. If \(x\in S\), the local isomorphism sends an open source neighborhood into Q, contradicting \(y\in\partial Q\). Hence x lies in the source boundary.

That boundary is a finite union of proper positroid strata. A stratum of dimension at most \(d-2\) cannot dominate F. Therefore F is the image of a source facet whose dimension is preserved.

Conversely, let D be noncollapsed. A generic positive point of D maps outside T and outside the images of the lower source strata. The source positive region is locally a one-sided region along this smooth source facet. The local complex isomorphism transports it to a one-sided target region, so its image is a genuine boundary point. Such points are dense in \(D_{\geq0}\). Taking their image closures shows

\[
Q_D\subset\partial Q.
\tag{4}
\]

The generic local isomorphism also proves that \(D\dashrightarrow F_D\) is birational. Two distinct source facets cannot have the same image divisor: the inverse of q over the generic point of that divisor would give the same source prime divisor.

Finally, outside T and lower-dimensional source images, every positive boundary point on \(F_D\) has its unique positive inverse on D. Hence the full-dimensional part of \(F_D(\mathbb R)\cap\partial Q\) is precisely the corresponding open source-facet image. Taking the closure of its relative interior gives \(Q_D\), since \(D_{\geq0}\) is the closure of its open positive cell and f is continuous there. Lower-dimensional source images cannot add another full-dimensional positive phase on F. This proves the theorem.

This is a theorem about complete regularized first-boundary pairs, not merely complex divisors or generic residues. It does not assert \(\partial Q=f(B\setminus S)\), or exclude additional lower-dimensional boundary subsets over T.

## Real admissibility in codimension at least two

[Arkani-Hamed–Bai–Lam, Appendix A](../input/arxiv-1703.04541v2/source/positive.tex) requires a regular closed region with an oriented real-manifold interior. Its recursive boundary components are the **codimension-one** components of the algebraic boundary, with the relative-interior closure convention used above. The divisorial theorem alone does not establish the interior requirement at positive singular target points.

A convenient minimal sufficient condition is

\[
\operatorname{Int}_{W(\mathbb R)}Q
\subset W_{\mathrm{reg}}(\mathbb R).
\tag{R}
\]

Under (R), the interior is a smooth real d-manifold. Its orientation is also supplied by the source, rather than assumed without explanation. Outside T, its inverse belongs to S, so the source orientation gives an orientation on \(\operatorname{Int}Q\setminus T\). In a small real ball inside \(\operatorname{Int}Q\), removing the closed semialgebraic subset T of dimension at most \(d-2\) leaves a connected set. This follows, for example, by choosing generic polygonal paths transverse to a finite semialgebraic stratification. The transported orientation agrees there with either one or the other orientation of the ball and therefore extends uniquely across T. These local extensions agree on overlaps.

Thus (R), together with (3), establishes the real-pair prerequisite. It allows exceptional positive fibers over smooth interior points and allows source-open points to map to boundary points. Neither phenomenon is used to infer an inadmissible interior.

A more directly checkable sufficient condition is

\[
\boxed{\quad
Q\cap\operatorname{Sing}W(\mathbb R)\subset K.
\quad}
\tag{C}
\]

Indeed, (4) puts K in \(\partial Q\), so (C) implies (R). Condition (C) means exactly that **every positive singular target value has at least one positive lift on a noncollapsed source facet**. It can be tested using the defining singular-locus equations, positive source ranks, and the finite facet list. An inclusion only in the complex union \(\bigcup F_D\) is insufficient: membership in the positive regions \(Q_D\) is required.

Condition (C) has a further consequence. In a smooth real manifold, the boundary of a full-dimensional regular closed semialgebraic set is the closure of its strata of dimension \(d-1\). Otherwise, near a boundary point not in that closure, a subset of dimension at most \(d-2\) would separate nearby interior and exterior points, which the same generic-path argument rules out. The divisorial theorem then accounts for every nonsingular boundary point, while (C) accounts for all singular points. Hence

\[
\partial Q=K
\tag{5}
\]

under (C). This stronger equality is useful, but the recursive theorem below can instead use (R) and the Appendix A codimension-one convention.

If W is smooth along Q, both (R) and (C) are automatic. Normality alone does not make them automatic.

## Pole and unit residue

Let \(\Omega_\Pi\) be the source canonical form, and let \(\eta\) be the rational top form on W identified with it by the birational function-field isomorphism.

The [positroid pole-center theorem](positroid-pole-center.md) applies in every corank. Its projection hypothesis is satisfied here: every positroid subvariety contains a nonempty positive cell, and the positive external map is defined there. Thus no positroid subvariety is contained in the indeterminacy locus.

It follows that the poles of \(\eta\) are exactly the divisors \(F_D\) for noncollapsed source facets D. Every pole is simple, and

\[
\operatorname{Res}_{F_D}\eta
=(f|_D)_*\Omega_D.
\tag{6}
\]

The coefficient is one. At the generic divisor, source and target have the same discrete valuation ring in the common function field. There is no ramification multiplicity or second source facet contributing to the same target divisor.

The divisorial boundary theorem identifies exactly the same closed real pairs \(Q_D\). At their generic smooth boundary points the map is an isomorphism of one-sided regions, so the transported source residue orientation is the target boundary orientation. This is the real-region matching that an algebraic no-new-pole statement by itself would not supply.

## Recursive positive-geometry criterion

**Conditional theorem.** Let a positroid variety project birationally under positive external data of arbitrary corank. Start with this source and recursively retain every source facet whose image dimension is preserved. Suppose that for every source \(\Pi'\) reached in this finite recursion, with image closure \(W'\) and positive image \(Q'\):

1. \(W'\) is normal;
2. its actual interior satisfies (R), or the sufficient positive singular-locus coverage (C) is proved;
3. for \(\dim W'>0\),
   \[
   H^0(W',\Omega_{W'}^{[d']})=0,
   \qquad d'=\dim W',
   \]
   where \(\Omega^{[d']}\) denotes the reflexive sheaf of top forms on the regular locus.

Then every pair \((W',Q')\) in this recursion is a positive geometry. Its canonical form is the birational transport of the corresponding source canonical form.

**Proof.** The initial map is birational by assumption. At each stage the divisorial boundary theorem shows that every noncollapsed facet map is again birational, so no additional degree assumption is hidden in the recursion.

Regular closure is (3). Condition (R), or (C), gives the smooth oriented interior. The entire first-boundary pairs are exactly the \(Q_D\) from the theorem. Induct on the source dimension. Zero-dimensional pairs are oriented points. Every first child has smaller source dimension and is a positive geometry by induction. Equation (6) supplies its canonical form as the parent residue, with coefficient one and the induced orientation. The parent rational form is nonzero because it is identified with the nonzero source form. It has no other poles. The stated vanishing of global top forms gives uniqueness, since two forms with the same simple poles and residues differ by a regular reflexive top form. This is the full recursive axiom.

There is no constant-fiber, convexity, acyclic-fiber, or global open-cell-image assertion in this proof.

## A sufficient uniqueness input

Rationality of a normal singular W alone is **not** used to infer \(H^0(W,\Omega_W^{[d]})=0\). A normal rational variety can have nonrational singularities, and the extension of regular top forms across a resolution is a separate issue.

A sufficient hypothesis is that W has rational singularities. It is birational to the rational positroid source. For a resolution \(\pi:\widetilde W\to W\), rational singularities give

\[
\pi_*\omega_{\widetilde W}=\Omega_W^{[d]}.
\]

The equality is an immediate duality consequence of \(R\pi_*\mathcal O_{\widetilde W}=\mathcal O_W\); see [Huber–Jörder, *Differential forms in the h-topology*, Corollary 4.7 and its proof](https://algebraicgeometry.nl/2014-4/2014-4-020.pdf). The smooth projective rational resolution has no regular top forms. Therefore the required H-zero vanishing follows.

The earlier corank-one formal-descent theorem supplies another sufficient input in its own scope. Neither argument is silently extended to arbitrary normal higher-corank images. The new disjoint or laminar image models with independently proved rational singularities satisfy this uniqueness condition, but their real positive singular-locus condition still needs its own identification.

## Why the stronger interior identity is unnecessary

The [companion model](higher-corank-birational-model.md) records a simple birational positive-geometry map, regular on a compact positive rectangle and with smooth target, which contracts an interior line to a boundary point of its image. Its source logarithmic form still transports to the canonical form of the image, and all four divisorial boundary pairs have unit residues.

That example is not asserted to be a positive-external amplituhedron projection. Its role is narrower: normality and a source log form do not logically force \(f(S)=\operatorname{Int}Q\), and this stronger identity need not hold for the boundary-and-residue proof to succeed. The conditional theorem uses the actual target interior and regularized boundary pairs instead.

The degree-two example in [higher-corank-fiber.md](higher-corank-fiber.md) remains outside the theorem because its function-field degree is not one. Generic positive injectivity also would not suffice by itself: a real map can be injective on a chosen positive chamber while having larger complex degree.

## Consequence for the universal route

For a genuinely birational source family, the higher-corank problem can now be separated into concrete remaining obligations:

* normality of the finite descendant image list;
* exclusion of singular target points from the actual interior, for example by positive boundary lifts as in (C);
* top-form vanishing, for example from rational singularities.

These replace an attempted universal constant-fiber theorem, which is false. Full-dimensional birational BCFW image ambients are smooth Grassmannians, so the top-level real and uniqueness inputs are automatic; their recursive lower image varieties are where the three checks remain. Proving the theorem's hypotheses for suitable source families would give full tile positive geometries and their actual residue pairs. Assembling those into the complete tree amplituhedron still requires the corresponding geometric gluing or facet assembly argument. The universal proposition is not declared solved here.
