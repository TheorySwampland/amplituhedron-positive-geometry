# Generic strict gluing of rank-two facets

Status: complete derivation, 2026-11-15; **independent review pending**. This proves positive geometry of every actual physical facet of a rank-two tree amplituhedron for Zariski-generic positive external data. It uses the established [rank-two interval theorem](rank-two-interval-theorem.md), including its closed boundary classification. Top-form assembly on the eight-dimensional amplituhedron is a separate step.

## Statement

For every fixed $n\geq6$, there is a nonempty real Zariski-open set

$$
U_n\subset\operatorname{Mat}_{n\times6}
$$

such that every actual physical facet pair of $\mathcal A_{n,2,4}(Z)$ is a positive geometry for every positive $Z\in U_n$. The form on a facet with two full-dimensional phases is the sum of its oriented phase forms. The proof establishes strict nonvanishing at every recursively shared boundary, rather than only pseudo-positivity of the union.

The generic restriction is used only to exclude coincident horizontal boundary varieties from different phases or their shared vertical descendants. The individual interval geometries and the real-contact statements below hold for every positive Z.

## Phase and descendant state

Fix a physical support $I=(a,a+1,b,b+1)$, and let G and H be its two complementary gaps. Write

$$
A=I\cup G,\qquad B=I\cup H.
$$

The [phase decomposition](rank-two-facet-decomposition.md) says that the actual regularized facet region is the union of its full-dimensional phases on these selected configurations. A phase is full-dimensional precisely when its configuration has at least six rows. Each full phase is a consecutive-four interval geometry after the appropriate twisted cyclic reorder, so its complete positivity and form are supplied by the interval theorem. If only one phase is full-dimensional, that already proves the facet statement. A gap of length zero is the ordinary consecutive-four case.

Consider therefore two full phases. Their supported four-label orders, suppressing the matching twists on the external rows, are

$$
(a,a+1,b,b+1),\qquad (b,b+1,a,a+1).
\tag{1}
$$

A shared vertical descendant is specified by its two available label configurations A and B and by a common supported subset $S\subseteq A\cap B$, with $q=|S|\leq4$. Its complex variety is

$$
X_S=\{Y\in\operatorname{Gr}(2,6):Y\cap L_S\ne0\},
\qquad \dim X_S=q+3.
$$

Each of its two regions is an interval geometry in its own ordered, signed external configuration. The vertical rule from the interval theorem is exact for closed regions:

* Deleting an endpoint from the supported interval retains that label in the available configuration as a new exterior label.
* Deleting an interior supported label makes it a loop and removes it from the available configuration.

An interior deletion is divisorial only when the available configuration has at least seven rows. With six rows that degeneration loses an additional dimension and is not a first boundary; no five-row interval geometry is introduced.

At the initial four-label state, every label is an endpoint in exactly one order in (1), and an interior label in the other. Therefore, after any shared first vertical step, the intersection

$$
K=A\cap B
$$

has at most three labels. It can only shrink later. The supported subset S remains inside K. There are finitely many such descendant states for fixed n, since q decreases at each step.

## Real contact and admissible interior

The two original phase closures meet exactly in

$$
P_I\simeq\operatorname{Gr}_{\geq0}(2,4)
\subset\operatorname{Gr}(2,L_I).
\tag{2}
$$

The quotient-cone argument in [eight-point-contact.md](eight-point-contact.md) works for arbitrary gap lengths. In $V/L_I$, the projected external rays in G and H form two separated blocks of a positive rank-two configuration. Any nonzero nonnegative combination of G rays has strictly positive determinant with any nonzero nonnegative combination of H rays. A phase point whose projection has rank one therefore cannot belong to both phases. A common point has $Y\subset L_I$, and the physical incidence-rank identity then forces every nonnegative source lift to be supported on I. This proves (2), including the closed boundary.

Every descendant remains a subset of its original phase. A point common to both descendants is consequently in $P_I$. The source lift on the four independent rows I is unique. Availability in both selected configurations forces this unique lift to be supported on their common labels K. Hence descendant contacts satisfy

$$
P_A(S)\cap P_B(S)\subseteq
P_K\simeq\operatorname{Gr}_{\geq0}(2,|K|).
\tag{3}
$$

