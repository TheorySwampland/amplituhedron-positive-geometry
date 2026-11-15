# Positive geometry for generic rank two tree amplituhedra

The current derivation proves the specified proposition for **every $n\geq6$ with $k=2$**. It includes the full recursively prescribed boundary forms, not only a tiling or top-level pole formula. **Independent review is pending.** The universal research problem remains unresolved for $k\geq3$ beyond the established elementary cases. No novelty or priority claim is made.

## Statement

For every integer $n\geq6$, there exists a nonempty real Zariski-open set

\[
U_{n,2}\subset\operatorname{Mat}_{n\times6}
\]

such that, for every $Z\in U_{n,2}$ with all ordered six-minors positive,

\[
\left(
\operatorname{Gr}_{\mathbb C}(2,6),
\mathcal A_{n,2,4}(Z)
\right)
\]

is a positive geometry in the Arkani-Hamed–Bai–Lam sense.

For a fixed global interior orientation, its canonical rational eight-form is nonzero and unique. Its poles are simple and occur exactly on the irreducible components of the algebraic boundary. Its residues are the canonical forms of the entire oriented boundary pairs, recursively ending in $\pm1$ at points.

The derivation also proves the stronger statement for every positive external matrix at $n=6,7,8$. The eight-point conclusion uses the explicit all-positive gluing result; the general theorem excludes a finite algebraic coincidence locus.

## Proof structure

The proof has three geometric steps and one extension step.

1. Establish every consecutive-interval incidence region of rank two as a positive geometry, for every positive external matrix and every $n$.
2. Decompose any other physical facet into at most two full-dimensional interval regions on selected external configurations.
3. Prove strict recursive gluing of those two regions on a common nonempty Zariski-open set.
4. Glue the canonical facet forms in the dualizing sheaf of the boundary and lift them uniquely to the ambient Grassmannian.

Each step below refers to its complete derivation. No general BCFW pushforward conjecture is an input.

## Interval geometry

For a cyclic interval $I$ of size $1\leq q\leq4$, put

\[
X_I=\{Y\in\operatorname{Gr}(2,6):Y\cap L_I\ne0\},
\qquad L_I=\operatorname{span}\{Z_i:i\in I\}.
\]

The [rank-two interval theorem](../work/rank-two-interval-theorem.md) proves that

\[
(X_I,\mathcal A_{n,2,4}(Z)\cap X_I(\mathbb R))
\]

is a positive geometry for every positive $Z$ and $n\geq6$. Its dense canonical form is the simplex base form wedged with the canonical form of a cyclic four-polytope on $n-1$ quotient rays.

The theorem includes its compactification. The positive region is the image of a single closed positroid region. Its first boundaries are shorter interval regions and finite-support product or positroid images. A horizontal fiber facet uses only four rays, reducing every auxiliary case to at most eight external labels. The needed $4|4$ product on eight labels is separately proved positive, with seven-label $3|4$ products as its boundaries.

A block-wedge argument rules out every noncoordinate vertical pole for arbitrary positive $Z$. Coordinate degenerations have the stated smaller-polytope limits, and source positroid logarithmic coordinates give unit residue normalization. Induction on $q$ supplies the full recursive axioms, rather than just the dense formula.

## Facet decomposition

The established topological-boundary theorem places every actual facet on a physical Schubert divisor

\[
D_I=\{Y:Y\cap L_I\ne0\},
\qquad I=\{a,a+1,b,b+1\}.
\]

The [two-phase decomposition](../work/rank-two-facet-decomposition.md) identifies its actual regularized positive region. At a generic rank-one incidence point, the nonnegative source has a supported line on $I$ and outside columns of rank one. Positivity forces all outside columns in one of the two complementary gaps to vanish. Thus the facet is the union of the closures of at most two interval phases, on the selected configurations consisting of $I$ and one gap.

A phase is full-dimensional precisely when its selected configuration has at least six rows. A single full phase is already a positive geometry by the interval theorem. Lower-dimensional appendages on the ambient divisor are excluded by the boundary definition's relative-interior regularization.

## Generic strict gluing

The [strict gluing theorem](../work/rank-two-gluing.md) handles two full phases. Their closed real contact is precisely the four-label positive Grassmannian

\[
P_I\simeq\operatorname{Gr}_{\geq0}(2,4).
\]

This follows from the two separated positive cones of the external rows projected to the two-dimensional quotient by $L_I$. A common point with a nonzero quotient direction would give a common ray of those cones, which positivity forbids.

