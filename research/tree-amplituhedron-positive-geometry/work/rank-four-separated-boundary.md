# Rank-four separated boundary

Date: 2026-11-15. Status: exact local source-boundary classification and complete ambient normality through two noncollapsed steps; independent review pending. The depth-two calculation visits 75 sources and does not enumerate \(\operatorname{Gr}(4,9)\). Full positive geometry of the separated facet is not asserted here.

The subsequent [third-boundary extension](rank-four-third-boundary.md) now retains 319 sources in total: the 75 below and 244 new dimension-twelve sources. The completed normality depth remains two; the new layer has 179 matched images and 65 unmatched sources in 19 pending complex models. The original 23-model target list is preserved.

## Result

For the balanced separated source

\[
\Pi_0=\{V\in\operatorname{Gr}(4,9):
 r_{34}\leq1,\quad r_{789}\leq2\},
\qquad r_A=\operatorname{rank}C_A,
\tag{1}
\]

there are exactly eleven source positroid facets. All have source and image dimension fourteen. Every one has a normal image by the invertible-loop, disjoint-block, two-chain, or two-physical-divisor theorem.

At the next step, after closing and pruning the loop branches, there are 63 distinct source cells of dimension thirteen. Every encountered source facet still preserves dimension. Forty-seven images are covered by the initial structural classes. The other sixteen crossing sources represent eight complex models; their complete triple-intersection and residual-linkage proofs are now in [rank-four-triple-image.md](rank-four-triple-image.md). Thus all 63 second-level image ambients are normal.

Each of those sixteen sources, and each of their dual matroids, fails laminarity intrinsically. Explicit intersecting circuits with incomparable closures certify this using the theorem of Fife–Oxley. Thus the class of laminar sources is not closed under the actual noncollapsed boundary recursion, even at the second step. The completed crossing-image argument supplies the extra normality mechanism needed at this level.

A particularly small source outside both laminar classes is

\[
\boxed{
 r_{34}\leq1,\quad
 r_{567}\leq2,\quad
 r_{789}\leq2,\quad
 r_{56789}\leq3.
}
\tag{2}
\]

It is a birational thirteen-dimensional positroid image, now normal by [common-two-plane Schubert linkage](rank-four-crossing-linkage.md).

## Source and local cover algorithm

The [corank-one separated-facet theorem](corank-one-separated-facet.md) identifies the entire regularized facet on \(D_{1256}\) with the compact positive image of (1). Its source has dimension fifteen, projects birationally, and has bounded affine window

\[
[6,7,4,8,10,11,9,12,14].
\]

There are 99 source bases. They are exactly the four-subsets B with

\[
|B\cap34|\leq1,\qquad |B\cap789|\leq2.
\]

The [local script](rank-four/separated-boundary.py) obtains the Grassmann necklace by cyclic greedy minima and checks that its Gale inequalities reconstruct this exact basis mask. For each current bounded affine permutation f, it tests only the affine reflections \(t_{ij}\) with

\[
0\leq i<9,\qquad i<j<i+9.
\]

