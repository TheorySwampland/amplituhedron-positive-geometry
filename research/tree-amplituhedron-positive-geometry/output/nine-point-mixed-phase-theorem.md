# Nine-point mixed-phase theorem

Date: 2026-11-15. **Current derivation; independent review pending. No novelty or priority claim is made.**

For generic positive $9\times7$ external data Z, the entire compact image

$$
P_Z=\Phi_Z\{C\in\operatorname{Gr}_{\geq0}(3,9):
r(C_{34})\leq1,\ r(C_{789})\leq1\}
$$

is an eleven-dimensional positive geometry in the physical divisor $D_{1256}$. It has sixteen first boundary pairs, and the theorem includes their complete closed recursion and unit oriented residues.

The source has dimension twelve and generic fiber dimension one. Its closed three-section cover consists of the loop-7 tile, the [proved middle tile](nine-point-middle-theorem.md), and the loop-9 tile. The proof of the whole phase uses an explicit height induction, rather than an unrestricted rule for unions of positive geometries.

## Boundary and form

Split the adjacent parallel columns by $C_3=tC_g$, $C_4=(1-t)C_g$. The effective eight-row external matrix is strictly positive for every $0\leq t\leq1$. The dense target chart has base $(0,1)\times\operatorname{Gr}_{>0}(2,5)$ and a four-dimensional cyclic-polytope fiber with six rays.

The sixteen first boundary pairs are:

* Two split endpoints, each a proved H1 region.
* Nine tetrahedral fiber facets, each a birational descendant of an original section.
* Two internal-repeat base faces, already among the middle tile's completed first pairs.
* Three full-height base faces, completed by induction on the dimension of the rank-two positroid base.

The [closed height proof](../work/nine-mixed-height.md) specifies all source closures, excludes recovery exceptions from the actual interior, and proves that every remaining boundary is either contracted or in this recursion. A loop section supplies normality and top-form vanishing of each full-height complex ambient. The completed original section descendants supply every required birational lower pair.

With consistent orientation, the canonical form is

$$
\Omega_{P_Z}
=\omega_7+\omega_{\mathrm{mid}}+\omega_9
=\frac{dt}{t(1-t)}\wedge
\Omega_{\operatorname{Gr}_{\geq0}(2,5)}\wedge
\Omega_{C_{6,4}}.
$$

The relative fiber form varies with the base and t. Source residues and the established H1 degeneration calculation fix every coefficient to one; the height induction supplies the entire closed pairs underlying those residues.

## Scope

The common generic external-data set comes from the finitely many middle-tile normality models. The real cone and parameter constructions hold for every positive matrix, but the complete theorem is asserted only for generic positive data.

This proves the mixed rank allocation on this physical divisor. The only other full allocation deletes columns 3 and 4 and is an already established seven-row positroid geometry. The [phase-contact calculation](../work/nine-phase-contact.md) identifies their eight-dimensional compact intersection and proves that their union has smooth actual interior. Their recursive boundary gluing, the full $(3,9)$ amplituhedron, and the universal proposition remain unresolved here.
