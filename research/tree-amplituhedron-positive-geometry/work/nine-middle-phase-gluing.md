# Middle tile and phase gluing

**Completion update:** The [closed height theorem](nine-mixed-height.md) now verifies the remaining phase-boundary hypotheses and proves the full mixed phase positive for generic positive data. Earlier reductions and cautions below are retained as the proof route; they are not an outstanding gap in this phase.

Date: 2026-11-15. Status: completed middle-tile input and a local unit-residue reduction for the full mixed phase; independent review pending. This note does not assert a full phase positive-geometry theorem.

## Completed input

For generic positive $9\times7$ external data, all three pieces in the [closed upper-section tiling](nine-mixed-section.md) are now positive geometries:

$$
P=Q_7\cup Q_{2345}\cup Q_9.
$$

The loop pieces are established eight-point balanced pairs. The [middle-tile theorem](nine-mixed-middle-recursion.md#complete-generic-middle-tile-theorem) proves $Q_{2345}$ and all its 10,437 birational source descendants. Its genuine nine-point part has 166 loop-free pairs, all complete on one common generic external-data set. The exact rational phase form remains the sum of the three canonical tile forms, with coefficient one, and equals the product expression

$$
\frac{dt}{t(1-t)}\wedge
\Omega_{\operatorname{Gr}_{\geq0}(2,5)}(T)\wedge
\Omega_{C_{6,4}(T,t)}.
$$

The cover and generic seam cancellation do not alone establish strict recursive positive geometry of P. A union can fail that recursion on repeated lower boundary closures; [the opposite-cube example](codimension-three-gluing-obstruction.md) isolates this logical gap without being an amplituhedron counterexample.

## A surviving height face has a unique selected tile

The following local reduction applies to a stratum of the proposed direct height recursion. Its hypotheses must be checked for the actual inherited source face, not for a larger raw height cone.

Assume its generic positive target recovers the original split parameter t and supported base two-plane T, all three original H weights are positive, and its entire original positive height fiber is a point. This last condition holds when the surviving height rays are independent, provided the recovered base and inherited face constraints make these the whole original positive fiber.

The closed three-section cover then forces that positive lift into the original middle source. It cannot lie on either selected loop section $C_7=0$ or $C_9=0$. Thus its core equation is $\Delta_{234}=0$. If this happens on a positive open subset of a source cell S, that subset is Zariski dense in the irreducible source closure, so the entire S belongs to the middle positroid closure.

If the target dimension equals $\dim S$, the retained middle graph includes S: in this family every birational source descendant is reachable through noncollapsed source facets. Its *whole closed image pair*, including inherited endpoint conditions, is consequently already a positive geometry. This replaces a prospective gluing problem by one established tile descendant. A generic H-loop face instead belongs to an eight-row branch.

There is no extra residue weight in this reduction. Compactness of the two loop tiles and their absence at the generic point give a target neighborhood disjoint from both of them. The phase region agrees there with the middle region. The phase orientation therefore induces the same boundary orientation as the middle tile, and the local residue is its unit canonical residue. Equality on the dense open set determines the rational residue on the whole irreducible boundary closure. This is the same endpoint mechanism used in [the height-gluing theorem](endpoint-height-gluing.md), now with the proved middle descendant supplying the closed pair.

## Remaining global obligation

A direct height/product proof can finish the phase without an unrestricted union theorem if it establishes all of the following for its finite base-face recursion:

* Exact closed source families over the base closure, retaining every loop and rank condition at split endpoints.
* A complete divisor classification into noncontracted full-height base faces and the lower-height faces covered by the preceding unique-fiber argument; exceptional incidence divisors must be shown contracted or included.
* Normality and top-form vanishing for every active full-height image. An exterior-loop section with the same complex image can supply these through the known eight-point balanced family, but equality of images and birationality must be shown at each active base type.
* Smooth actual interior and the exact boundary of each active family, followed by unit inherited base residues. A product expression on the dense chart is insufficient for these closed assertions.

The separate [closed height theorem](nine-mixed-height.md) now supplies this direct induction. The middle closure removes its largest finite descendant-normality input. This note records the verified local normalization and the remaining global hypotheses; it does not replace their proof by a claim that three positive geometries automatically glue.
