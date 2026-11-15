# Tree amplituhedron positive geometry exploration

The exploration began on 2026-11-15 after a full reading of [ENTRY.md](../ENTRY.md), the [input provenance](../input/README.md), and the [specified proposition](../input/06-tree-amplituhedron-positive-geometry.md). **The current derivation proves the full specified statement for $k=2$ and every $n\geq6$, with the required Zariski-generic positive-data quantifier; independent review is pending. It also proves the stronger all-positive statement for $n=6,7,8$. The universal proposition remains unresolved for higher rank.** Five exploration batches now include a complete rank-three short-gap facet and a finite reduction of the remaining $(3,8)$ facet boundaries. No novelty or priority claim is made.

## Resolved rank

The [rank-two theorem](rank-two-theorem.md) assembles the proof for all $n\geq6$:

* Every cyclic-interval incidence region with interval size at most four is a positive geometry for every positive external matrix and every $n$. The proof includes its closure, all first boundaries, and unit residues.
* A physical facet is the regularized union of at most two such interval phases on selected external configurations.
* Generic strict gluing follows by decreasing the supported interval size. Horizontal boundary varieties from different phases are generically distinct; shared vertical boundaries are smaller unions with nonzero canonical forms. A finite exceptional-locus construction supplies one nonempty real Zariski-open set.
* Canonical facet forms glue by oriented residue balance and lift uniquely through the boundary dualizing sheaf. This proves ambient existence and all recursive axioms without requiring an explicit general numerator.

The [seven-point theorem](seven-point-theorem.md) additionally gives an explicit six-term eight-form and exact denominator calculations. The [eight-point facet proof](../work/eight-point-facet.md) removes the generic restriction in the new two-phase case at $n=8$. The previously known elementary families $k=1$ and $n=k+4$ remain established inputs. No claim here resolves the higher-rank nontrivial range.

## Strongest partial result

Let $Z$ have positive ordered maximal minors and let $\mathcal F$ be a finite family of physical four-label supports $I=\{i,i+1,j,j+1\}$. Then

\[
\mathcal A_{n,k,4}(Z)\cap\bigcap_{I\in\mathcal F}D_I\ne\varnothing
\quad\Longleftrightarrow\quad
\exists\,T\subset[n],\ |T|=k,\ T\cap I\ne\varnothing\text{ for every }I\in\mathcal F.
\]

This follows from the sign-definite Cauchy–Binet expansion of each physical bracket. For necessity, any nonzero source Plücker basis meets every support. For sufficiency, the coordinate $k$-plane indexed by $T$ gives a witness. The underlying positivity lemma is established literature; the full deduction is in [the obstruction route](../work/obstruction-route.md).

More than $k$ pairwise disjoint supports therefore have no common zero in the amplituhedron. In particular, the higher-genus curve constructed from $4k-1$ disjoint supports in the supplied Koefler–Pavlov–Sinn paper is disjoint from the positive region. This establishes the suggested disjointness statement for that construction. Membership in a particular formal definition of the “residual arrangement” is a separate issue.

## Rank-three boundary reduction

The [rank-three checkpoint](rank-three-reduction.md) records the current $(3,8)$ state. Each of its three facet types has one full-dimensional source phase:

| Support | Source description | Current result |
| --- | --- | --- |
| $1234$ | Exterior block $5678$ of rank at most two | Closed source, small incidence model, vertical form limits, eighteen first-boundary targets |
| $1245$ | Loop 3 and cyclic minor $\Delta_{678}=0$ | Full positive geometry under an invertible seven-row map |
| $1256$ | Parallel adjacent pairs $34$ and $78$ | Exact compact positroid image, quadrilateral–Grassmannian incidence model, ten first-boundary targets |

The short-gap result holds for every positive external matrix and its cyclic copies. The other two facets are not yet proved positive geometries.

The [exact facet catalog](../work/rank-three-facet-catalog.md) enumerates all 26,799 rank-three positroids on eight labels and identifies these maximal phases and their image dimensions. The [core catalog](../work/rank-three-core-catalog.md) records the 302 loop-free descendants of the balanced phase, including the twenty-one nine-dimensional images in eight marked-symmetry classes. These are source and image descriptions, not a substitute for recursive boundary proofs.

The [adjacent-row collision calculation](../work/rank-two-collision.md) proves that the lower seven-point canonical form tends to the normalized positive-Grassmannian form without a collision pole. Combined with the single-cofactor limit in [the rank-three interval reduction](../work/rank-three-interval.md), it settles vertical pole control of the consecutive-facet candidate.

The remaining horizontal regions are the H endpoint-block height families and the U parallel-pair families. Their dense fibers and ambient varieties are controlled; the full base degeneration and boundary recursion are not. The six balanced horizontal boundaries are the same U-type regions encountered from consecutive facets, so a proof cannot use the two unfinished facet theorems circularly.

## Incidence and rationality

For a nonnegative source plane $V$, a physical support $I$, and $L_I=\operatorname{span}\{Z_i:i\in I\}$, sign variation gives

