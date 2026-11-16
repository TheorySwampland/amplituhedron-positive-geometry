# Nine-point middle-tile recursion

Date: 2026-11-15. Status: full closed middle-tile positive geometry proved for generic positive external data; independent review pending. The proof closes all 10,437 birational descendant pairs, including all 166 loop-free cases. No general higher-corank fiber-rigidity hypothesis is used. The full mixed-phase gluing statement is separate.

## Source and outcome

The middle source of the [nine-point mixed tiling](rank-three-nine-point-mixed.md) is

$$
\Sigma=\{C\in\operatorname{Gr}(3,9):
r(C_{34})\leq1,\quad r(C_{789})\leq1,\quad r(C_{2345})\leq2\}.
$$

It has dimension eleven and maps birationally to the normal physical divisor

$$
D=D_{1256}\subset\operatorname{Gr}(3,7).
$$

Its positive open-cell injectivity and explicit rational inverse were established by the interval-fiber calculation. Write $Q=\Phi_Z(\Sigma_{\geq0})$. The new [arbitrary-corank boundary theorem](higher-corank-birational.md) gives the complete regularized first-boundary pairs as the compact images of the noncollapsed source facets. It requires no assertion that every source cell has constant fiber dimension.

The results below establish:

* All twelve source facets are noncollapsed. Their twelve image closures are normal with rational singularities, and their residues are unit transported source forms.
* Every positive singular point of D has a lift on one of seven specified noncollapsed source facets. Thus Q has a smooth oriented actual interior, and its entire boundary is the union of its twelve first-boundary regions.
* Every loop-containing birational descendant is already a full positive geometry, by exact matching to retained corank-one normality results or an invertible external map.
* All 166 loop-free birational sources in 90 reflection orbits, including the root, have normal image closures and vanishing regular reflexive top forms on one common generic positive external-data set. Their complete closed recursion follows from the parallel-block admissibility theorem and induction on the retained noncollapsed-facet graph.

The resulting full theorem is stated below. Individual all-positive results retain their stronger scope; generic normality matches are not promoted to every positive external matrix.

## Twelve first boundary pairs

Compress the two parallel blocks to the six-label core

$$
(1,2,A=34,5,6,B=789).
$$

The core lies on the cyclic-minor facet $\Delta_{234}=0$ of $\operatorname{Gr}_{\geq0}(3,6)$. Its seven facets, together with the two G-split and three H-split endpoints, give the full source-facet list. Every row below has source and image dimension ten. Put $X_J=\{Y:Y\cap L_J\ne0\}$ for three-element J and $B_J=\{Y:\dim(Y\cap L_J)\geq2\}$ for five-element J.

| Source condition added to $\Sigma$ | Complex image closure | Model |
| --- | --- | --- |
| $C_3=0$ | $B_{12456}$ | Schubert |
| $C_4=0$ | $B_{12356}$ | Schubert |
| $C_7=0$ | $D_{1256}\cap D_{1689}$ | Two-divisor incidence |
| $C_8=0$ | $D_{1256}\cap D_{1679}$ | Two-divisor incidence |
| $C_9=0$ | $D_{1256}\cap D_{1678}$ | Two-divisor incidence |
| $r(C_{12345})\leq2$ | $D_{1256}\cap D_{6789}$ | Two-divisor incidence |
| $r(C_{234})\leq1$ | $X_{156}$ | Schubert |
| $r(C_{23456})\leq2$ | $D_{1256}\cap D_{1789}$ | Two-divisor incidence |
| $r(C_{345})\leq1$ | $X_{126}$ | Schubert |
| $r(C_{16789})\leq2$ | $D_{1256}\cap D_{2345}$ | Two-divisor incidence |
| $r(C_{12789})\leq2$ | $D_{1256}\cap D_{3456}$ | Two-divisor incidence |
| $r(C_{56789})\leq2$ | $D_{1256}\cap D_{1234}$ | Two-divisor incidence |

The exact source masks, affine windows and conditions are retained in [nine-middle-catalog.md](nine-middle-catalog.md), [its code](nine-middle-catalog.py), and [its JSON](nine-middle-catalog.json). The core root mask is 1047551. No source facet is inferred merely from an intersection of target divisors.