After the first shared vertical step, their real dimension is at most two; for fewer than two common labels the contact is empty. Since $\dim X_S=q+3\geq4$, this is always codimension at least two. At the original state, (2) has dimension four inside dimension seven and satisfies the same codimension bound.

The [interval-union interior lemma](interval-union-interior.md) now supplies the technical real-region condition at every state: the union is compact, semialgebraic and regular closed, and its interior is exactly the disjoint union of the two smooth oriented interiors. This includes higher-incidence points $Y\subset L_S$. The local real model there is

$$
\mathbb R^{2(q-2)}\times
\{M\in\operatorname{Mat}_{(6-q)\times2}(\mathbb R):\operatorname{rank}M\leq1\}.
$$

Its dense smooth part is locally connected. Removing a semialgebraic contact of codimension at least two cannot disconnect it, so two closed regions cannot fill an additional interior neighborhood along their contact. In particular, the Euclidean boundary of the union is the union of the two Euclidean boundaries.

## Generic exclusion of a shared horizontal divisor

This is the algebraic step that permits a strict induction instead of an assumption about unions.

Use the incidence model

$$
\widetilde X_S=\{(\ell,Y):\ell\subset L_S,\ \ell\subset Y\}
\longrightarrow X_S.
$$

It is a $\mathbb P^4$-bundle over $\mathbb P(L_S)$ and is an isomorphism on rank-one incidence. Its exceptional locus has codimension at least two for $q\leq4$. A horizontal boundary over a generic base point is a tetrahedral facet of the corresponding cyclic four-polytope, hence uses exactly four quotient rays. Its complex closure is determined by the five-plane

$$
E_A(Z,\ell)=\operatorname{span}(\ell,\text{the four selected rays})\subset V.
\tag{4}
$$

Each selected ray is either a tail combination of supported rows, lying in $L_S$ modulo $\ell$, or an exterior row $\pm Z_j$. Nonzero projective rescalings do not change (4).

At every state, $K=A\cap B\subseteq I$ has at most four labels. If all selected exterior rows for an A-horizontal facet had labels in K, then every vector in (4) would lie in $L_K$, whose dimension is at most four. This contradicts $\dim E_A=5$. Thus every A-horizontal facet contains at least one exterior row

$$
Z_e,\qquad e\in A\setminus B.
\tag{5}
$$

The five-plane of any B-horizontal facet is independent of this row. Hold all other external rows fixed and vary $Z_e$ in a small open ball preserving positivity. At a generic common complex base line $\ell$, the B five-plane is fixed, whereas the A five-plane contains the freely varying row $Z_e$. Therefore their equality cannot be an identity in the external data. The base line need not be positive for both phases: their base cones are Zariski dense in the same complex projective space, so equality of horizontal *varieties* would require equality over its common function field.

More explicitly, represent the five-planes by polynomial dual covectors $\lambda_A(Z,u),\lambda_B(Z,u)$, using an actual supported-line coordinate $u$ on $L_S$ and the wedge of the five vectors in (4). Equality of the two horizontal varieties implies

$$
\lambda_A(Z,u)\wedge\lambda_B(Z,u)=0
$$

identically in u. Vanishing of every coefficient is a real algebraic condition on Z. The free-row argument proves that this condition is proper. This establishes a proper algebraic exceptional locus for each proposed pair of horizontal boundaries.

For fixed n there are only finitely many physical facets, descendant states, and tetrahedral facet choices. Exclude all these coincidence loci, and also require every ordered six-minor to be nonzero. Their complement contains a nonempty real Zariski-open set $U_n$. It meets the positive locus, since a finite union of proper real algebraic subsets cannot contain a nonempty Euclidean open set. This proves the required generic quantifier uniformly over every recursive state used in the argument.

For $Z\in U_n$, horizontal boundary varieties from different phases are therefore distinct. A horizontal boundary cannot equal a vertical one: on the incidence model the former dominates the base, while the latter lies over one supported-coordinate hyperplane. Thus the only possible shared first boundary varieties are

$$
X_{S\setminus\{i\}},
\tag{6}
$$

for labels i whose vertical degeneration is divisorial in both phases. Distinct labels give distinct such varieties, since the supported rows are independent.

## Boundary region of the union

