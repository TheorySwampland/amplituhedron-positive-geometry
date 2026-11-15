# Tree amplituhedron positive geometry exploration

The exploration began on 2026-11-15 after a full reading of [ENTRY.md](../ENTRY.md), the [input provenance](../input/README.md), and the [specified proposition](../input/06-tree-amplituhedron-positive-geometry.md). **The general proposition remains unresolved.** Two exploration batches have produced incidence reductions, uniform geometry through codimension two, an exact rank-two catalog, and a successful residue calculation on a recursive boundary missed by the original physical zero pattern. These deductions await independent review; no claim of novelty is made.

## Strongest partial result

Let $Z$ have positive ordered maximal minors and let $\mathcal F$ be a finite family of physical four-label supports $I=\{i,i+1,j,j+1\}$. Then

\[
\mathcal A_{n,k,4}(Z)\cap\bigcap_{I\in\mathcal F}D_I\ne\varnothing
\quad\Longleftrightarrow\quad
\exists\,T\subset[n],\ |T|=k,\ T\cap I\ne\varnothing\text{ for every }I\in\mathcal F.
\]

This follows from the sign-definite Cauchy–Binet expansion of each physical bracket. For necessity, any nonzero source Plücker basis meets every support. For sufficiency, the coordinate $k$-plane indexed by $T$ gives a witness. The underlying positivity lemma is established literature; the full deduction is in [the obstruction route](../work/obstruction-route.md).

More than $k$ pairwise disjoint supports therefore have no common zero in the amplituhedron. In particular, the higher-genus curve constructed from $4k-1$ disjoint supports in the supplied Koefler–Pavlov–Sinn paper is disjoint from the positive region. This establishes the suggested disjointness statement for that construction. Membership in a particular formal definition of the “residual arrangement” is a separate issue.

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

## Current obstruction

The recent $m=2$ proof removes residual strata and uses a recursive Hodge criterion, with unirational face varieties and rational singularities. Its target positroid stratification does not transfer directly to the separated-pair equations for $m=4$. The version-locked author source is retained and its metadata corrected in the input record.

The main unresolved requirement is a description of actual recursive boundary pairs that is closed under taking their Euclidean boundaries. The hidden-boundary example rules out closure using only the original physical vanishing sets. Two-divisor components and consecutive interval rank flags are now accessible, but deeper component intersections and noninterval incidence configurations still need control.

Corank-one positive fibers are convex polytopes, yet coverage by images of loop-containing source cells fails even near a smooth physical facet. The [consecutive-four facet construction](../work/consecutive-facet.md) gives a dense incidence chart over a positive three-simplex with fiber $\mathcal A_{n-1,k-1,4}$ and explicit positive quotient data. For $(2,7)$ the fiber is a six-vertex cyclic four-polytope. Its generic base-boundary degenerations are computed, but a rank-three example shows that the source-coordinate reduction cannot extend unqualified through singular incidence. A full boundary compactification is still necessary. Normality, residue compatibility, nonvanishing, and unit normalization beyond the established cases remain unresolved.

## Next investigation

Continue from the computed $(k,n)=(2,7)$ model and the uniform incidence results.

1. Enlarge the boundary description to include component-specific rank flags, starting with the separated adjacent-pair plus three-label-block configuration.
2. Extend the consecutive-four facet incidence chart across its degenerations, preserving the real boundary and residue data.
3. Use the exact candidate to follow branches beyond the demonstrated positive-Grassmannian component, including their contacts and normalization where needed.
4. Seek a uniform closure theorem for these boundary operations, rather than treating the catalog as a proof of the general proposition.

Keep the general proof route open: a uniform description of these boundary varieties, together with a compatible dualizing section or the residual-deletion criterion, could avoid an exhaustive enumeration. The next batch should develop that description rather than rerun the unchanged catalog or recheck the established partial lemmas.
