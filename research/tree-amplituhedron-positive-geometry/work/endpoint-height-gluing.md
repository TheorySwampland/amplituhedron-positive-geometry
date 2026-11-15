# Endpoint height gluing

Research date: 2026-11-15. Status: complete H2, H3, and H4 positive-geometry derivation; independent review pending. The source-form normalization is established in [endpoint-height-unit.md](endpoint-height-unit.md). Full-parent normality inputs suffice for H2 and H4. The H3 application uses the sharper positive coverage lemma below, which proves that the additional parent-only model 7597 is not required in its actual boundary induction; its stronger standalone normality question is not declared solved here. The proof allows contracted incidence divisors and does not require two exterior loop tiles.

## Family and scope

For H2, H3, and H4, put respectively

$$
M=6,7,8,\qquad e=8-M,\qquad h_0=M-2.
$$

The dense rank-two base has its first $a=M-4$ columns parallel, its last a columns parallel, and $4-a$ singleton classes between them. It has dimension six. The height cone in $\mathbb R^M/T$ has $h_0$ rays, and there are e exterior rays. Thus the source coefficient simplex has six vertices and the image fiber is $C_{6,4}$.

For M at most seven, the support map identifies T with a two-plane in the target seven-space. For M=8, use the established positive base image of the two four-block product: its complex ambient is the normal incidence variety of two-planes meeting both four-spans. Its positive part has a regular inverse to the source block-line product. The complex indeterminacy point of that product is outside the positive base and is handled by this image model.

The base compactifications and their height cones are supplied separately in [rank-three-h2.md](rank-three-h2.md), [rank-three-h3.md](rank-three-h3.md), and [rank-three-h4.md](rank-three-h4.md). The arguments below concern the common gluing mechanism. They do not replace a closed source face by a larger raw height cone.

## A recovery lemma

Let B be one of the normal base varieties, with tautological target two-plane U, and form

$$
E_B=\{(U,Y):U\in B,\ U\subset Y\subset\mathbb C^7,\ \dim Y=3\}.
\tag{1}
$$

It is a $\mathbb P^4$-bundle over B. Let $X_B$ be its reduced image in $\operatorname{Gr}(3,7)$. Whenever (1) is generically finite onto $X_B$, it is birational, and its nonunique-recovery locus in $X_B$ has codimension at least two.

For M at most seven, a fiber of (1) is the intersection of B with

$$
\operatorname{Gr}(2,Y)\cong\mathbb P^2.
$$

The fixed support condition and the nonbasis Plücker equations of the rank-two positroid B restrict to homogeneous linear equations on this projective plane. The scheme-theoretic fiber is therefore empty or a reduced projective linear space.

For H4, the base image is described by meeting the two fixed block spans, with the support-sum condition on a proper coordinate face. Restricting a two-plane U to a fixed three-plane Y again gives linear conditions on $\operatorname{Gr}(2,Y)$. If $Y\cap L_A$ has dimension one, U must contain that line; if the intersection has dimension at least two, every U meets it; if it is zero, the fiber is empty. The same applies to $L_B$, and containment in the support sum is linear. Thus the same projective-linear fiber statement holds.

A generically zero-dimensional projective-linear fiber is a single reduced point, proving birationality. If the fiber dimension increases from zero to $\delta>0$ on an irreducible locus F, then

$$
\dim F+\delta\leq\dim E_B-1=\dim X_B-1,
$$

so $\operatorname{codim}_{X_B}F\geq\delta+1$. Gaussian elimination in the linear fiber equations makes the map an isomorphism over its maximal-rank open set. Every target prime divisor consequently has unique recovery at its generic point.

This lemma is relative to B. A locus such as $Y\ni Z_4$, which has nonunique recovery for the largest H3 base, can have unique recovery for a smaller supported base. It must not be discarded from every later boundary family merely because it was exceptional at the root.

## Active and contracted base family

Call a full-height base family **active** when (1) is generically birational. If $r=\dim B$, its image has dimension $r+4$, while its source positroid $\Sigma_B$ has dimension $r+5$ and generic corank-one fiber dimension one. A full-height base facet $B'$ with non-birational recovery has image dimension at most $r+2$ and supplies no first boundary of this active parent.

For the full-height families, the cone dimension equals the entire height-space dimension $M-2$. An internal source Plücker coordinate vanishing on all positive heights therefore vanishes as a linear functional on that height space. It is forced by the rank-two base conditions. Consequently those full-height source closures have no additional height equality beyond the base-forced equations. This gives the full height cone over the base closure wherever the relevant incidence lift is defined.

