# Rank-three H source catalog

Date: 2026-11-15. Status: exact source, section, descendant, and complex-matroid classification, with complete normality coverage for every boundary required by H₂, H₃, H₄; independent review pending. All three closed H applications are proved in [the endpoint-height gluing theorem](endpoint-height-gluing.md). The stronger standalone normality question for optional parent-only model 7597 remains unresolved and is not a premise of those theorems.

## Result

The nine selected height sections have 11,954 birational positroid descendants, including 775 without source loops. For every section separately, following all dimension-preserving source facets reaches its entire birational descendant list. Thus no birational descendant is hidden behind a contracted facet within these selected source closures.

The three full H source parents have a larger union of 12,546 birational descendants, including 987 without loops. After exact matroid isomorphism under arbitrary permutations of all eight labels, the 987 sources give 79 complex image models. Existing geometric theorems, the Lam–Brion class calculation, and completed exact chart certificates prove normality for 78 models, representing 986 of these sources. Only 7597 remains in this broader list. It is optional for the H₃ boundary induction: the [positive recovery and boundary trichotomy](rank-three-h3.md#source-form-and-finite-recursion) supplies complete coverage of every required boundary without it. All selected-section normality targets and the full H₂ and H₄ parent lists are complete. The initial seventeen targets are retained for traceability.

The extra parent scope is deliberate. At a later base degeneration, a target with a unique lift in a smaller height family need not have a unique lift in the original H parent. The three initial section sources do not contain every birational source descendant. The completed H₃ proof resolves the actual boundary question by separating original loops, coloop-4 faces, and faces with unique recovery in the original parent. The larger catalog remains useful and is retained independently of that sharper application theorem.

## Source and section

Write \(r_J=\operatorname{rank}C_J\). The three source parents are:

| Parent | Source ID | Rank condition | Source dimension | Fiber dimension |
| --- | ---: | --- | ---: | ---: |
| H₂ | 14669 | \(r_{78}\leq1,\ r_{1278}\leq2,\ r_{5678}\leq2\) | 11 | 1 |
| H₃ | 10884 | \(r_{1238}\leq2,\ r_{5678}\leq2\) | 11 | 1 |
| H₄ | 10277 | \(r_{1234}\leq2,\ r_{5678}\leq2\) | 11 | 1 |

Their complex images are the ten-dimensional normal two-divisor varieties identified in [the interval reduction](rank-three-interval.md) and [two-divisor geometry](two-divisor-geometry.md). The labels here are source coordinates; they are retained throughout the positive-region recursion.

The six quotient height rays form a positive \(C_{6,4}\) configuration over the dense base. Use the triangulation omitting ray positions 2, 4, and 6. The exact source closures are:

| Parent | Omitted ray | Section ID | Added source condition | All birational descendants | Nonloop descendants |
| --- | ---: | ---: | --- | ---: | ---: |
| H₂ | 2 | 17905 | \(\Delta_{234}=0\) | 5908 | 281 |
| H₂ | 4 | 14759 | \(r_{56}\leq1\) | 4625 | 171 |
| H₂ | 6 | 14670 | \(C_8=0\) | 3171 | 0 |
| H₃ | 2 | 17362 | \(r_{23}\leq1\) | 5205 | 241 |
| H₃ | 4 | 10996 | \(r_{56}\leq1\) | 5205 | 241 |
| H₃ | 6 | 10886 | \(C_8=0\) | 3123 | 0 |
| H₄ | 2 | 14077 | \(r_{23}\leq1\) | 4993 | 245 |
| H₄ | 4 | 10392 | \(r_{56}\leq1\) | 4983 | 235 |
| H₄ | 6 | 10279 | \(r_{78}\leq1\) | 4983 | 235 |

Each section has source and image dimension ten. The [source derivation](h-section-source.md) records the ray formulas, exact basis masks, bounded affine permutations, and necklace checks. In particular, a repeated endpoint coefficient is represented by the full parallel-pair condition in this table. A single dense three-minor equation is not substituted for its entire positroid closure when it has other components on a degenerate base.

Every ten-dimensional birational descendant of one of the H parents has the same complex image as that parent: its image is contained in the irreducible ten-dimensional parent image and has equal dimension. Hence all such ambient images are normal already. This applies to selected section classes represented by 6165, 6900, 15167 and to the additional parent-only class represented by 11442. No new normality calculation is needed for them.

## Descendant scope

The full-parent and selected-section counts are:

| Parent | All source descendants | Birational descendants | Nonloop birational descendants | Nonloop descendants of own selected sections | Outside own selected sections |
| --- | ---: | ---: | ---: | ---: | ---: |
| H₂ | 7747 | 7655 | 425 | 347 | 78 |
| H₃ | 8311 | 8194 | 530 | 381 | 149 |
| H₄ | 7879 | 7779 | 547 | 459 | 88 |

The union over the three parents has 12,731 source cells, of which 185 have positive-dimensional generic projection fiber. The selected-section union has 11,954 birational cells and its noncollapsed facet recursion has exactly the same set of source IDs. These are union counts, so the rows of either table should not be added.

For H₃, 149 nonloop birational descendants lie outside its own selected sections. Twenty-one of these occur in another H selected section; 128 remain outside the union of all nine selected sections. A declaration that the H₃ selected sections cover all these source cells would therefore be false. The catalog makes no such declaration about source containment. It also does not infer that every extra source is an actual positive boundary: that requires the geometric gluing argument.

All loop-source images and their descendants use an invertible external map after deleting the loop. They are retained in the complete descendant IDs and counts, but require no new normality target.

## Exact enumeration and equivalence

The [new script](rank-three/h-catalog.py) imports the retained bounded-affine-permutation enumerator as a function and enumerates the 26,799 rank-three positroids on eight labels. It does not rerun or overwrite any earlier catalog. Each cell's source dimension is its bounded-affine length formula, and its generic fiber dimension is the established [rank-three deficient-interval formula](rank-three-fiber.md). All quantities are exact integers; there is no positive-parameter sampling.

Matroid inclusion is inclusion of basis sets. A source facet is an included positroid of source dimension one less. Starting from a birational section, the script retains precisely those source facets with zero-dimensional projection fiber. The independent list of all included zero-fiber positroids supplies the all-descendant comparison. Each section's difference list is empty.

For arbitrary-label matching, compress each source into its parallel classes, retaining each class's cardinality. A simple rank-three matroid is determined by its nontrivial rank-two flats: three distinct classes are dependent exactly when they lie in one of these flats. The script forms the bipartite incidence graph of weighted parallel classes and rank-two flats. A Weisfeiler–Lehman hash only partitions candidates; it is not accepted as an isomorphism certificate. Each actual match uses exact colored graph isomorphism. The induced eight-label permutation is then checked against every basis bit of the original 56-bit mask.

Consequently the output carries a verified permutation from every source to its representative complex class and, when matching a previous finite catalog, a permutation from that representative to the previous source model. Classes are represented deterministically by the first source ID in the sorted dimension-and-ID order; “representative” does not mean the numerically minimal mask among all \(8!\) permutations.

## Why normality transfers

Let \(\Pi_M\subset\operatorname{Gr}(3,8)\) be a source positroid variety and let \(K\) be the full-support kernel of a corank-one external map. A coordinate permutation sending matroid M to N sends \(\Pi_M\) isomorphically to \(\Pi_N\) and K to another full-support line. The source variety \(\Pi_N\), being defined by Plücker coordinate zeros, is invariant under the diagonal coordinate torus. A diagonal transformation carries the permuted kernel to any chosen full-support kernel. It descends to a linear isomorphism of the seven-dimensional quotient spaces and identifies the corresponding complex image closures.

Thus normality for one full-support kernel and one labeling transfers under arbitrary label permutation. It is enough that a known theorem was proved for positive external data, since positive external data provide such a kernel and diagonal torus transport treats every other full-support kernel. This argument concerns the complex source and target varieties. It does not preserve total nonnegativity, the chosen real positive region, its orientation, or its boundary pairing. The output therefore preserves every original source ID and positive section separately.

## Known model

The exact matching table reads, without recomputation, the complete U catalog, the 135 H₁ vertical-section descendants, and the 77 shared-endpoint descendants. Their normality references are respectively [the U closure theorem](rank-three-closure-catalog.md), [the H₁ boundary theorem](rank-three-height-boundary.md), and [the shared-endpoint theorem](shared-endpoint-product.md). The normal Schubert ambient of the top H₁ height section is also included.

The generic family rules add three-rank-one block images, uniform four-direction images, and disconnected rank-one-times-rank-two images. Their normality is supplied by [the block theorem](rank-three-block-image.md), [the four-direction theorem](rank-three-four-block.md), and [the disjoint-product theorem](disjoint-product-theorem.md). For a singleton rank-one component, the fixed-coloop quotient reduces the birational possibilities to the established three-class rank-two model, a hypersurface, or the full smooth \(\operatorname{Gr}(2,6)\), as in [the earlier closure catalog](rank-three-closure-catalog.md). These rules apply to the complex model; their use here does not assert that a permuted positive pair is the original product pair.

Together with the full-dimensional H-parent argument, these geometric references settle 62 of the 79 complex classes. The [exact image-class calculation](endpoint-height-class.md) adds six multiplicity-free classes, represented by 6048, 6408, 6433, 6903, 11445, and 15201. Brion's theorem gives normality and Cohen–Macaulayness for all six, covering another 56 source cells.

The [exact chart proof](endpoint-height-cm.md) and [incremental certificate](endpoint-height-cm.json) now settle 7488, 6794, 7594, 7591, 7592, 11910, 11922, 7600, 7610, and 7604. Each has all 35 standard target charts directly certified or transported by a verified source automorphism. The correct-dimensional prime chart quotient has a free resolution of length equal to its codimension, hence is Cohen–Macaulay; the established global \(R_1\) gives normality. The current total is 78 normal complex classes and 986 source cells. Rational singularities are not inferred from these depth certificates. The script records the actual proof reference and basis-permutation witness for each theorem transfer.

## Required boundary coverage

All normality inputs required by the actual H₂, H₃, H₄ boundary recursion are complete. H₂ and H₄ use the full-parent statement: their 425 and 547 loop-free birational descendants respectively have normal image closures, and all loop descendants use invertible seven-row maps.

For H₃, the [positive recovery lemma and coverage theorem](endpoint-height-gluing.md#h3-boundary-coverage-and-theorem) give three exhaustive cases for a birational source face supplying a five-ray vertical boundary or a noncontracted tetrahedral horizontal boundary:

* An original source loop gives a known invertible seven-row positive geometry.
* Coloop 4 persists in every descendant. The retained H₃ parent list has 84 loop-free birational coloop-4 descendants, all with normal images and complete source-to-image recursion.
* A loop-free source without coloop 4 has uniquely recovered T in the original parent. The full closed height cone then makes its entire original positive fiber a singleton. The three-section target cover therefore contains its unique source lift, and irreducibility places the entire source face in one selected source section. Every needed birational descendant of that section is already normal.

This does not assert that all 530 loop-free birational H₃ descendants belong to the 381 selected-section descendants. Source 7597 is connected, has no coloop, and lies outside those sections. The proved trichotomy therefore excludes it from the additional boundary faces needed in the induction. It is not being declared empty or normal, and its partial depth computation remains separate.

Together with the cone, closed-source, unit source-form, and residue arguments in the family and gluing notes, this proves all three H applications for every positive \(8\times7\) external matrix. The machine fields preserve the distinction explicitly: “required_boundary_normality.complete” and each “H_application.positive_geometry_proved” are true, while “all_parent_birational_image_normality_proved” remains false. Model 7597 has “required_for_boundary” set to false with the actual coverage proof reference. Independent review remains pending.

## Frozen normality target

The following table preserves the initial 15 selected-section targets, before the six multiplicity-free normality conclusions. The representative may belong to another positive parent region, but its complex model is exactly isomorphic to the relevant source image. All source ranks below are imposed in addition to rank three overall.

| Dimension | Representative ID | Nonsingleton parallel class | Nontrivial rank-two flat |
| ---: | ---: | --- | --- |
| 9 | 6048 | 12 | 12345; 5678 |
| 9 | 6433 | 12 | 1234; 45678 |
| 9 | 6903 | 12; 78 | 12378; 5678 |
| 9 | 7488 | 12; 34 | 5678 |
| 9 | 7592 | 12; 78 | 345; 5678 |
| 9 | 11445 | 78 | 12378; 345; 5678 |
| 9 | 11910 | 56 | 1238; 3456; 5678 |
| 9 | 15201 | 78 | 125678; 345 |
| 8 | 6408 | 12; 45 | 12345; 45678 |
| 8 | 6794 | 12; 34 | 12345; 5678 |
| 8 | 7594 | 12; 78 | 12378; 345; 5678 |
| 8 | 7600 | 12; 678 | 345 |
| 8 | 7610 | 12; 78 | 125678; 345 |
| 8 | 11922 | 18; 56 | 1238; 15678; 3456 |
| 7 | 7604 | 12; 678 | 123678; 345 |

Initially, the individual parent section lists required eleven of these classes for H₂, six for H₃, and five for H₄. The class theorem and ten completed depth certificates now settle every selected-section model. Exact memberships, affine windows, basis masks, physical vanishing sets, children, and permutation witnesses are in [the JSON](rank-three/h-catalog.json).

The broader full-parent scope adds two models:

| Dimension | Representative ID | Nonsingleton parallel class | Nontrivial rank-two flat |
| ---: | ---: | --- | --- |
| 9 | 7591 | 12 | 1238; 345; 5678 |
| 8 | 7597 | 12; 67 | 1238; 345; 5678 |

The first broader model, 7591, is normal by its completed depth certificate. The unresolved list “broader_parent_normality_target” contains only 7597; “needed_normality_target” is empty. The field “initial_normality_target” preserves all seventeen original records and their updated theorem mappings. Completing 7597 would strengthen the broader catalog to normality of every loop-free birational image under every H parent. It is not needed for the completed H positive-geometry theorems, whose actual boundary coverage is proved above.

The seven-dimensional model 7604 has central class 3 and weighted pattern \(1;(2,3)\mid(1,1)\), with lines joining that central class to \(12,678\) and to \(4,5\). It is not the pattern with a four-label arm. The immediate conditions \(Y\cap L_{45}\ne0\) and \(\dim(Y\cap L_{12345})\geq2\) define an eight-dimensional flag Schubert variety, so they alone do not identify this seven-dimensional image. Its normality is now supplied by the completed exact chart certificate.

## Reproduction

From the repository root:

    uv run research/tree-amplituhedron-positive-geometry/work/rank-three/h-catalog.py

The script pins NetworkX 3.5 for the exact finite graph-isomorphism step. It writes only its own JSON. A complete run takes a few seconds on the configured machine. No symbolic elimination or class calculation is performed by this catalog. It reads the completed class certificate when present and transfers only its multiplicity-free normality conclusions.

To incorporate newly completed chart certificates without repeating any source enumeration or equivalence calculation, run:

    uv run research/tree-amplituhedron-positive-geometry/work/rank-three/h-catalog.py --refresh-normality

This mode requires both completion flags, all 35 distinct standard pivots, certified chart metadata, and the exact frozen source mask and dimension. It changes only theorem mappings, their summary counts, and the unresolved lists. A partially completed case is ignored. None of the unresolved normality conclusions is inferred from enumeration alone.