It retains those for which \(f t_{ij}\) is bounded and its affine length is one greater. These are exactly the covers in affine Bruhat order, hence source positroid facets with dimension one smaller. A larger displacement cannot remain bounded: it would put the reflected value above its permitted window. Every accepted cover's basis mask is additionally checked to be a strict subset of the parent's mask. The order-to-source correspondence is the bounded-affine description of positroid closure order. [Knutson–Lam–Speyer, *Positroid Varieties: Juggling and Geometry*](https://arxiv.org/abs/1111.3660).

Only the local interval below (1) is explored. The output [separated-boundary.json](rank-four/separated-boundary.json) retains these 75 windows, masks, necklaces, exact rank presentations, physical vanishing sets, cover arrows, and fiber witnesses, together with the later depth-three extension. Source loops close an already known invertible-image branch, so their descendants are not re-enumerated.

## Exact fiber dimension

Every descendant retains the parallel-pair condition on 34. A source loop forces the corank-one affine lift direction to vanish. Without loops, the line \(L=\operatorname{span}(C_3)=\operatorname{span}(C_4)\) is nonzero and contains every possible fiber direction.

The [fiber criterion](rank-four-fiber-criterion.md) therefore gives

\[
\dim U=
\begin{cases}
1,&r_M(J\cup\{3\})=r_M(J)
  \text{ for every deficient cyclic interval }J,\\
0,&\text{otherwise}.
\end{cases}
\tag{3}
\]

All ranks in (3) are matroid ranks computed exactly from the basis mask. This is a closure test, not the weaker test that label 3 literally lies in J. The formula is pointwise on the positive source cell for positive external data. For arbitrary full-support complex kernels, the same generic dimension follows by diagonal-torus transport; a pointwise formula at arbitrary complex source matrices is not assumed.

Rank four and external row rank eight both use the negative wrapped-column twist. The criterion's sign argument preserves the alternating restricted kernel. The source and target dimensions are consequently exact, not sampled numerical ranks. Every cover retained in the present two-step calculation has fiber dimension zero.

## All eleven first facets

Every row below retains (1), except that a stronger parallel pair makes the original 789 bound redundant. The added condition denotes the exact positroid source closure.

| Added condition | Affine window | Other physical divisor | Normality mechanism |
| --- | --- | --- | --- |
| \(C_3=0\) | \([6,7,3,8,10,11,9,13,14]\) | \(D_{1245}\) | Invertible eight-row image |
| \(C_4=0\) | \([6,7,8,4,10,11,9,12,14]\) | \(D_{2356}\) | Invertible eight-row image |
| \(r_{78}\leq1\) | \([6,7,4,9,10,11,8,12,14]\) | \(D_{1569}\) | Disjoint blocks 34 and 78 |
| \(r_{89}\leq1\) | \([6,7,4,8,10,11,12,9,14]\) | \(D_{1267}\) | Disjoint blocks 34 and 89 |
| \(r_{12345}\leq3\) | \([5,7,4,8,10,11,9,12,15]\) | \(D_{6789}\) | Two chains |
| \(r_{23456}\leq3\) | \([7,6,4,8,10,11,9,12,14]\) | \(D_{1789}\) | Two chains |
| \(r_{12789}\leq3\) | \([6,7,4,8,10,12,9,11,14]\) | \(D_{3456}\) | Two chains |
| \(r_{16789}\leq3\) | \([6,7,4,8,11,10,9,12,14]\) | \(D_{2345}\) | Two chains |
| \(r_{56789}\leq3\) | \([6,7,4,10,8,11,9,12,14]\) | \(D_{1234}\) | Two chains |
| \(r_{34567}\leq3\) | \([6,8,4,7,10,11,9,12,14]\) | \(D_{1289}\) | Two physical divisors |
| \(r_{12349}\leq3\) | \([6,7,4,8,10,11,9,14,12]\) | \(D_{5678}\) | Two physical divisors |

The image of each row has dimension fourteen and lies in the displayed divisor together with \(D_{1256}\). It is therefore an irreducible component of that pure fourteen-dimensional intersection. All such components are normal with rational singularities by [two-divisor geometry](two-divisor-geometry.md), independently of the more specific source presentations.

For the two loop rows and the two disjoint-pair rows, the two physical four-spaces overlap in three dimensions; the source image selects the component with a two-dimensional intersection with their five-dimensional sum. The other seven rows have irreducible two-divisor ambient intersections. This identifies the appropriate ambient component without replacing its closed positive region by a raw ambient intersection.

The disjoint and two-chain source descriptions are also certified directly by the [disjoint-block theorem](separated-descendant-normality.md) and [two-chain theorem](separated-quiver-extension.md). The last two rows are exchanged by the parent-preserving reflection; the exact shadow of the \(34567\) row is already proved in the latter note.

The birational frontier theorem makes these eleven noncontracted source facets the actual first-boundary pairs. This establishes their ambient normality, not yet their complete recursive positive geometries: those require the lower rows discussed next.

## Second boundary and structural class

The second-level distribution is:

| Normality mechanism | Number of source cells |
| --- | ---: |
| Invertible loop image | 21 |
| Disjoint blocks | 2 |
| Two chains | 18 |
| Branched laminar family | 4 |
| Fixed four-plane and three-plane incidence | 2 |
| Triple-intersection or Schubert-linkage model | 16 |
| Total | 63 |

These are source-cell counts; no claim that all complex ambients are distinct is made. All 63 are genuine noncollapsed source facets of at least one first-level source, so their normality is an actual recursive need rather than a list of arbitrary complex intersections.

The four newly applicable branched laminar presentations are

\[
(34:1,\ 89:1,\ 123489:3),\qquad
(34:1,\ 789:2,\ 1234789:3),
\]
\[
(34:1,\ 78:1,\ 345678:3),\qquad
(34:1,\ 789:2,\ 3456789:3),
\tag{4}
\]

where \(A:r\) denotes \(r_A\leq r\). Each source is exactly the displayed rank locus, not a chosen component of a larger one. The [laminar shadow theorem](laminar-shadow-normality.md) consequently supplies normality with rational singularities for all four.

The two additional sources with a simple image description are obtained by adjoining

\[
r_{123459}\leq3\quad\text{or}\quad r_{234567}\leq3
\tag{5}
\]

to (1). Their images are respectively

\[
\{Y:Y\cap L_{1256}\ne0,\ Y\cap L_{678}\ne0\},
\qquad
\{Y:Y\cap L_{1256}\ne0,\ Y\cap L_{189}\ne0\}.
\tag{6}
\]

To prove equality and normality, the fixed four-plane and three-plane in each case intersect in one dimension. Choosing independent witness lines and then a four-plane containing their span gives dimension \(3+2+8=13\). Coincident witnesses form a family of dimension at most twelve. The three-plane incidence alone is a fourteen-dimensional Schubert variety; cutting by the four-plane incidence is a nonzero Cartier divisor, hence pure of dimension thirteen. There is therefore one thirteen-dimensional component. The source image lies in it and has the same dimension. A common coordinate basis makes both fixed subspaces intervals, so the irreducible component is a positroid variety in that auxiliary basis and is normal with rational singularities. This proves (6), including all rank-degenerate target points.

## Intrinsic obstruction to a laminar replacement

For every source, the script constructs all circuits of size at most four and their closures. The rank bounds on these proper circuit closures give an exact presentation: every nonbasis four-set contains one such circuit and is excluded by its closure rank, while every source basis satisfies the bounds. Redundant constraints are removed only after checking equality of all 126 basis bits.

A crossing presentation does not by itself prove that no other laminar presentation exists. The intrinsic certificate used here is [Fife–Oxley, *Laminar matroids*, Theorem 1.1](https://www.math.lsu.edu/~oxley/LaminarMatroids_revised.pdf): a matroid is laminar precisely when any two intersecting circuits have comparable closures. The script stores an explicit violating pair for each of the sixteen initially unmatched sources. This excludes every laminar coordinate-rank presentation, even after arbitrary relabeling.

The same test is applied to the dual matroid, using

\[
r_{M^*}(S)=|S|-4+r_M([9]\setminus S).
\]

All sixteen fail the dual test as well. Thus the dual-laminar extension does not remove this first crossing layer.

For the concrete source (2), circuits \(567\) and \(789\) have rank-two closures \(567\) and \(789\). They intersect in 7 and neither closure contains the other. In its dual, circuits \(1234\) and \(1256\) have incomparable rank-three closures and intersect in \(12\). These are short, independently readable certificates of both failures.

## The first crossing configuration

Source (2) is reached in either order through the two known-normal first facets

\[
r_{56789}\leq3,
\qquad r_{34567}\leq3.
\]

The final source has affine window

\[
[6,8,4,10,7,11,9,12,14],
\]

92 bases, source dimension thirteen, and fiber dimension zero. Its exact basis mask is

    0xff3fc003fdffffe07fbffffc1ffffe

with bit i corresponding to the i-th lexicographic four-subset of \([9]\). Its target lies in

\[
D_{1256}\cap D_{1234}\cap D_{1289}.
\tag{7}
\]

The two-plane blocks 567 and 789 overlap in their common coordinate 7 and span a block of rank at most three. The retained parallel block 34 is disjoint from that five-label block. This is a small crossing configuration with a shared singleton and a union-rank condition. Its normality is not a consequence of either the direct or dual laminar theorem. The new linkage proof identifies the other component of (7) as a Cohen–Macaulay Schubert variety, proves the triple scheme reduced, and applies residual linkage. This additional argument is essential: Cohen–Macaulayness of a triple Cartier intersection alone would not prove the same property for an individual component.

A second useful representative retains (1) and adds \(r_{12345},r_{56789}\leq3\). It has window \([5,7,4,10,8,11,9,12,15]\), 94 bases, and source/image dimension thirteen. Its source obstruction is given by circuits \(1235\) and \(5678\), whose closures \(12345\) and \(56789\) meet in 5 and are incomparable. This gives the crossing of two nested gap extensions, rather than two rank-two planes inside one block.

## Eight complex target models

The sixteen initially unmatched positive source cells reduce to eight complex matroid models under arbitrary \(S_9\). The [grouping script](rank-four/separated-model.py) uses exact circuit-incidence graph isomorphism and verifies the resulting permutation on every basis bit. The [model record](rank-four/separated-model.json) retains the permutations, full source windows, and both nonlaminar certificates. The completed [triple-image table](rank-four/triple-image.json) records normality for all eight. Full-support kernel transport transfers complex normality between these models; it does not identify their positive regions or orientations.

All rows retain (1). These are the additional conditions for the eight representatives:

| Representative affine window | Additional condition | Number of source cells |
| --- | --- | ---: |
| \([5,7,4,8,10,12,9,11,15]\) | \(r_{12345},r_{12789}\leq3\) | 2 |
| \([5,7,4,8,11,10,9,12,15]\) | \(r_{12345},r_{16789}\leq3\) | 4 |
| \([5,8,4,7,10,11,9,12,15]\) | \(r_{12345},r_{34567}\leq3\) | 2 |
| \([6,7,4,8,10,12,9,14,11]\) | \(r_{129}\leq2,\ r_{12789}\leq3\) | 2 |
| \([6,7,4,8,11,10,9,14,12]\) | \(r_{12349},r_{16789}\leq3\) | 2 |
| \([6,7,4,10,8,11,9,14,12]\) | \(r_{12349},r_{56789}\leq3\) | 2 |
| \([6,7,4,10,8,12,9,11,14]\) | \(r_{12789},r_{56789}\leq3\) | 1 |
| \([6,8,4,7,10,11,9,14,12]\) | \(r_{34567},r_{12349}\leq3\) | 1 |

The eighth row is covered by the irreducible-triple criterion, not merely because each added constraint was a known-normal first boundary. Normality is not automatically preserved by another crossing section.

## Scope and reproduction

The disjoint, two-chain, and laminar mechanisms cover a substantial part of the actual recursion, but are not a recursively closed source class for this facet. The first crossing layer, of dimension thirteen, is now completely normal by the added triple-intersection and linkage mechanisms. Deeper noncollapsed source facets still need analysis. No nonnormal image or counterexample to positive geometry has been established.

From the repository root:

    uv run research/tree-amplituhedron-positive-geometry/work/rank-four/separated-boundary.py --depth 2
    uv run research/tree-amplituhedron-positive-geometry/work/rank-four/separated-model.py

The first command uses only Python's standard library and runs the local cover search. The second pins NetworkX 3.5 for exact finite isomorphism checks. No previous rank-three enumeration, certificate, or optional computation is rerun.