That reasoning does **not** apply to a lower-height face. If an internal zero forces an original source column to be a loop, that loop remains in the closed face after further base degeneration. A later shrinking of the nonzero base hull does not release the height of that column. Such faces are handled as their actual birational positroid images, with their entire source closures, rather than being inserted back into the full-height induction.

For M at most seven, an active full-height image is already normal through an exterior-loop section: deleting one exterior source column leaves seven independent external rows, and the remaining five coefficient rays span the entire quotient. The loop source is a positroid variety with the same complex image. For H4 there is no exterior loop; normality follows instead from any birational five-ray source section when its image normality is part of the descendant input below. The general corank-one uniqueness theorem then gives $H^0(X_B,\omega_{X_B})=0$ for every normal active image of positive dimension.

## Divisor audit without smallness

The incidence map (1) need not be small. This causes no problem for poles on a normal target. A proper birational map to a normal variety is an isomorphism at the generic point of every target prime divisor. Every such divisor has one strict transform upstairs; poles on an exceptional incidence divisor whose image has codimension at least two do not become target poles.

For example, in H2 the incidence divisor $Y\subset L_{123456}$ can map birationally to a genuine target boundary. Its positive source has loops 7 and 8, so it is an established invertible positroid image. In H3 the full-support cyclic base facet contracts to the eight-dimensional locus containing $Z_4$ and is not a first boundary of the ten-dimensional parent. Lower bases are judged by their own generic recovery, as in the preceding lemma.

On an active full-height base B, the positive incidence family has four-dimensional convex-polytope fibers over $B_{>0}$. The source-cell interior theorem identifies its image interior with the image of the full positive source cell. Base strata of codimension at least two have incidence dimension at most $r+2$. The nonunique-recovery locus also has target codimension at least two. Thus a target first boundary must come from a noncontracted horizontal polytope facet or a noncontracted vertical divisor over a base positroid facet.

Different noncontracted incidence prime divisors cannot map to the same target prime divisor: the proper birational map identifies the corresponding discrete valuation rings. In particular, a horizontal and a vertical component cannot silently merge into one first divisor.

## General single-endpoint residue lemma

The following argument replaces the two-exterior-loop shortcut used for H1.

Suppose a noncontracted base facet $B'$ reduces the total number of independent positive coefficient rays from six to five. A generic positive point of its image has unique supported U by (1), and the five coefficient rays are independent. Its fiber in the **closed current parent source** is consequently a singleton. The corresponding source cell S has codimension two in $\Sigma_B$.