For each loop-free first facet, the compressed eight-row source has dimension nine and zero corank-one fiber by the retained rank-three fiber theorem. Its gap columns A and B are independent. The target therefore recovers the G split parameter t, so the nine-point source map has zero generic fiber and image dimension ten. The five split endpoints likewise have ten-dimensional images under their eight-row models. This proves noncollapse without applying the corank-one rule directly to nine active labels.

The source ranks give the displayed incidence inclusions. The target varieties are irreducible of dimension ten, so the inclusions are equalities. For example, $r(C_{234})\leq1$ and $r(C_{789})\leq1$ give a supported source line on $156$, hence $X_{156}$. For every two-divisor row, the two four-spaces have intersection dimension one or two; the established [two-divisor incidence theorem](two-divisor-geometry.md) gives normality and rational singularities. The four remaining varieties are standard Schubert varieties. Some displayed four-supports are not physical supports in the original nine-label order; they are nevertheless genuine middle-tile boundaries.

The arbitrary-corank theorem now identifies the *whole* boundary pair at each row with the compact positive image of that source facet. Its generic map is birational, and the [pole-center theorem](positroid-pole-center.md) gives exactly the corresponding simple pole and unit oriented residue. Distinct source facets give distinct target prime divisors.

## Positive singular-locus coverage

The singular locus of D is $\{Y:\dim(Y\cap L_{1256})\geq2\}$. The proof in [positive-singular-locus.md](positive-singular-locus.md) gives the following source-level coverage:

$$
Q\cap\operatorname{Sing}D(\mathbb R)
\subseteq
\Phi_Z\!\left(
\{C_3=0\}\cup\{C_4=0\}\cup
\{C_7=0\}\cup\{C_8=0\}\cup\{C_9=0\}\cup
\{r(C_{234})\leq1\}\cup\{r(C_{345})\leq1\}
\right)_{\!\Sigma,\geq0}.
\tag{1}
$$

Here the notation means the union of the seven specified closed source-facet regions inside $\Sigma_{\geq0}$.

The mechanism is explicit. Independent nonzero G and H column lines project to rank two modulo $L_{1256}$, by positive rank-three variation, so a positive singular image forces a vanishing gap or dependent gap lines. Vanishing gaps are covered by the loop facets. If the two nonzero gap lines have the same orientation, positivity forces either the anchor arc $12$ or the anchor arc $56$ into their line. If they have opposite orientations, positivity puts the two anchor arcs in two distinct planes through the common line; the middle relation $\Delta_{2,A,5}=0$ then forces either column 2 or column 5 into that line. These are precisely the last two facets in (1).

Every facet in (1) is noncollapsed by the preceding section. Condition (C) of the arbitrary-corank boundary theorem is therefore proved: all positive singular target values belong to genuine positive boundary regions. Consequently Q has a smooth oriented actual interior and

$$
\partial Q=\bigcup_{F\text{ in the table}}\Phi_Z(F_{\geq0}).
$$

The normal Schubert divisor D has no regular top forms. For instance, adjunction from $K_{\operatorname{Gr}(3,7)}=\mathcal O(-7)$ gives $\omega_D=\mathcal O_D(-6)$. Thus the transported middle-source form is the unique rational eleven-form with the prescribed first-boundary residues. The finite induction below proves that those residues satisfy the complete closed recursion.

## The eight-point endpoint tile

The loop-3 and loop-4 facets retain the eight-point H1 **middle section**, rather than the whole H1 region. Its source is

$$
\Sigma_8=\{r(C_{678})\leq1,\ \Delta_{234}=0\}\subset\operatorname{Gr}(3,8),
$$

with image ambient $B_{12345}$ of dimension ten. Its full positive geometry can be assembled from an exact ten-facet list:

* The three exterior loop facets have seven-row invertible models.
* The core conditions $r(C_{1234})\leq2$ and $r(C_{2345})\leq2$ are exactly the closed shared-endpoint source pairs $R_5,R_1$, proved in [shared-endpoint-product.md](shared-endpoint-product.md).
* The core parallel-pair conditions $r(C_{23})\leq1$ and $r(C_{34})\leq1$ are the proved H1 interior-repeat pairs in [rank-three-height-boundary.md](rank-three-height-boundary.md#interior-repeat-pair).
* The extra core equations $\Delta_{126}=0$, $\Delta_{156}=0$ and $\Delta_{456}=0$ are the endpoint, cyclic and reflected endpoint middle sections. Their entire noncollapsed recursion is in the retained 135-cell theorem in the same note.

Every displayed core facet preserves dimension. The corank-one frontier and uniqueness theorems apply to the normal Schubert ambient. Thus all ten closed first pairs and their unit source residues give the full positive geometry of $\Sigma_8$'s image. This is an explicit source-facet assembly; it does not infer the middle tile from positive geometry of the larger H1 union.

The loop-7, loop-8 and loop-9 facets of the nine-point middle source are the already completed eight-point balanced U pairs. Hence all five loop-containing first boundaries are full positive geometries.

## Exact removal of every loop-containing recursion

The source catalog contains 10,529 cells, including the root:

| Source loops | Cell count | External reduction |
| ---: | ---: | --- |
| At least two | 9,205 | At most seven active rows; invertible supporting map |
| Exactly one | 1,137 | Eight active rows; corank one |
| None | 187 | Genuine nine-point source |

The new [loop-matching calculation](nine-middle-loop-match.py) reads existing catalogs and records every witness in [nine-middle-loop-match.json](nine-middle-loop-match.json). It does not rerun the old source enumerations or depth certificates. After deleting the unique loop, the retained corank-one fiber theorem gives 1,066 birational cells and 71 positive-dimensional-fiber cells. **All 1,066 birational images match established normal complex models**, with no unmatched case.

The matching uses exact basis masks, weighted rank-three matroid isomorphisms, and an explicit permutation checked on every basis. Normality is transported as a complex statement: in corank one, diagonal coordinate changes normalize any full-support kernel, so a source-label permutation followed by such a change identifies the complex images. This does not identify the positive regions under an arbitrary permutation. Their own positive geometry follows instead from their original positive source, the corank-one frontier theorem, and normal-image uniqueness.

All noncollapsed descendants of a one-loop birational source still have that loop. A further loop gives an invertible model; a descendant with exactly one loop is in the matched list whenever it is birational. Induction therefore proves full positive geometry of every loop-containing birational source pair that can occur in the nine-point recursion.

Run the new lookup with

~~~sh
uv run research/tree-amplituhedron-positive-geometry/work/nine-middle-loop-match.py
~~~

Its output includes the deleted label, reduced eight-row basis mask, fiber dimension, normality reference and exact permutation witness. The five dimension-ten matches include the endpoint H1 middle models just assembled.

## Dimension and degree of the loop-free image

There is a family-specific geometric dimension rule, distinct from a conjectural arbitrary-corank rigidity theorem.

Suppose the G and H column lines are independent in a loop-free source cell. The quotient by $L_{1256}$ is a positive rank-three external configuration. Its rank-two gap row space is totally nonnegative, so projection preserves rank two. Hence the target has rank-one incidence with $L_{1256}$ and recovers the G split parameter t rationally. For fixed t, compression produces an eight-row positroid cell and positive external matrix R(t). Its complex fiber is the established corank-one fiber. Consequently

$$
\dim\operatorname{fiber}_{9}=\dim\operatorname{fiber}_{8,\mathrm{compressed}}.
\tag{2}
$$

When that number is zero, the complex function-field degree is one: the recovered t and the corank-one rational inverse give a rational inverse of the nine-point map. Positive injectivity alone is not being substituted for birationality.

Only nine of the 187 loop-free cells have dependent G and H lines. The same positive rank-three argument used in (1), now with no zero columns, makes each such cell have coloop 1 or coloop 6, or two anchor coloops. Their residual configurations are elementary:

| Source type | Cells | Source dimension | Image dimension |
| --- | ---: | ---: | ---: |
| One coloop; residual rank two with a six-label parallel class and two distinct directions | 2 | 7 | 5 |
| One coloop; residual rank-two product with block sizes $6,2$ | 2 | 6 | 5 |
| Two coloops; one seven-label rank-one block | 5 | 6 | 4 |

For the rank-two rows, every image meets the two-space of the remaining two singleton labels, so its image dimension is at most five. The six-label block gives a basis of the six-dimensional quotient external space. Varying its positive line while retaining a positive line in the two-space gives a five-dimensional image, proving equality. The same argument works for the product row; its two singleton columns are already parallel. The two-coloop row is a rank-one projection from seven labels into a five-dimensional quotient and has image dimension four. All these conclusions use independence of the appropriate seven original external rows. In particular, none of the nine dependent-gap sources is birational.

Equations (2) and this nine-case calculation classify every source image dimension in the retained middle catalog. The new [image-class script](nine-middle-image-class.py) applies the corank-one rule only after a genuine eight-row reduction. Its complete output is [nine-middle-image-class.json](nine-middle-image-class.json).

## Finite noncollapsed recursion

Following precisely the dimension-preserving source facets reaches 10,437 source cells. This equals the full set of birational source descendants: there is no birational cell hidden behind a contracted-facet branch in this family. Among them, 166 are loop-free. Their dimension distribution is

| Source and image dimension | Loop-free reached cells | Reflection orbits |
| ---: | ---: | ---: |
| 11 | 1 | 1 |
| 10 | 7 | 4 |
| 9 | 22 | 12 |
| 8 | 47 | 25 |
| 7 | 58 | 31 |
| 6 | 31 | 17 |
| Total | 166 | 90 |

The reflection is $i\mapsto7-i$ modulo nine; it reverses each parallel block and preserves the middle source. The source counts alone do not assert image normality.

The [exact normality classification](nine-middle-generic-normality.md) now proves normality and top-form vanishing for every one of these 166 pairs. The final cases use the [center-one Cartier-section theorem](nine-middle-center-one.md) and the [two-triple incidence theorem](nine-middle-two-triples.md). Their exact source and dual masks remain in [the classification JSON](nine-middle-generic-normality.json), including the negative laminar witnesses for sources settled by other models. No unmatched case remains.

The [parallel-block admissibility theorem](nine-middle-fiber-admissibility.md) applies uniformly to every birational descendant: each retains the consecutive rank-one block 789 of size corank plus one. A normal image therefore has smooth oriented actual positive interior. This supplies the real hypothesis independently of the source enumeration and of ambient normality alone.

## Complete generic middle-tile theorem

**Theorem.** There is a nonempty real Zariski-open set of external matrices, meeting the strictly positive $9\times7$ locus, such that for every positive Z in this set the pair

$$
\bigl(D_{1256},\Phi_Z(\Sigma_{\geq0})\bigr)
$$

is a positive geometry with canonical form $(\Phi_Z)_*\Omega_\Sigma$. The same assertion holds for all 10,437 birational descendant source-image pairs in the retained noncollapsed-facet graph. Its first boundary pairs are exactly the twelve compact images in the table, with their induced orientations and unit source residues.

**Proof.** Intersect the finitely many nonempty generic normality open sets used by the classification. All other inputs hold on the whole positive locus, or on further explicitly nonempty generic open sets already stated in their image theorems. The finite intersection is nonempty and meets the positive locus, which is Euclidean open and Zariski dense. The classification supplies normality and $H^0(W,\omega_W)=0$ for each required image W. Rational singularities give this vanishing in the shadow cases; the remaining Cohen–Macaulay incidence components have separate dualizing or cohomological proofs. No unproved rational-singularity assertion is needed.

The loop-containing branches are complete by the exact eight-row matching and invertible-map arguments above. Process the 166 loop-free sources in increasing dimension. The parallel-block theorem gives their actual smooth interiors. The [arbitrary-corank recursive criterion](higher-corank-birational.md#recursive-positive-geometry-criterion) identifies every first boundary pair with a noncollapsed source-facet image, gives its unit residue, and excludes other poles. Each such child is earlier in the finite induction or belongs to an established loop branch. The absence of regular top forms gives uniqueness. This proves the positive-geometry axiom recursively at each node, including the root. The source form is nonzero because its image map is birational. ∎

The recorded upward graph calculation closes all 166 loop-free nodes, with dimension counts $31,58,47,22,7,1$ in dimensions $6,7,8,9,10,11$, and all 10,271 loop-containing nodes. It only uses the retained basis and facet records. The [metadata refresh](nine-middle-theorem-metadata.py) checks this closure and synchronizes the three catalog JSON files without rerunning source enumeration or an old normality certificate.

This theorem does not assume that normality of a compressed eight-point image survives forgetting the split parameter. Each needed complex image has its own applicable theorem. It completes the third tile in the [closed three-section cover](nine-mixed-section.md); strict recursive gluing of the entire mixed phase is a separate assertion and is not inferred merely from the cover.
