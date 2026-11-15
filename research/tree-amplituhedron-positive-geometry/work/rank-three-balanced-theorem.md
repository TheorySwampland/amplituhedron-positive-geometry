# Rank-three balanced facet theorem

Date: 2026-11-15. Scope: the balanced physical facets of the tree amplituhedron $\mathcal A_{8,3,4}(Z)$ for every positive $8\times7$ external matrix Z. Status: complete assembled positive-geometry proof from the retained component results; independent review pending. The consecutive-four facet family remains a separate task.

## Theorem

Let

$$
D=D_{1256}=\{Y\in\operatorname{Gr}(3,7):Y\cap L_{1256}\ne0\},
\qquad L_J=\operatorname{span}\{Z_j:j\in J\}.
$$

Let $D_+$ be the actual regularized physical facet region: the closure of its eleven-dimensional relative interior, with the boundary orientation induced from the amplituhedron. Then $(D,D_+)$ is a positive geometry for every positive Z. Its canonical eleven-form is the birational transport of the canonical form of the positroid variety

$$
\Pi=\{C\in\operatorname{Gr}(3,8):
\operatorname{rank}C_{34}\leq1,\quad
\operatorname{rank}C_{78}\leq1\}:
\qquad
\Omega(D,D_+)=(\Phi_Z)_*\Omega(\Pi,\Pi_{\geq0}).
\tag{1}
$$

The same statement holds for every cyclic or reflected balanced support, equivalently $I_i=\{i,i+1,i+4,i+5\}$ modulo eight. There are four distinct such supports. The form sign is fixed by the chosen induced boundary orientation.

## Source and actual region

The [separated-facet allocation theorem](rank-three-separated-facet.md) identifies the unique eleven-dimensional positive phase of $D_{1256}$ with the dense positive cell of $\Pi$. Its two nonzero gap pairs have distinct column lines, so the corank-one fiber direction is their zero intersection. Consequently $\Phi_Z:\Pi\dashrightarrow D$ is birational. The same allocation and compactness argument gives the exact closed region

$$
D_+=\Phi_Z(\Pi_{\geq0}).
\tag{2}
$$

Lower-dimensional parts of the raw intersection $\mathcal A\cap D(\mathbb R)$ do not enlarge this regularized pair. D is the normal eleven-dimensional Schubert divisor of three-planes meeting a fixed four-plane.

The [positive-interior theorem](rank-three-u-closure.md#exact-positive-interior) applies to this birational positroid map. Its interior is exactly the image of the source positive cell, is smooth and orientable, and its Euclidean boundary is the image of the source boundary. It also identifies every recursive first-boundary region with the compact image of its unique dimension-preserving source facet. Thus the following list is a list of actual closed boundary pairs, rather than just intersecting complex varieties.

## Complete first boundary

The [balanced boundary calculation](rank-three-boundary-geometry.md) gives exactly ten distinct ten-dimensional first boundaries. Four are obtained by setting one of the splitting columns to zero:

| Source loop | Complex boundary closure |
| --- | --- |
| 3 | $\{Y:\dim(Y\cap L_{12456})\geq2\}$ |
| 4 | $\{Y:\dim(Y\cap L_{12356})\geq2\}$ |
| 7 | $\{Y:\dim(Y\cap L_{12568})\geq2\}$ |
| 8 | $\{Y:\dim(Y\cap L_{12567})\geq2\}$ |

Deleting the indicated loop leaves seven external rows. Their invertible external map identifies each entire positive boundary pair with a positroid positive geometry, including all lower boundaries.

The other six are the compact source images of the six cyclic-minor facets of the compressed positive Grassmannian on the ordered groups $(1,2,34,5,6,78)$. Their closures are

$$
U_M=D_{1256}\cap D_M,
\qquad
M\in\{5678,1678,1278,1234,2345,3456\}.
\tag{3}
$$

All six closed pairs in (3) are now positive geometries. The exact [U closure catalog](rank-three-closure-catalog.md) exhausts their noncollapsed source-facet recursion: 290 loop-free birational source cells in 87 marked-symmetry orbits, together with the already known loop-containing pairs. All these complex image closures are normal. The final two models, IDs 19073 and 23094, are covered by [the global affine-chart Cohen–Macaulay theorem](rank-three-two-line-cm.md), with [reproduction code](rank-three-two-line-cm.py) and [exact certificate output](rank-three-two-line-cm.json). The source-to-image induction in [the conditional positive-geometry theorem](rank-three-u-closure.md#conditional-positive-geometry-theorem) is therefore unconditional on this entire finite U family: every required child is present and normal, so it proves the full closed recursion through oriented points. This conclusion does not rely on a proof for the larger consecutive-four physical facets.

There are no further first boundaries. This follows both from the complete positroid facet list and from the compact dual-incidence lift: its positive region is a quadrilateral family of $\operatorname{Gr}_{\geq0}(3,6)$, with four base edges and six fiber facets. The higher-incidence image has dimension at most eight and cannot create a ten-dimensional boundary. The ten listed closures are distinct.

## Canonical form and recursive proof

Transport the nonzero source canonical form through the birational function-field identification and call the resulting rational eleven-form $\eta$ on D. The [positroid pole-center projection theorem](positroid-pole-center.md#projection-theorem) applies: the amplituhedron map is defined on the whole nonnegative source, hence at the generic point of every positroid stratum. It proves that the poles of $\eta$ are exactly the ten dimension-preserving source-facet images, all simple. On every first boundary, the residue is the birationally transported source-facet form with coefficient one and the induced orientation.

The preceding section proves that each such transported form is the canonical form of its entire closed positive boundary pair. Its residues in turn satisfy the full recursion, terminating in values $\pm1$ at oriented points. Thus $\eta$ satisfies the positive-geometry residue axioms on every boundary of $(D,D_+)$; no internal seam or extra divisor is inserted.

Finally, the [normal-image uniqueness theorem](corank-one-normality-route.md#uniqueness-on-a-normal-birational-image) gives $H^0(D,\omega_D)=0$. Two rational top forms with these simple poles and residues would differ by a regular reflexive top form, and therefore coincide. This establishes existence and uniqueness and proves (1).

On the standard split-column chart, write

$$
C_3=tC'_{34},\quad C_4=(1-t)C'_{34},\qquad
C_7=sC'_{78},\quad C_8=(1-s)C'_{78},
\qquad 0<t,s<1.
$$

With the source product orientation, the form in (1) is characterized there by

$$
\Phi_Z^*\Omega(D,D_+)
=\frac{dt}{t(1-t)}\wedge\frac{ds}{s(1-s)}
\wedge\Omega_{\operatorname{Gr}_{\geq0}(3,6)}(C').
\tag{4}
$$

Equation (4) is a dense-coordinate expression for the proved canonical form. The closed source can have a whole pair vanish, and the target can contract lower strata; the global proof above supplies the recursive meaning at those points.

## Consequence and scope

Cyclic relabeling and reflection transport the source, region, and boundary orientation, proving the other balanced facets. Together with the previously proved [short-gap facet theorem](rank-three-separated-facet.md), this completes both separated-pair physical facet types of $\mathcal A_{8,3,4}(Z)$ for all positive Z. Full positive geometry of the ambient amplituhedron still requires the consecutive-four physical facets before the established ambient extension theorem can be applied.