There are exactly two source positroid facets $D_1,D_2$ containing S. This is the thinness of the positroid closure poset; see Williams, [*Shelling totally nonnegative flag varieties*](https://arxiv.org/abs/math/0509129). Neither facet can be vertical over $B'$: a source facet would have dimension $r+4$, whereas all positive lifts over $B'_{>0}$ have dimension $(r-1)+4=r+3$. Since the base facet is irreducible, a vertical source facet containing S would have to lie over that same base divisor. Thus $D_1,D_2$ are two of the six coefficient-facet closures that dominate B.

At the generic positive point of S, the target boundary lies in the maximal-rank open set of the completed corank-one graph: a relative fiber jump by $\delta>0$ has target codimension at least $\delta+1$, so it cannot fill this target prime divisor. This is the global rank bound in [corank-one-normality-route.md](corank-one-normality-route.md#projective-fiber-and-global-rank-bound). The normal target is smooth at the generic point of that divisor. On the ordinary projection domain the parent map is therefore locally an affine-line bundle over a smooth target neighborhood. In particular the parent source is smooth there. This smoothness input is essential; unit positroid residues alone would not imply normal crossings on an arbitrary singular source.

The two source divisors meet transversely. Both are smooth at the generic point of S by their normality. The positroid form has divisor exactly $-\sum D$ and has no zero divisor. If the restriction of a local equation of $D_2$ to $D_1$ vanished to order greater than one at S, the residue on $D_1$ would have a higher-order pole at S. Its prescribed positroid residue has a simple pole there. Hence the intersection multiplicity is one, giving local parameters x,y for $D_1,D_2$.

The local positive source occupies one quadrant, say $x,y\geq0$. Indeed these are the only two local positive facets; adjacent occupied quadrants would put a proper positroid cell in the interior, while opposite occupied quadrants would fail the local manifold-with-boundary property of the closed positroid ball. The regular closed-cell and interior statements follow from Galashin–Karp–Lam, [*Regularity theorem for totally nonnegative flag varieties*](https://doi.org/10.1090/jams/983).

The affine fiber direction is transverse to both divisors. To see this using the actual source equations, the ideal of each $D_i$ in the parent is generated by its extra nonbasis Plücker coordinates. At the smooth generic point one of these is a local generator. Every Plücker coordinate is affine-linear along a corank-one fiber. If its derivative were zero, the entire local fiber would lie in $D_i$. The other facet would then leave a one-sided positive fiber interval, or both divisors would contain a positive interval in S, contradicting the singleton fiber.

Finally the two nonzero fiber derivatives have opposite signs. If they had the same sign, one direction along the affine fiber would enter $x,y>0$ and again give a positive interval. The cyclic six-ray circuit has alternating signs; its two three-simplex triangulations select respectively all positive-endpoint or all negative-endpoint coefficient facets. Therefore **exactly one** of the chosen three source sections contains S.

The image of S is a facet of that unique section, with a birational map. The positroid pole-center theorem identifies the target residue with the transported canonical form of S, with coefficient one. The other selected sections have lower-dimensional positive intersection with this boundary and cannot contribute a pole on its prime divisor. Near a generic boundary point outside those two closed images, the parent and the unique section image coincide, so their induced boundary orientations agree.

This proves unit normalization at a collapsed interval independently of how many exterior rays are present. It excludes a weight-two residue without assuming an unrestricted union theorem.

## Conditional gluing criterion

For one of the endpoint families, assume the following inputs on the original closed source and its base-face recursion.

1. The full-height source closures and the relative lower-height closures are identified exactly as positroid varieties. The base positive geometries and all their first faces are established, and the height cones have a fixed symbolic simplicial description on each base cell.
2. The six-ray full-height configuration is strictly positive. Five surviving independent rays give a four-simplex; four or fewer give a fiber of dimension at most three. The compactified generic limits agree with the actual closed source cones, retaining inherited loop or rank equations.
3. Every birational positroid descendant of the **entire original parent source** has normal complex image. It is sufficient to provide the actual finite list needed by the recursion, but coverage must include descendants behind contracted-facet branches. The source-to-image theorem then supplies their full positive geometries.
4. On the dense starting source chart, the canonical form has the unit factorization

$$
\Omega_{\Sigma_B}=\Omega_{B_{\geq0}}\wedge\Omega_{\Delta^5}.
\tag{3}
$$

    Each of the six coefficient facets is a source positroid facet. The same factorization is inherited along a noncontracted full-height base facet by taking the unit source residue.

Then every active full-height family reached by this recursion is a positive geometry, with dense-chart form

$$
\eta_B=\Omega_{B_{\geq0}}\wedge\Omega_{C_{6,4}}.
\tag{4}
$$

Here is the complete induction. The [adjugate valuation lemma](fiber-one-gluing.md#a-vertical-regularity-lemma) shows that a simplex form has no vertical pole at any complex base prime, and vanishes when its normalized vertex limit is degenerate. Thus (4) has only the horizontal polytope-facet poles and the base poles whose limiting fibers remain four dimensional. Spurious horizontal triangulation poles cancel over the base function field. The same argument works on a normal base-image model in H4; an auxiliary complex base divisor outside the positive base cannot acquire a new vertical pole.

A noncontracted horizontal tetrahedral face has four independent coefficient rays and unique generic recovered base. Its source image is birational, with its closed pair supplied by the positroid source closure. Its residue is the unit iterated coefficient residue of (3), hence its canonical form by input 3. A noncontracted five-ray vertical face is another birational descendant; the single-endpoint lemma proves its unit residue and the correct orientation. A noncontracted six-ray vertical face is the same construction over a strictly smaller base and is handled inductively. Contracted incidence divisors and lower-dimensional limiting fibers do not give target first boundaries.

All these source faces remain descendants of the original parent, so input 3 applies even when the current target has additional positive lifts in the original larger family. A singleton fiber only in the current family is not used to force membership in an original three-section tile. This is why full-parent descendant coverage replaces the narrower H1 tile-cover argument.

At base dimension zero, every active six-ray family is the ordinary cyclic four-polytope. Induction therefore terminates. Compactness and regular closure follow from the closed source; the source-cell interior theorem gives the smooth oriented interior. The divisor audit identifies the actual regularized first boundary pairs. The form (4) is nonzero on its dense product chart, and normal-image top-form vanishing gives uniqueness. All prescribed residues are canonical by the induction, so the complete recursive positive-geometry axioms follow.

## Current application input

The geometric and cone portions of inputs 1–2 are provided by the three family notes. H2 has 217 base cells; its cone dimensions are $4,3,2,1$ with counts $92,82,37,6$. H3 has 259 base cells; its cone dimensions are $5,4,3,2,1$ with counts $102,92,49,14,2$. In H3 the only full-height root base family with an extra generic recovery dimension is the full-support cyclic merge; it contracts. H4 uses the two-block support-face description, retaining every forced internal zero on a closed face.

The exact parent-descendant normality list is retained in [h-catalog.json](rank-three/h-catalog.json), with its source-to-proof dictionary in [rank-three-h-catalog.md](rank-three-h-catalog.md). The [endpoint image-class calculation](endpoint-height-class.md) proves six additional models normal by the multiplicity-free criterion. The remaining completed cases use the [global exact depth certificates](endpoint-height-cm.md), followed by the established $R_1$ theorem. These are normality proofs for the entire complex image, not only at its positive points.

The starting source factorization in input 4 is proved with coefficient one by the explicit cyclic-minor residues and Jacobians in [endpoint-height-unit.md](endpoint-height-unit.md). That calculation includes the base-dependent projective gauge in H4; no scalar is inferred merely from positivity.

## H2 and H4 theorem

For every positive $8\times7$ external matrix, let $Q_2$ and $Q_4$ be the compact images of the closed nonnegative source positroid varieties

$$
\Sigma_2=\{V:\operatorname{rank}C_{78}\leq1,\
\operatorname{rank}C_{1278}\leq2,\
\operatorname{rank}C_{5678}\leq2\},
$$

$$
\Sigma_4=\{V:\operatorname{rank}C_{1234}\leq2,\
\operatorname{rank}C_{5678}\leq2\}.
$$

**Theorem.** The ten-dimensional closed pairs

$$
(D_{1234}\cap D_{3456},Q_2),\qquad
(D_{1234}\cap D_{5678},Q_4)
$$

are positive geometries. Their canonical forms on the dense height chart are respectively $\Omega_{B_2}\wedge\Omega_{C_{6,4}}$ and $\Omega_{B_4}\wedge\Omega_{C_{6,4}}$, with the source-induced orientations and unit normalization.

**Proof.** The H2 geometry note supplies its exact closed source, the 217-cell cone classification, relative recovery, and the exterior-support divisor with loops 7 and 8. The H4 geometry note supplies the closed two-block base, the exact support-face height cones including inherited internal-zero constraints, and its recovery exceptions. Both identify the actual seventeen first-boundary pairs. The unit source factorization is established independently for both sources.

The H2 source has 7,655 birational positroid descendants, of which 425 have no source loop. The H4 source has 7,779 birational descendants, of which 547 have no source loop. Every one of these nonloop images now has a normality proof recorded by the full-parent catalog. All loop descendants are invertible seven-row images. Thus input 3 holds for the **whole parent closure** in both cases, including descendants outside the three initially selected sections.

All four inputs to the gluing criterion are therefore established. Its finite base-face induction proves the full closed recursive boundary axioms, the unit residues at five-ray collapses, absence of additional target poles, nonvanishing, and uniqueness. This proves the theorem.

The [unit comparison with the interval residue](interval-endpoint-inheritance.md#unit-comparison-for-the-q4-height-residue) identifies these forms with the corresponding horizontal residues of the q=4 interval candidate. It compares the two expressions through the same source positroid form and the same six-coefficient simplex, so the equality has coefficient one on the entire boundary variety. Cyclic copies inherit the theorem through the original positive external equivalence.

## Positive H3 recovery lemma

The H3 application can use fewer sources than the sufficient full-parent list. Its original source is

$$
\Sigma_3=\{V:\operatorname{rank}C_{1238}\leq2,\
\operatorname{rank}C_{5678}\leq2\}.
$$

Use the independent rows $Z_1,\ldots,Z_7$ to represent a target Y by a three-plane with matrix D on seven coordinates. The original base is recovered uniquely when both $D_{123}$ and $D_{567}$ have rank two and their row-combination kernel lines are distinct. The [H3 recovery classification](rank-three-h3.md#recovery-and-exceptional-image) shows that its failure is contained in

$$
\operatorname{rank}D_{123}\leq1,\qquad
\operatorname{rank}D_{567}\leq1,\qquad
Z_4\in Y.
\tag{5}
$$

**Lemma.** If $V\in(\Sigma_3)_{\geq0}$ has no source loop and does not have coloop 4, then its target lies outside (5). Consequently its target has unique base recovery in the original H3 incidence model.

**Proof.** Suppose $\operatorname{rank}D_{123}\leq1$. Then $\dim(Y\cap L_{4567})\geq2$. The physical-support rank-preservation theorem gives

$$
\dim(V\cap E_{4567})\geq2,
\qquad \operatorname{rank}C_{1238}\leq1.
$$

Because the source is loop-free, $C_8\ne0$. Thus the line spanned by $C_{1238}$ is contained in the plane spanned by $C_{5678}$, whose rank is at most two by the parent condition. Every column except 4 lies in that plane. Rank three therefore makes 4 a coloop, a contradiction. The other rank-one case is symmetric. Finally, $Z_4\in Y$ implies $e_4\in V$ by the singleton interval-rank identity, again making 4 a coloop.

The loop-free qualification is essential. If $C_8=0$, the line spanned by $C_{123}$ need not lie in the plane spanned by $C_{567}$, so a rank-one endpoint restriction can occur without coloop 4. Such source faces are already known invertible loop images and will be handled separately. This proves the lemma.

## H3 boundary coverage and theorem

Consider any birational source face S needed by the full-height base induction: a five-ray vertical face or a noncontracted tetrahedral horizontal face. There are three cases.

* If S has a source loop, its whole image pair is an established invertible seven-row positroid geometry.
* If S has coloop 4, its descendants retain that coloop. The current H3 parent catalog contains 84 loop-free birational coloop-4 descendants, and every one already has a normality proof. Contracting the coloop gives the established rank-two image cases; together with loop descendants, the source-to-image theorem proves their full positive geometries.
* Otherwise the positive open cell of S is loop-free and has no coloop 4. The lemma gives unique base recovery in the **original** H3 parent, not merely in the current smaller family. The original closed source has the full cone $K(T)$ over its base closure. At a five-ray face its map is injective; at a cyclic-polytope tetrahedron the facet functional forces the two omitted coefficients to vanish, and the remaining four are independent. Therefore the entire original positive source fiber is a singleton. This statement also excludes a different lift with exterior coefficient zero: any such lift would belong to the same uniquely recovered T and the same closed height cone.

In the last case, the three original closed section images cover the parent. The unique positive lift must therefore lie in one of their closed source sections. A finite union of their algebraic closed intersections covers the Zariski-dense positive cell of S; irreducibility puts the whole source closure S in one selected section. All birational descendants of those selected sections already have normal images, so the complete closed image pair of S is a positive geometry.

This proves the normality and recursive geometry of **every birational boundary actually used** by the H3 induction. It does not assert that every birational descendant of the original eleven-dimensional source belongs to a selected section. In particular, source 7597 is connected, has no coloop, and lies outside every selected section. It therefore cannot be one of the required five-ray or tetrahedral source faces described above. Its standalone complex-image normality is a stronger separate assertion and is not an input to this boundary proof.

**Theorem.** For every positive $8\times7$ external matrix, the closed H3 pair

$$
(D_{1234}\cap D_{4567},\ \Phi_Z((\Sigma_3)_{\geq0}))
$$

is a positive geometry. On the dense height chart its canonical form is

$$
\Omega_{B_3}\wedge\Omega_{C_{6,4}},
$$

with the source-induced orientation and coefficient one.

**Proof.** The 259-cell cone and recovery classification, exact closed-source description, and unit source form are established in the H3 geometry and source-form notes. The preceding coverage supplies the needed birational boundary pairs, which is the precise alternative permitted in input 3 of the gluing criterion. Every surviving full-height vertical face is handled by smaller-base induction; the sole extra full-support cyclic family contracts and supplies no first boundary. The criterion therefore proves all closed recursive residues, pole support, nonvanishing, and uniqueness. No standalone normality conclusion for model 7597 is used.

The same [unit interval-residue comparison](interval-endpoint-inheritance.md#unit-comparison-for-the-q4-height-residue) applies to H3. Thus all H2–H4 canonical forms proved in this note equal the corresponding q=4 horizontal residues with coefficient one. The endpoint-inheritance argument then treats the mixed and wrapping shorter-interval horizontal pairs as actual recursive boundaries of these completed geometries.