\[
\dim(VZ\cap L_I)=\dim(V\cap\mathbb R^I)
=\min_{T\text{ a basis of }V}|T\cap I|.
\]

Thus simultaneous incidence-rank conditions have an exact finite feasibility criterion: there must be a $k$-subset meeting each support in at least its required rank. This treats singular loci of individual physical divisors as well as their ordinary vanishing equations. See [the singular boundary route](../work/singular-boundary.md).

Every such inverse image is a union of entire positroid cells. Its positive image has Zariski closure with unirational irreducible components, because each component is the closure of a rational image of a rational positroid variety. This statement concerns the closure of the physically reached locus; it does not cover every complex intersection component. The full finite-union proof is in [the transfer route](../work/m2-transfer.md).

The second batch extends the rank formula to every cyclic interval $J$ of size $q\leq k+4$:

\[
\dim(VZ\cap\operatorname{span}Z_J)
=\max\{q-4,\dim(V\cap\mathbb R^J)\}.
\]

This controls the nested three-plane and five-plane incidences arising from consecutive physical supports, including their singular ranks. The complete proof is in [cyclic interval incidence](../work/interval-incidence.md).

## A boundary invisible to physical zero patterns

For $(k,n)=(2,7)$, the intersection $D_{1234}\cap D_{2345}$ has two six-dimensional components. One is

\[
S=\operatorname{Gr}(2,\operatorname{span}(Z_1,\ldots,Z_5)),
\qquad
S_{\geq0}\simeq\operatorname{Gr}_{\geq0}(2,5).
\]

Its five-dimensional contact with the other component is the genuine cyclic boundary $\Delta_{15}=0$ of this positive Grassmannian. Nevertheless, generic positive points on the contact and in the interior of $S_{\geq0}$ have exactly the same physical zero set $\{1234,1245,2345\}$.

This proves that full intersections of the original physical divisors do not exhaust the recursive boundary varieties. Component selection introduces new boundary equations. The example does not obstruct positive geometry: its additional boundary is itself a familiar Schubert geometry.

The [rank-two experiment](../work/rank-two-experiment.md) includes the complete geometric argument and reproducible exact-arithmetic code. It enumerates 1,611 source positroid cells and certifies every image dimension. The 932 physical-zero signatures are explicitly not a face count. Because all positive corank-one external matrices are equivalent, these image dimensions hold for every positive $Z$ in this family.

The [affine configuration model](../work/affine-configuration.md) makes the example concrete: the two components are a coincidence of two labeled planar points and a four-point collinearity. Their contact adds a collinearity equation that is not one of the original physical equations.

## Form reduction

The explicit rational BCFW candidates are sums of wedges of $d\log$ functions. A local uniformizer calculation proves that they have at most simple divisorial poles, including on smooth birational models, and that their complete iterated residues are integers. It does not force those integers to be $\pm1$, cancel all unwanted poles, or prove nonzero residues on every actual boundary. See [the boundary route](../work/boundary-route.md).

The [positroid pole-center theorem](../work/positroid-pole-center.md) now proves a stronger source statement: every polar valuation of a positroid canonical form is centered on a positroid subvariety. For a birational amplituhedron projection to a normal image, no new poles can arise over complex indeterminacy. Its target poles are precisely dimension-preserving source-facet images, with birational residue matching and coefficient one. This controls poles; the target's closed real boundary pairs still require their own positive-geometry proofs.

Top-level uniqueness follows from $K_{\operatorname{Gr}(k,k+4)}=-(k+4)H$. Each physical Schubert divisor is normal and also has no regular top forms, so first-boundary uniqueness is available as well. More generally, the top residue map identifies

\[
H^0(X,\omega_X(D))\simeq H^0(D,\omega_D)
\]

for the reduced actual boundary $D$. This reduces top-form existence to gluing the prescribed facet forms as a section of the boundary dualizing sheaf. Singular compatibility and the recursive existence problem remain. The derivation, established families $k=1$ and $n=k+4$, and a necessary caution about counting actual facets are in [the basic reduction](../work/base-reduction.md).

The second batch proves that every irreducible component of an intersection of two physical divisors is rational, normal, and has rational singularities. A common auxiliary basis makes both divisors positroid varieties. When their four-planes overlap in dimension three, the intersection splits into two Schubert components; their common codimension-three locus is also Schubert. Thus prescribed-form uniqueness now holds on every actual codimension-two boundary variety. See [two divisor geometry](../work/two-divisor-geometry.md).

There is also a successful local existence calculation. On the chart

\[
Y=\begin{pmatrix}1&0&a&b&c&d\\0&1&e&f&g&h\end{pmatrix},
\]

the explicit six-term candidate has double residue along $ch-dg=0$, then $h=0$, equal, up to the common orientation, to

\[
\frac{da\wedge db\wedge dc\wedge de\wedge df\wedge dg}
{a\,g\,(af-be)(bg-cf)}.
\]

This is exactly the canonical form of the component $S_{\geq0}$ above; its pole at $g=0$ detects the hidden recursive boundary. The determinant expression and exact symbolic calculation are retained in [the corank-one route](../work/corank-one-route.md). This verifies one recursive branch, not all branches of the candidate.

