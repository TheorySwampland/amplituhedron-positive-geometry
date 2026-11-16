# Closed height proof for the nine-point mixed phase

For generic positive \(9\times7\) external data, the entire mixed phase with source ranks \(r(C_{34})\leq1\) and \(r(C_{789})\leq1\) is a positive geometry. It has sixteen first boundary pairs. The proof uses an induction on the full-height faces of the five-label rank-two base, together with the completed original three source sections. It does not invoke a general positive-geometry union theorem.

Status: complete current derivation, 2026-11-15; independent review pending. The generic external-data scope is inherited from the completed nine-point middle-tile descendants.

## Established input

Write

\[
\Pi=\{C\in\operatorname{Gr}(3,9):r(C_{34})\leq1,\ r(C_{789})\leq1\},
\qquad
P=\Phi_Z(\Pi_{\geq0}),\quad D=D_{1256}.
\]

The [three-section theorem](nine-mixed-section.md) gives the exact closed cover by the source sections

\[
\Pi_7=\Pi\cap\{C_7=0\},\quad
\Pi_m=\Pi\cap\{r(C_{2345})\leq2\},\quad
\Pi_9=\Pi\cap\{C_9=0\}.
\tag{1}
\]

Both loop sections and their birational descendants are established eight-point positive geometries. The [complete generic middle-tile theorem](nine-mixed-middle-recursion.md#complete-generic-middle-tile-theorem), using the final [center-one](nine-middle-center-one.md) and [two-triple](nine-middle-two-triples.md) image proofs, gives the same conclusion for every birational descendant of \(\Pi_m\). Thus all three original sections have their entire required recursion on one common generic positive external set.

The remaining input is the exact H1 scalar cone and its full-height base-face closure, established in [fiber-one-gluing.md](fiber-one-gluing.md). For a rank-two positroid base \(B\subset\operatorname{Gr}(2,5)\), let \(h(B)\) be its scalar height-cone dimension. The values are three, two, or one. A full-height base has \(h=3\), and its closed source has the full scalar cone over its base closure; no extra height equality is silently introduced. Lower-height closed faces retain their inherited equations.

## Compression and active family

Set

\[
C_3=tC_g,\qquad C_4=(1-t)C_g,\qquad 0\leq t\leq1,
\]

and use compressed order \((1,2,g,5,6,7,8,9)\). The external matrix

\[
R(t)=(Z_1,Z_2,tZ_3+(1-t)Z_4,Z_5,Z_6,Z_7,Z_8,Z_9)
\tag{2}
\]

is positive for every closed parameter value. Its fixed-\(t\) source is H1: the last three columns have rank one. The compact compression/splitting map is surjective onto \(\Pi_{\geq0}\).

Let \(B\subset\operatorname{Gr}(2,5)\), in order \((1,2,g,5,6)\), be a full-height positroid base of dimension \(r\). Call it active when its generic \(g\)-column is nonzero. Let \(\Sigma_B\) be the closed split positroid source obtained from its generic H1 lifts, and put

\[
P_B=\Phi_Z((\Sigma_B)_{\geq0}),\qquad
X_B=\overline{P_B}^{\mathrm{Zar}}.
\]

Then

\[
\dim\Sigma_B=r+6,\qquad \dim X_B=r+5.
\tag{3}
\]

The dense target chart has base \((0,1)\times B_{>0}\) and fiber \(C_{6,4}\). Its rational form is

\[
\eta_B=
\frac{dt}{t(1-t)}\wedge\Omega_{B_{\geq0}}(T)
\wedge\Omega_{C_{6,4}(Q(t,T))}.
\tag{4}
\]

The top base \(\operatorname{Gr}(2,5)\) gives the whole mixed phase.

The complex construction can be compactified over the projective split parameter. The five-dimensional span \(L_t=L_{1256}+\mathbb Cg(t)\) has constant rank for every projective \(t\): the images of \(Z_3,Z_4\) modulo \(L_{1256}\) are independent. Changes of the homogeneous \(g\)-normalization act by column scaling on \(B\), which preserves its positroid canonical form. Their extra base differentials vanish after wedging the split form. The relative \(\mathbb P^4\) incidence model is consequently projective and generically birational onto \(X_B\).

## Parameter recovery and exception

Put \(L=L_{1256}\), \(G=34\), \(H=789\). At every positive point with \(\dim(Y\cap L)=1\), let \(\eta\) annihilate \(Y+L\). Then

\[
t=-\frac{\eta(Z_4)}{\eta(Z_3)-\eta(Z_4)}.
\tag{5}
\]

The denominator cannot vanish. Modulo \(L\), the exterior rows \(q_3,q_4,q_7,q_8,q_9\) form a positive rank-three configuration. A covector vanishing on \(q_3,q_4\) has one strict common sign on \(q_7,q_8,q_9\), so cannot annihilate a nonzero nonnegative \(H\)-combination. Formula (5) includes the split endpoints.

Once \(t\) is recovered and \(H\ne0\), the supported two-plane is recovered as

\[
TZ=Y\cap L_t.
\tag{6}
\]

For an active full-height base, all failures of this ordinary recovered chart have image dimension at most \(r+3\), two below (3).

* If \(H=0\), the height line lies in \(\mathbb P(L_t/T)\cong\mathbb P^2\). The incidence dimension is at most \(1+r+2=r+3\).
* If \(T_g=0\), then \(T\) lies in the fixed anchor span \(L\), independently of \(t\). Over the base subvariety \(B_0=\{T_g=0\}\), the union of all extensions has dimension at most \(\dim B_0+4\leq r+3\). Here the nominal split parameter does not add an image dimension.

Nonzero independent gap directions imply the ordinary recovered chart. Conversely dependent nonzero directions force \(T_g=0\); a zero \(G\) block does also. Thus these cases exhaust the positive recovery exceptions. The failure of the unique-\(\eta\) chart is not always genuine loss of \(t\): when \(H=0,G\ne0\), the projected line \(g(t)\) can still recover it.

For the full phase the exceptional image has dimension eight: \(G=0\) gives an eight-dimensional seven-row image, \(H=0\) has dimension at most seven, and nonzero dependent gaps give dimension at most six.

## Normal ambient and actual interior

The loop-7 section of \(\Sigma_B\) has dimension \(r+5\) and is birational onto \(X_B\). For fixed \(t,T\), its five height rays span the full quotient five-space, so its complex image equals the full-height image. Formula (5) and the seven independent compressed external rows give its generic inverse.

This source is a birational descendant of the proved eight-point balanced facet obtained by deleting original label 7. Its image is therefore normal and satisfies

\[
H^0(X_B,\omega_{X_B})=0.
\tag{7}
\]

This argument concerns the complex ambient. The loop section is only one positive simplex part of the full cyclic-polytope family.

The interior of \(P_B\) is exactly the recovered chart with \(t\in(0,1)\), \(T\in B_{>0}\), and height in the polytope interior. Ordinary base and fiber boundaries have nearby outside perturbations. The two recovery exceptions are excluded from the interior as follows.

If \(T_g=0\), choose a fixed real split parameter \(t'\notin[0,1]\) and approximate \(T\) by nonloop-\(g\) points \(T_\epsilon\in B_{>0}\). Because the limiting \(T\) is supported only on the anchors, \(T_\epsilon R(t')\) still converges to it. Choose three-planes containing these two-planes and converging to the given \(Y\), generically on the rank-one-\(L\) chart. They belong to \(X_B(\mathbb R)\) and recover \(t'\), so cannot belong to \(P_B\).

If \(H=0\) and the chosen lift has \(T_g\ne0\), its height point lies in the triangle spanned by the three internal rays. These consecutive three vertices lie on the boundary of \(C_{6,4}\). Approximate the base by its positive cell and the height by such internal height points, then perturb the height slightly outside the fixed-base polytope and onto the recovered chart. The resulting targets approach \(Y\) but lie outside \(P_B\). The full-height cone closure justifies this approximation even at a smaller base face: discard the exterior coefficients tending to zero in a convergent source lift.

Hence the exceptions do not fill an interior chamber. The interior is smooth and oriented by its regular recovered product chart. Compactness and regular closure follow from the closed source.

## First boundary rule

For an active full-height \(B\), every first boundary is one of the following.

* The two split endpoints. Their entire closed pairs are the known fixed-external H1 full-height families over \(B\).
* A horizontal tetrahedral facet of the six-ray fiber.
* A base facet \(B'\) with nonloop \(g\), where either \(h(B')=3\) or \(h(B')=2\).

If \(h(B')=3\), this is the smaller active full-height family \(P_{B'}\). If \(h(B')=2\), the five-ray fiber is a four-simplex, and its source map is birational. If \(h(B')=1\), the image dimension is too small for a first boundary.

A base facet with \(T_g=0\) is contracted: its image dimension is at most \((r-1)+4=r+3\), below first-boundary dimension \(r+4\). It is not inserted as an additional full-height child. All lower base strata and the recovery exceptions satisfy the same codimension-two bound.

The proper incidence map to the normal \(X_B\) is an isomorphism at each target prime divisor's generic point. Thus different noncontracted incidence divisors cannot merge into a single first divisor. Closed boundary pieces always mean the images of their specified source closures, with inherited loops or height equations retained.

## Coverage by the original three sections

Every birational source face needed in this induction is a descendant of one of the original three sections (1).

Consider a generic horizontal tetrahedron or a height-two base face with nonloop \(T_g\). Its \(H\) block is nonzero. The target fixes \(t\) by (5) and \(T\) by (6). The original full mixed source has exactly the full H1 height cone at this \(T\).

At a tetrahedron, its supporting functional forces the two omitted coefficients to vanish, and the four remaining rays are independent. At a height-two face, all five rays are independent. Thus in both cases the positive source fiber in the **entire original mixed phase** is a singleton.

The original closed three-section cover then supplies this same source point in one selected source. Finitely many closed positroid intersections cover the Zariski-dense positive cell of the source face, so one original section contains its entire irreducible source closure. Every descendant of that face remains in that same completed section.

More concretely, if the source face has \(C_7=0\) or \(C_9=0\), the containment is immediate. Otherwise its generic coefficients at both labels are positive, and singleton-fiber uniqueness forces it into \(\Pi_m\). This includes a face with only \(C_8=0\). Every height-two face belongs to the middle section at its generic positive points.

This coverage uses the original full-source fiber, not merely injectivity in a smaller current height family. The full-height source closure property is essential. It proves that every required birational boundary pair, including all its later recursion, is among the already completed original tile descendants.

## Form and unit residue

The source parallel-column rule and the H1 source calculation give

\[
\Omega_{\Sigma_B}
=\frac{dt}{t(1-t)}\wedge\Omega_{B_{\geq0}}\wedge\Omega_{\Delta^5}
\tag{8}
\]

with coefficient one. The equality is inherited along every nonloop-\(g\), full-height base facet by the ordinary source positroid residue.

The nine horizontal residues of (4) are unit iterated coefficient residues of (8). By the preceding coverage, each is the canonical form of its whole closed birational image pair.

At a height-two base facet, the fixed-\(t\) H1 limit is the four-simplex canonical form with unit normalization. Splitting its nonzero \(g\)-column adds exactly \(dt/[t(1-t)]\) to its source form. Hence the vertical residue is the canonical form of its closed nine-point source image, also with coefficient one. This avoids an undetermined normalization from a family of already known positive geometries.

The split endpoint residues are the full H1 child forms. Since (2) remains strictly positive at both endpoints, compactness of the fixed source proves the entire closed limit; the transverse split coordinate gives coefficient one.

There are no extra poles. Apply the [adjugate valuation lemma](fiber-one-gluing.md#a-vertical-regularity-lemma) to a fixed simplex triangulation of the relative four-polytope. Each simplex term is regular at every complex base prime, and vanishes when its normalized limit loses dimension. Consequently:

* A full-height base limit retains its cyclic-polytope form.
* A height-two limit gives the unit four-simplex form.
* A height-one limit vanishes and cancels the base pole.
* Nonboundary complex base primes, including the projective split-chart transition, supply no vertical pole.

The relative simplex poles cancel horizontally except at the nine true fiber facets. Any incidence exceptional divisor has no target prime-divisor pole. These are statements about rational forms on the normal target, not an assertion of arbitrary union additivity.

## Full-height induction

Induct on \(r=\dim B\) among active full-height base families. The split endpoint pairs are already known H1 geometries. Every birational horizontal or height-two boundary is complete by original-section coverage. Every surviving full-height base boundary has smaller \(r\).

At \(r=0\), there is no base boundary left: the two split endpoints and all tetrahedral boundaries are known. Thus the induction begins without mistaking the remaining split family for a single fixed polytope.

The first-boundary rule is exhaustive, the residues are canonical and unit, and there are no other poles. Nonvanishing follows from a split endpoint residue. Equation (7) gives uniqueness. The exact interior argument supplies the required real geometry. This proves every active full-height family encountered by the induction.

The needed fixed-\(t\) H1 base families are within the already proved endpoint/cyclic recursion. A proper full-height base must lie on \(p_{12}=0\), \(p_{45}=0\), or \(p_{15}=0\): if all three are nonzero, a vanishing internal cyclic minor is an interior repeated slope and lowers the height dimension. Reflection treats the right endpoint case. No additional base catalog is required.

Applying the induction to the top base \(\operatorname{Gr}(2,5)\) proves that the entire mixed phase \(P\) is a positive geometry for generic positive \(Z\).

## Sixteen first pairs of the mixed phase

Use core base labels \((1,2,g,5,6)\). The two split endpoints are the full H1 pairs on the five-spans \(12456\) and \(12356\).

The five core base facets are:

| Base equation | Actual positive source feature | Complex closure |
| --- | --- | --- |
| \(p_{12}=0\) | Full-height left endpoint family | \(D_{1256}\cap D_{3456}\) |
| \(p_{45}=0\) | Full-height right endpoint family | \(D_{1256}\cap D_{1234}\) |
| \(p_{15}=0\) | Full-height cyclic family | \(D_{1256}\cap D_{2345}\) |
| \(p_{23}=0\) | \(r(C_{234})\leq1\) | \(\{Y:Y\cap L_{156}\ne0\}\) |
| \(p_{34}=0\) | \(r(C_{345})\leq1\) | \(\{Y:Y\cap L_{126}\ne0\}\) |

The last two are the completed middle first pairs. The first three are the full-height unions proved by the induction above.

Index the fiber rays by the three internal heights, followed by labels \(7,8,9\). The nine horizontal source faces are:

| Omitted ray positions | Additional source condition |
| --- | --- |
| \(1,2\) | \(r(C_{12345})\leq2\) |
| \(2,3\) | \(r(C_{23456})\leq2\) |
| \(1,4\) | \(C_7=0,\ r(C_{1234})\leq2\) |
| \(1,6\) | \(C_9=0,\ r(C_{1234})\leq2\) |
| \(3,4\) | \(C_7=0,\ r(C_{3456})\leq2\) |
| \(3,6\) | \(C_9=0,\ r(C_{3456})\leq2\) |
| \(2,5\) | \(C_8=0,\ r(C_{2345})\leq2\) |
| \(4,5\) | \(C_7=C_8=0\) |
| \(5,6\) | \(C_8=C_9=0\) |

Each row means the positroid closure containing the generic displayed tetrahedral source cell, with the parent parallel-block conditions retained. Each is a birational descendant of a completed original section. This table specifies the whole closed positive pairs; their raw complex intersections are not substituted for them.

All sixteen residues are nonzero, and the canonical eleven-form is the unit expression

\[
\Omega_P
=\omega_7+\omega_m+\omega_9
=\frac{dt}{t(1-t)}
\wedge\Omega_{\operatorname{Gr}_{\geq0}(2,5)}
\wedge\Omega_{C_{6,4}}.
\tag{9}
\]

The equality is now an identity of canonical forms of complete closed positive geometries. The proof is the explicit height induction, rather than the mere fact that the three tile images cover \(P\).

## Scope

The geometric cone, parameter, and closure statements hold for every positive external matrix. The complete recursive theorem uses the common generic set on which all middle-tile descendants have been proved normal with no regular top forms. It is therefore a **generic-positive-data theorem for the full mixed phase**.

Other source allocations on the same nine-point physical divisor and the full nine-point amplituhedron remain separate tasks. No conclusion about their union is inferred from this phase theorem.
