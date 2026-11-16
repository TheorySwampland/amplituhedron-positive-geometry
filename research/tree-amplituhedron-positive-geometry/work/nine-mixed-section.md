# Three sections of the nine-point mixed phase

**Completion update:** The [closed height theorem](nine-mixed-height.md) now verifies the remaining phase-boundary hypotheses and proves the full mixed phase positive for generic positive data. Earlier reductions and cautions below are retained as the proof route; they are not an outstanding gap in this phase.

Date: 2026-11-15. Status: complete finite birational positroid tiling and unit rational-form identity for the nine-point mixed phase; independent review pending. The two loop tiles are established eight-point positive geometries. The third is now a full positive geometry for generic positive external data by the separate [middle-tile theorem](nine-mixed-middle-recursion.md#complete-generic-middle-tile-theorem). Strict recursive gluing of the whole phase is not inferred merely from this cover.

## Statement

Let $Z$ be positive of size $9\times7$ and let

$$
\Pi=\{C\in\operatorname{Gr}(3,9):r(C_{34})\leq1,\ r(C_{789})\leq1\}.
$$

Its compact positive image P is the full mixed phase on the physical divisor $D_{1256}$. Its source dimension is twelve and its image dimension is eleven. Define the three positroid facets

$$
\Pi_7=\Pi\cap\{C_7=0\},\qquad
\Pi_9=\Pi\cap\{C_9=0\},\qquad
\Pi_{mathrm{mid}}=\Pi\cap\{r(C_{2345})\leq2\}.
\tag{1}
$$

The intersections in (1) mean their positroid closures containing the displayed generic facet cells. Each map $\Pi_i\dashrightarrow D_{1256}$ is birational. Their positive cells map injectively to pairwise disjoint open subsets, and their entire closed images cover P:

$$
P=\Phi_Z((\Pi_7)_{\geq0})\cup
\Phi_Z((\Pi_{mathrm{mid}})_{\geq0})\cup
\Phi_Z((\Pi_9)_{\geq0}).
\tag{2}
$$

There is an alternative three-section cover using

$$
\Pi\cap\{r(C_{1234})\leq2\},\qquad
\Pi\cap\{C_8=0\},\qquad
\Pi\cap\{r(C_{3456})\leq2\}.
\tag{3}
$$

Thus the failure of the sparse eight-row cover does not prevent a finite source-section tiling. It requires the core-minor sections in (1) or (3), which retain all nine original labels generically.

## Compression to a positive eight-row family

Adjacent nonzero parallel source columns 3 and 4 are positive multiples. Set $C_g=C_3+C_4$ and write

$$
C_3=tC_g,\qquad C_4=(1-t)C_g,\qquad 0\leq t\leq1.
$$

If both columns vanish, choose any t. Compression gives a nonnegative rank-three source on the eight ordered labels

$$
(1,2,g,5,6,7,8,9),\qquad r(C_{789})\leq1.
$$

The corresponding external matrix is

$$
R(t)=(Z_1,Z_2,g(t),Z_5,Z_6,Z_7,Z_8,Z_9),\qquad
g(t)=tZ_3+(1-t)Z_4.
\tag{4}
$$

Every ordered seven-minor of R(t) is strictly positive for all $t\in[0,1]$. A minor containing g is the nonnegative combination of the two corresponding ordered seven-minors of Z, and at least one coefficient is nonzero. A minor without g is already an ordered minor of Z.

For each fixed t, this is precisely the established H1 source: a rank-three plane on eight positive external rows with its last three columns parallel. Its image is the ten-dimensional closed H1 pair on the five-row span

$$
L_t=\operatorname{span}(Z_1,Z_2,g(t),Z_5,Z_6).
$$

The closed compression/splitting description is exact. It is a surjection from $[0,1]$ times the closed H1 source to $\Pi_{\geq0}$, with t redundant only when the compressed column vanishes. No global closed-product isomorphism is asserted.

## Recovered parameter and birationality

On a positive source cell of any of the six sections in (1)–(3), the compressed gap columns G and H are nonzero and independent. The positive rank-three exterior configuration modulo $L_{1256}$ preserves the rank of their rank-two nonnegative gap configuration. Therefore the target has

$$
\dim(Y\cap L_{1256})=1.
$$

Let $\eta$ annihilate the six-plane $Y+L_{1256}$. Since $g(t)$ lies in that six-plane,

$$
t\eta(Z_3)+(1-t)\eta(Z_4)=0,
\qquad
t=-\frac{\eta(Z_4)}{\eta(Z_3)-\eta(Z_4)}.
\tag{5}
$$

Both evaluations in (5) are nonzero and have opposite signs when $0<t<1$. They cannot both be zero: modulo the four anchors, the five exterior rows form a positive rank-three configuration. A covector vanishing on the first two rows $q_3,q_4$ has one common strict sign on $q_7,q_8,q_9$, and hence cannot annihilate their nonzero nonnegative H combination. Thus t is recovered rationally and smoothly at every positive point of these source cells.

For fixed t, the three sections in (1) are exactly the H1 sections obtained by omitting coefficient positions $2,4,6$ in its six-ray cyclic-polytope fiber. In compressed core order $(1,2,g,5,6,H)$, the middle equation is $\Delta_{234}=0$, which is $r(C_{2345})\leq2$ before compression. The two other sections are the exterior loops 7 and 9. The alternative parity choice gives (3).

The [H1 section theorem](rank-three-height-form.md#three-birational-source-sections) proves birationality and positive-cell injectivity for fixed t. Combining its inverse with (5) proves the same statements for each nine-point section. It also proves disjointness of their positive-cell images: a common target would have the same recovered t, contradicting the fixed-t cyclic-polytope triangulation.

## Closed coverage

The fixed-t H1 triangulation covers its entire closed image, including all lower base and fiber degenerations, as established in [the H1 closure and gluing theorem](fiber-one-gluing.md). Apply that closed cover to the compressed image of any point of $\Pi_{\geq0}$. At the same t, one of its three H1 source sections gives a nonnegative lift of the same target. Splitting g by t then gives a lift in the corresponding nine-point source section (1).

This proves (2) directly on every closed source point. The reverse containment is immediate from $\Pi_i\subset\Pi$. The alternative cover is identical. Each closed tile is the closure of its positive-cell image by compactness of its positroid source. Their relative interiors in the physical divisor cannot overlap: an open overlap would meet the generic recovered-t locus, where the fixed-t simplex interiors are disjoint.

This is a finite birational positroid tiling statement. It does not assume that a closed union of positive geometries automatically satisfies the recursive positive-geometry definition.

## Why these six source facets select endpoints

The dense source is obtained from the positive $\operatorname{Gr}(3,6)$ core by a two-column G split and a three-column H split. Its eleven source facets consist of two G loops, three H loops and six cyclic core-minor facets.

Only six are birational sections of the full eleven-dimensional target: the three H loops and the three cyclic minors not containing the core H label,

$$
\Delta_{123},\quad\Delta_{234},\quad\Delta_{345}.
$$

The two G-loop facets retain the one-dimensional H1 fiber and have ten-dimensional images. The three cyclic core minors containing H are the base minors $p_{12},p_{15},p_{45}$ of the H1 rank-two base; those source facets also retain the coefficient fiber and have ten-dimensional images.

There is a direct fixed-target explanation. Hold g fixed and vary the effective H row in its allowed projective line. Relative to an initial six-row frame, write

$$
W(s)=(I+s e_6b^\mathsf T)W(0).
$$

The unique core is then

$$
K(s)=K(0)(I+s e_6b^\mathsf T)^{-1}
=K(0)-\frac{s}{1+s b_6}K_6(0)b^\mathsf T.
$$

Every core minor containing label 6 scales by $(1+s b_6)^{-1}$, with constant numerator. Such a minor cannot become a new endpoint constraint in a generic fiber. The other three cyclic minors can vary and provide precisely the core-minor endpoint sections missing from the sparse-gap proposal. The fixed parity selections in (1) and (3) follow from the H1 cyclic six-ray orientation, rather than from a target-dependent choice of a coordinate maximum.

## Unit form identity

The parallel-column source rule and the established [H1 unit factorization](rank-three-height-form.md) give, with compatible orientations,

$$
\Omega_{\Pi}
=\frac{dt}{t(1-t)}\wedge\Omega_{\Sigma_{\mathrm{H1}}}
=\frac{dt}{t(1-t)}\wedge
\Omega_{\operatorname{Gr}_{\geq0}(2,5)}(T)
\wedge\Omega_{\Delta^5}(w).
\tag{6}
$$

The coefficient normalization is one. Taking the three selected source-facet residues and transporting them birationally gives the rational eleven-form identity

$$
\eta_M
=\omega_7+\omega_{\mathrm{mid}}+\omega_9
=\frac{dt}{t(1-t)}\wedge
\Omega_{\operatorname{Gr}_{\geq0}(2,5)}(T)
\wedge\Omega_{C_{6,4}(Q(t,T))}.
\tag{7}
$$

Each $\omega_i$ is the birationally transported canonical form of the corresponding source positroid. Its sign is the orientation induced by the selected simplex tile in the common target. The alternative three sections give the same rational form. Moving the frame with t only introduces additional base differentials into the relative fiber expression; they vanish after wedging the full base form. Thus the fixed-t identity is an identity of rational eleven-forms, not merely a pointwise comparison.

Internal cyclic-polytope triangulation poles cancel in (7). At $t=0$ and $t=1$, the effective matrix (4) remains positive and nondegenerate, so the generic vertical residues are the full H1 canonical forms with coefficient one. These endpoints are known closed ten-dimensional H1 positive geometries.

## Closed positive-geometry gap

The loop-7 and loop-9 tiles in (1) are already closed positive geometries: deleting the loop leaves an eight-point balanced facet, proved in [the balanced-facet theorem](rank-three-balanced-theorem.md). The middle tile is the new birational nine-point source image with ranks $r(C_{34})\leq1$, $r(C_{789})\leq1$, and $r(C_{2345})\leq2$. Its ambient image is the normal physical divisor $D_{1256}$, and the general positroid pole-center theorem controls poles of its transported source form.

The separate [middle-tile theorem](nine-mixed-middle-recursion.md#complete-generic-middle-tile-theorem) now proves its full closed recursion, using all 166 loop-free image models and the higher-corank source-image criterion. Hence every tile in (2) is a positive geometry on one common generic positive external-data set. The separate [closed height recursion](nine-mixed-height.md) now identifies every phase boundary pair and promotes (7) to a full phase theorem. The finite cover and generic seam cancellation alone do not establish that implication; see the [general gluing caution](codimension-three-gluing-obstruction.md).
