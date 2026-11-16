# Nine-point middle source catalog

Date: 2026-11-15. Status: exact retained source enumeration and complete first-facet list, with the separate image classification and normality induction now proving full middle-tile positive geometry for generic positive external data; independent review pending. Lower image dimensions are supplied by the geometric image-class record, not inferred from source enumeration.

## Source and finite count

The middle tile source is

$$
\Sigma=\{C\in\operatorname{Gr}(3,9):
r(C_{34})\leq1,\ r(C_{789})\leq1,\ r(C_{2345})\leq2\}.
$$

Compress the marked groups in the order $(1,2,A=34,5,6,B=789)$. Its core is the cyclic-minor facet $\Delta_{234}=0$ of $\operatorname{Gr}_{\geq0}(3,6)$, with dimension eight. The two splitting factors have dimensions one and two, giving source dimension eleven.

The exact [script](nine-middle-catalog.py) reuses the retained six-label positroid enumeration in [closure-catalog.py](rank-three/closure-catalog.py). It expands each nonloop marked core column by every nonempty subset of its original group; a loop core column expands to an empty group. The source dimension is

$$
\dim\Pi_{\rm core}+
(\#\text{active G labels}-1)_+
+(\#\text{active H labels}-1)_+.
$$

This enumeration is exhaustive because adjacent nonnegative parallel columns compress to their sum; the sum vanishes precisely when the entire group is zero. Reversing the compression recovers the unique core positroid and the chosen active supports. Basis masks test source containment, and adjacent dimension gives source-facet containment.

The root has core basis mask 1047551, source basis mask `0x1c7f1fc03ffbc1ffff7f`, and one-indexed bounded affine window

$$
[6,5,4,7,10,11,8,9,12].
$$

All source cells are reached by following source facets, without any image-dimension filter. The exact counts, including the root, are:

| Source dimension | All source cells | Loop-free source cells |
| ---: | ---: | ---: |
| 0 | 56 | 0 |
| 1 | 371 | 0 |
| 2 | 1107 | 0 |
| 3 | 1984 | 0 |
| 4 | 2417 | 0 |
| 5 | 2133 | 0 |
| 6 | 1410 | 40 |
| 7 | 705 | 64 |
| 8 | 263 | 51 |
| 9 | 70 | 24 |
| 10 | 12 | 7 |
| 11 | 1 | 1 |
| Total | 10529 | 187 |

There are 653 compressed core descendants, 1137 source cells with exactly one original loop, and 9205 with at least two original loops. The latter have at most seven active external rows, so their entire positive images are isomorphic positroid geometries. The one-loop cells reduce to a corank-one eight-row problem. The genuinely nine-point list has only 187 cells before any image-collapse filtering.

The reflection $(1,2,3,4,5,6,7,8,9)\mapsto(6,5,4,3,2,1,9,8,7)$ preserves the source conditions. There are 101 loop-free source orbits, distributed by source dimension as $22,34,27,13,4,1$ in dimensions $6,7,8,9,10,11$. This is a source symmetry reduction, not an identification of differently oriented positive regions for one fixed external matrix.

The complete [JSON](nine-middle-catalog.json) retains every source basis mask, affine window, active group, loop and coloop set, source-facet list and reflection partner. Lower image dimensions are explicitly left unset. No corank-one formula is applied to the nine-point projections.

## Twelve first source facets

There are five splitting facets, with source loops $3,4,7,8,9$, and seven loop-free core facets. The following names are stable local catalog identifiers, not a claim to a global numbering of all nine-point positroids. Every row has source and image dimension ten.

| ID | Core mask | Additional core condition | Additional original condition |
| --- | ---: | --- | --- |
| `NM10_r1234` | 1047532 | $r(1234)\leq2$ | $r(C_{12345})\leq2$ |
| `NM10_r23` | 1041406 | $r(23)\leq1$ | $r(C_{234})\leq1$ |
| `NM10_r2345` | 971775 | $r(2345)\leq2$ | $r(C_{23456})\leq2$ |
| `NM10_r34` | 850927 | $r(34)\leq1$ | $r(C_{345})\leq1$ |
| `NM10_d126` | 1047543 | $\Delta_{126}=0$ | $r(C_{12789})\leq2$ |
| `NM10_d156` | 1047039 | $\Delta_{156}=0$ | $r(C_{16789})\leq2$ |
| `NM10_d456` | 523263 | $\Delta_{456}=0$ | $r(C_{56789})\leq2$ |

The parent core condition $\Delta_{234}=0$ is retained in every row. The two neighboring cyclic minors yield the familiar two components: $\Delta_{123}=0$ splits into the four-column rank-two and shared-pair rank-one cases, and $\Delta_{345}=0$ does the reflected splitting. The other three cyclic minors give one facet each. This accounts for all seven core facets.

### Why all twelve preserve dimension

For the seven core facets, fix the positive split parameter t of the G pair. The effective eight-row external matrix is

$$
(Z_1,Z_2,tZ_3+(1-t)Z_4,Z_5,Z_6,Z_7,Z_8,Z_9),
$$

which is strictly positive for every $0<t<1$. The compressed source facet has dimension nine. Its H-block line is not contained in the core rank-two flat $234$ on any of the seven positive open cells. The retained corank-one fiber theorem therefore gives fiber direction zero: it is contained in the intersection of that line and that plane. Consequently each compressed facet maps birationally to a nine-dimensional image.

The G and H core columns remain independent in each listed source cell. The target recovers t from the annihilator of $Y+L_{1256}$, exactly as in [the middle section construction](nine-mixed-section.md#recovered-parameter-and-birationality). Thus adding the G splitting parameter adds one target dimension and keeps function-field degree one. Each nine-point core facet is noncollapsed with image dimension ten.

For a G-loop facet, the remaining eight rows give the birational H1 middle source section of dimension ten. For an H-loop facet, they give the balanced eight-point U source with core equation $\Delta_{234}=0$, again dimension ten and birational. This proves that all twelve source facets are noncollapsed. This argument applies existing corank-one statements only after an actual compression or deletion to eight rows.

## Complex first-boundary dictionary

Put $D_J=\{Y:Y\cap L_J\ne0\}$ for four-element J, $X_K=\{Y:Y\cap L_K\ne0\}$ for three-element K, and $B_E=\{Y:\dim(Y\cap L_E)\geq2\}$ for five-element E. The reduced image closures are:

| Source facet | Complex image closure |
| --- | --- |
| `NM10_r1234` | $D_{1256}\cap D_{6789}$ |
| `NM10_r23` | $X_{156}$ |
| `NM10_r2345` | $D_{1256}\cap D_{1789}$ |
| `NM10_r34` | $X_{126}$ |
| `NM10_d126` | $D_{1256}\cap D_{3456}$ |
| `NM10_d156` | $D_{1256}\cap D_{2345}$ |
| `NM10_d456` | $D_{1256}\cap D_{1234}$ |
| Loop 3 | $B_{12456}$ |
| Loop 4 | $B_{12356}$ |
| Loop 7 | $D_{1256}\cap D_{1689}$ |
| Loop 8 | $D_{1256}\cap D_{1679}$ |
| Loop 9 | $D_{1256}\cap D_{1678}$ |

For each rank-two condition on five original source labels, its four-label complement supports a source line. This proves the corresponding two-divisor inclusion. For `NM10_r23`, the blocks $234$ and $789$ each have rank at most one, so all columns outside $156$ span at most two dimensions. There is a supported source line on $156$, proving inclusion in $X_{156}$. The reflected argument gives $X_{126}$.

At loop 3 or 4 the H block still has rank one, so the source contains a supported two-plane on the five remaining internal labels, giving the displayed B condition. At an H loop, the complement of the inherited rank-two block $2345$ is the displayed four-element set among the eight remaining labels. These inherited conditions are retained even at split endpoints; the image is not replaced by a larger raw incidence region.

Every displayed ambient has dimension ten and is irreducible, normal, and has rational singularities. The X and B cases are Schubert varieties. In each two-divisor case the fixed four-spaces intersect in dimension one or two, so the established [two-divisor theorem](two-divisor-geometry.md) applies. Since the source images have dimension ten by the preceding section, each inclusion is an equality of reduced complex closures. This proves normality of every first image without symbolic elimination or a generic-Z caveat.

The four-supports $1689$, $1679$ and $1678$ need not be physical supports in the original nine-label order. They are valid complex boundary varieties of the middle tile and may become seams in a larger phase cover. Their appearance is not an additional physical-facet claim.

## Exact recursive scope

The arbitrary-corank [birational boundary theorem](higher-corank-birational.md) applies to the middle source and its normal physical image. It identifies precisely these twelve compact source-facet images as its first regularized boundary pairs, with simple poles and unit birational source residues. Their normal rational-singularity ambients also supply the required absence of regular reflexive top forms.

The separate [image-class record](nine-middle-image-class.json) classifies the entire retained graph: 10,437 of the 10,529 cells are birational and reachable through noncollapsed source facets. Exactly 166 of the 187 loop-free cells occur in that recursion. The [normality classification](nine-middle-generic-normality.md) now supplies normality and top-form vanishing for every one of them on a common generic positive external-data set. The [parallel-block theorem](nine-middle-fiber-admissibility.md) supplies their smooth actual interiors. Thus the [full middle-tile theorem](nine-mixed-middle-recursion.md#complete-generic-middle-tile-theorem) closes every required descendant pair with unit source residues.

Run the source computation from the repository root with

~~~sh
uv run python research/tree-amplituhedron-positive-geometry/work/nine-middle-catalog.py
~~~

It checks the expanded source dimension against the bounded-affine permutation dimension, verifies that the twelve facets are exactly the dimension-ten source cells, and records all 10529 cells reached by source-facet chains. It does not invoke a nine-point constant-fiber theorem.

The current theorem update reran neither this enumeration nor any old normality certificate. To refresh only the final theorem metadata from the retained exact records, run

~~~sh
uv run python research/tree-amplituhedron-positive-geometry/work/nine-middle-theorem-metadata.py
~~~

The refreshed JSON keeps the source records unchanged and states the generic scope and pending-review status explicitly. Full-phase strict gluing is not asserted by this catalog.