On the incidence resolution, first boundaries are horizontal polytope facets and vertical supported-coordinate faces. Shared vertical descendants are again pairs of interval regions on a common $X_S$, with smaller $|S|$. At the first shared step, an endpoint deletion in one phase is an interior loop deletion in the other, so their common available labels shrink to at most three. Every later contact is contained in the positive Grassmannian on those common labels and has dimension at most two.

The [interior lemma](../work/interval-union-interior.md) proves that these contacts create no new interior points, including at the singular locus of $X_S$. Its local real rank-one determinantal model has connected smooth part; a contact of codimension at least two cannot separate that part. Thus each union has its actual smooth oriented interior and regular closed region, with no hidden interior-filling singularity.

Horizontal boundary varieties from different phases are generically distinct. Each horizontal five-plane contains an external row exclusive to its phase: otherwise all its generators would lie in the common span of at most four rows. Vary that exclusive row while keeping the other phase fixed. Equality of the two five-planes cannot be an identity. Equality over the supported-line function field is a polynomial coefficient condition on $Z$, so each proposed coincidence defines a proper real algebraic locus.

For fixed $n$, only finitely many physical facets, shared vertical states, and horizontal facet choices occur. Exclude all these coincidence loci and require the six-minors to be nonzero. This constructs a nonempty real Zariski-open set $U_{n,2}$. It meets the positive locus because the latter is a nonempty Euclidean open set.

On this set, the only shared first boundaries are vertical. Induction on $|S|$ proves that the oriented sum of the two phase forms is the canonical form of their entire union. Individual horizontal residues come from exactly one phase and cannot cancel; shared vertical residues are the already established smaller union forms. The induction starts with two four-polytopes whose facet varieties are distinct. It proves nonzero forms at every stage and all recursive unit residues, excluding null-union and multiplicity concerns.

Consequently every actual physical facet pair is a positive geometry with the orientation induced from the amplituhedron.

## Ambient extension

The [facet-extension theorem](../work/facet-extension.md) now supplies the top form.

The ambient variety $X=\operatorname{Gr}_{\mathbb C}(2,6)$ is smooth and projective, and

\[
K_X=-6H,\qquad H^0(X,K_X)=H^1(X,K_X)=0.
\]

Its physical boundary components are normal Schubert divisors, and their pair intersections are reduced and generically transverse on every codimension-two component, by [the two-divisor result](../work/two-divisor-geometry.md).

The canonical facet forms have balanced further residues: the oriented boundary-of-boundary identity gives a signed interior triangulation of the empty set, and the canonical-form additivity theorem converts that into a rational residue identity. A local logarithmic construction extends this balanced tuple across each codimension-two branch intersection. Since the reduced boundary $D$ is Cartier and Cohen–Macaulay, its dualizing sheaf extends the section across the remaining higher-codimension locus.

Adjunction and the two cohomology vanishings give

\[
H^0(X,\omega_X(D))\xrightarrow{\;\sim\;}H^0(D,\omega_D).
\]

The unique inverse image of the facet-form section is the required rational eight-form. It has only the prescribed simple boundary poles, is nonzero because its facet residues are nonzero, and inherits their entire recursive normalization. This proves the theorem.

## All-positive case at eight points

At eight points, the only new two-phase type has support $\{1,2,5,6\}$, with two gaps of size two. Both phases are ambient-isomorphic positroid geometries on six selected rows. Their fourteen first boundary varieties are distinct for every positive $Z$, and their contact is $P_I$ of dimension four. The [explicit eight-point proof](../work/eight-point-facet.md) therefore establishes strict gluing without a generic restriction. The other eight-point facets are already interval geometries or one-phase copies of the seven-point result.

Applying the same extension theorem proves positive geometry of $\mathcal A_{8,2,4}(Z)$ for every positive $8\times6$ matrix. At seven points the [earlier explicit theorem](seven-point-theorem.md) additionally provides a six-term formula for the top form.

## Remaining research

The construction identifies the canonical form abstractly through its facet residues and the dualizing-sheaf lift; it does not supply a new compact all-$n$ amplitude expression. The research problem only requires existence, uniqueness, pole support, and recursive residues, all of which are covered for rank two.

For higher rank, the general facet-extension reduction still applies, but positive geometry of the actual facet pairs is not established. The new rank-three constant-fiber result controls individual corank-one positroid images; it does not identify their recursive boundary regions or prove their gluing. Those are the next substantive requirements for the universal proposition.