At a nonshared complex boundary divisor, the regularized union-boundary pair is exactly the individual phase boundary pair. The other phase's boundary is a finite union of different irreducible divisors and lower-dimensional strata, so its intersection with that divisor has dimension at most one less than the divisor. It cannot alter its relative interior or regularized closure. Possible intersections with the other phase's interior do not arise: regular closure and the contact bound (3) rule them out.

At a shared vertical divisor (6), its regularized region is the union of the two closed vertical child regions specified by the endpoint/interior rule. No other full-dimensional part is added. Each child is regular closed, and its common contact again satisfies (3); the interior lemma shows that their union is already the required regularized closure.

This identifies complete boundary pairs. It does not replace them by raw intersections with the full amplituhedron, and it does not globally merge lower-dimensional varieties reached through unrelated parents.

## Strict induction and form

Orient each phase by its induced parent orientation. These choices may differ by a sign in a common coordinate chart. Because the interiors are disjoint, they still define an orientation on the union. Write their canonical forms as $\Omega_A,\Omega_B$ with those choices, and set

$$
\Omega_{A\cup B}=\Omega_A+\Omega_B.
\tag{7}
$$

We prove strict positive geometry and (7) by increasing q, simultaneously for every generated state on the fixed generic data.

**Base q=1.** Each phase is a four-dimensional projective polytope. There is no vertical boundary. Their horizontal boundary varieties are distinct by construction of $U_n$, and every actual union-boundary pair is an individual polytope facet. Equation (7) therefore has its prescribed simple pole and nonzero canonical residue at each boundary. It is nonzero because at least one such residue is nonzero. The ambient $X_S\cong\mathbb P^4$ has no regular top forms, giving uniqueness. The full recursion is the already established recursion of each boundary polytope.

**Inductive step.** Suppose the result holds for the generated states with supported size less than q. The first boundaries of the union are precisely the following:

1. An individual horizontal boundary, already a strict positive geometry by the interval theorem.
2. An individual, nonshared vertical boundary, also a known strict interval geometry.
3. A shared vertical boundary, whose complete region is the child union on $X_{S\setminus\{i\}}$, strict by the induction hypothesis.

The sum (7) has no poles beyond this list. At an individual boundary, the other summand is regular at the generic point, so its residue is exactly the known individual canonical form. At a shared vertical boundary, linearity of residue gives the sum of the two induced child forms, which is exactly the child's canonical form by induction. In particular it is nonzero; cancellation to a null boundary is excluded by the induction, not assumed away.

Every phase has at least one horizontal fiber facet, and none is shared. Its nonzero residue proves that the top form (7) is nonzero regardless of the relative induced orientation signs. The normal Schubert variety $X_S$ is rational with rational singularities and has no regular reflexive top forms, so the form is unique. All boundary pairs are already full positive geometries, and their recursive point residues are therefore $\pm1$. This proves the strict axioms at size q.

At q=4 this applies to the two original full-dimensional phases and proves the separated physical facet. Together with the interval theorem and the one-phase cases, it proves the stated facet theorem for every physical support.

## Why the null-union concern is resolved

Some shared base sign cones can fill a projective line, so a proof using the base simplex alone would be invalid. The induction instead retains the full fiber region and its polar data. At its q=1 endpoint, the two four-polytope regions have different generic facet hyperplanes. Their canonical forms cannot cancel because an individual facet has a nonzero residue supplied by exactly one summand. Every higher shared vertical sum inherits this strict nonvanishing. This is the mechanism that prevents a null component or a doubled leading residue.

The eight-point symmetric facet has no shared first boundary at all and satisfies the stronger all-positive statement proved in [eight-point-facet.md](eight-point-facet.md). At nine points and beyond the shared vertical recursion is essential. The present argument supplies it on a common nonempty Zariski-open set; it does not claim that exceptional positive external data are harmless.

## Scope

This note proves full recursive positive geometry of all rank-two physical facet pairs for generic positive Z. It provides their canonical forms as finite sums of the known interval phase forms and recursively identifies every shared boundary sum. It does not compute an explicit general eight-form or identify it with a scattering-amplitude formula. The [ambient extension theorem](facet-extension.md) uses these facet forms to prove the full [rank-two positive-geometry statement](../output/rank-two-theorem.md).