## Regularization and image structure

The [noninterval calculation](../work/noninterval-incidence.md) proves that a five-plane incidence rank can change inside one positive source positroid cell, for every $k\geq2$ and $n\geq k+5$. Thus the interval formula cannot be extended merely by dropping its interval hypothesis.

In the concrete $(2,7)$ separated-support intersection, the raw set $B(\mathbb R)\cap\mathcal A$ contains a four-dimensional appendage outside its closed positive-Grassmannian region. The [parent-pair calculation](../work/boundary-regularization.md) proves that the genuine recursive boundary region is the regularized positive Grassmannian; the appendage is not part of that pair. A nonface complex component can therefore meet the positive region. The rule of deleting every nonface intersection component, used as an assumption in the earlier conditional Hodge reduction, fails in this example.

For arbitrary corank-one $n=k+5$, [the image-structure argument](../work/global-obstruction.md) proves stable rationality of positroid image closures, degree one for generically finite projections, and normality and rational singularities on the maximal coefficient-rank locus. Every positive target point has a fiber vertex giving a local isomorphism from a positroid image chart. These charts can have different dimensions and are not automatically the recursively prescribed boundary pairs.

The [rank-three fiber argument](../work/rank-three-fiber.md) now proves constant fiber dimension on every positive positroid cell for $(k,n)=(3,8)$. Each cell image is smooth and contractible. The proof uses a complete rank-three case split, not a finite catalog test. This removes interior fiber-rank jumping as an obstruction in that case, but does not identify the frontier or the recursively regularized boundary pairs.

The [normality investigation](../work/projected-image-normality.md) gives explicit counterexamples to inferring global image normality from a normal affine-linear source, or even from a smooth proper source with reduced projective-space fibers. The relevant sufficient replacements require image depth conditions, regular local sections, or specific sheaf and formal-neighborhood identities. No general normality descent is assumed in the rank-three reduction.

## Facet extension

The [extension theorem](../work/facet-extension.md) proves that, for tree amplituhedra, full positive geometry of every actual oriented facet pair is sufficient for the full ambient statement. Normal Schubert facets and generic transversality of their pair intersections provide the local setting. The oriented boundary-of-boundary identity, together with signed canonical-form additivity, balances the further residues. An explicit local logarithmic construction glues the forms in $\omega_D$, and $H^0(X,K_X)=H^1(X,K_X)=0$ supplies the unique lift.

The hypothesis requires the full facet recursion and the induced orientations. It does not infer positivity from unoriented regions or from a top-level residue formula alone.

## Current obstruction

The recent $m=2$ proof removes residual strata and uses a recursive Hodge criterion, with unirational face varieties and rational singularities. Its target positroid stratification does not transfer directly to the separated-pair equations for $m=4$. The version-locked author source is retained and its metadata corrected in the input record.

For higher rank, the main unresolved requirement is positive geometry of the actual oriented facet pairs, with a boundary description closed under taking their Euclidean boundaries. The hidden-boundary example rules out closure using only the original physical vanishing sets. The noninterval rank counterexample also prevents a universal basis-only description. The extension theorem removes a separate ambient-form existence obligation once those facet questions are settled.

Corank-one positive fibers are convex polytopes, yet coverage by images of loop-containing source cells fails even near a smooth physical facet. The [consecutive-four construction](../work/consecutive-facet.md) gives a dense chart over a positive three-simplex with fiber $\mathcal A_{n-1,k-1,4}$ and positive quotient data. Its full compactification is now proved for $(2,7)$ in [the closure argument](../work/consecutive-facet-closure.md). A rank-three counterexample still prevents unqualified extension of the source-coordinate reduction through higher-rank singular incidence.

For rank two, the previously open larger-$n$ gluing is now proved in [the strict gluing theorem](../work/rank-two-gluing.md), using [the real-interior lemma](../work/interval-union-interior.md) at singular as well as smooth contacts. The generic restriction excludes coincident horizontal boundary varieties from different phases. Resolving exceptional positive rank-two data would be stronger than the specified proposition and is not the current priority.

## Next investigation

Continue toward the higher-rank part of the universal proposition; do not rerun unchanged lower-rank proofs as a substitute for new progress.

1. Prove the closed H height-family recursion, starting with its six-dimensional base $\operatorname{Gr}_{\geq0}(2,5)$. Handle adjacent parallelism and loop degenerations of that base, not only its open convex-height cone.
2. Prove the U parallel-pair boundary families independently. Use the finite core catalog to organize their first boundaries; do not assume the balanced facet's positivity to prove a boundary needed for that same facet.
3. Identify the H and U canonical forms with the candidate residues with unit normalization. These results would complete the $(3,8)$ facet proof and permit ambient extension.
4. Develop the positroid-specific normality or formal-neighborhood mechanism, or find a genuine recursive obstruction for higher rank. The general proposition remains active.

Keep the general proof route open: a uniform description of these boundary varieties, together with a compatible dualizing section or the residual-deletion criterion, could avoid an exhaustive enumeration. The next batch should develop that description rather than rerun the unchanged catalog or recheck the established partial lemmas.
