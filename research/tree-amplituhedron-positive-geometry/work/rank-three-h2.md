# Closure of the six-label height family

Research date: 2026-11-15. Status: complete H₂ positive-geometry derivation; independent review pending. The height-cone, closed-source, and recursive reduction below are now combined with the completed normality input and [unit/gluing theorem](endpoint-height-gluing.md). The earlier target list is retained to make the proof dependencies traceable.

## Source and dense image

Let \(Z\in\mathbb R^{8\times7}\) have positive ordered seven-minors, and write \(L=L_{123456}\subset\mathbb R^7\). Let B be the rank-two positroid variety on six labels whose positive open cell has parallel classes

\[
12\mid3\mid4\mid56.
\]

It has dimension six and is the positroid component specified by \(p_{12}=p_{56}=0\). Its rank-three height source is the positroid closure

\[
\Sigma_{H_2}:
\quad r(C_{78})\leq1,\qquad
r(C_{1278})\leq2,\qquad
r(C_{5678})\leq2.
\tag{1}
\]

The source has dimension eleven and its complex image has dimension ten. Define the closed positive image \(P_{H_2}=Z((\Sigma_{H_2})_{\geq0})\). This definition specifies the actual compact source-image pair; it does not add points from an arbitrary raw incidence intersection. On its dense open set, its complex ambient is the physical-intersection component \(D_{1234}\cap D_{3456}\).

When \(C_{78}\neq0\), its common direction determines

\[
T=\operatorname{rowspan}(C)\cap\mathbb R^{123456}\in B_{\geq0}.
\]

Choose the two supported rows to represent T. A third row is \((b_1,\ldots,b_6,b_7,b_8)\), modulo T and positive scaling. Then \(b_7,b_8\geq0\), and the remaining inequalities are precisely

\[
K(T)=\{b\in\mathbb R^6/T:
\Delta_{ijk}([T;b])\geq0\text{ for all }i<j<k\leq6\}.
\tag{2}
\]

Over the open base, choose positive weights \(u_i\) and slopes

\[
t_1=t_2=0<t_3<t_4<t_5=t_6.
\]

Modulo affine functions of the slopes, the allowed heights \(b_i=u_i f_i\) form a four-dimensional orthant. Its ordered generators are the prefix indicator at label 1, the two convex hinges at labels 3 and 4, and the suffix indicator at label 6. Adding the two exterior rays gives

\[
L_1,\ H_3,\ H_4,\ R_5,\ Z_7,\ Z_8.
\tag{3}
\]

The six quotient rays in \(\mathbb R^7/TZ\) form a strictly positive \(C_{6,4}\) configuration. This is the dense endpoint-block calculation from [rank-three-boundary-geometry.md](rank-three-boundary-geometry.md). The new certificate below proves the corresponding statement over every base boundary cell as well.

## Uniform cone certificate on the closed base

**Finite symbolic theorem.** The closed positive base B contains 217 positroid cells. On every such cell, (2) is a pointed simplicial cone, with h extreme rays and dimension h. The exact distribution is

| Height dimension h | Number of base cells | Positive quotient fiber |
| --- | ---: | --- |
| 4 | 92 | \(C_{6,4}\) |
| 3 | 82 | Four-simplex |
| 2 | 37 | Three-simplex |
| 1 | 6 | Two-simplex |

The quotient statement includes the two exterior rays, and holds for every positive Z. The certificate is [rank-three-h2-cone.py](rank-three-h2-cone.py); its complete cell descriptions and ray formulas are [rank-three-h2-cone.json](rank-three-h2-cone.json). Run `uv run --with sympy==1.14.0 work/rank-three-h2-cone.py` from the research unit. Its completed output reports all 217 cells and the counts above.

Here is the proof supplied by the certificate, including its continuous parameter scope.

1. A rank-two positroid cell is specified by its loops and cyclic parallel classes. The script enumerates these data, deduplicates by the complete base set, and retains exactly the cells with \(p_{12}=p_{56}=0\). Slopes are cumulative strictly positive symbolic gaps. If the first parallel class wraps around the cyclic cut, its terminal columns carry the standard negative signs. Arbitrary positive column weights factor positively from every determinant and are suppressed. These parameters cover the entire positive cell, not a finite sample.
2. A nonzero two-minor gives a quotient chart by setting two entries of b to zero. The twenty inequalities (2) then have four-dimensional normal vectors. Every candidate extreme ray is the signed vector of three-by-three minors of three active independent normals. All scalar products with all inequalities are certified to have constant sign throughout the positive gap domain. The sign test uses a polynomial with coefficients of one sign, or a factorization into such polynomials. Active-set signatures remove duplicates.
3. Every retained ray remains nonzero, and a maximal minor of the retained ray matrix has strict constant sign. Thus there are exactly h independent rays. The cone is pointed because vanishing of all its three-minors forces \(b\in T\). The enumeration of triples of active normals therefore exhausts its extreme rays even when the cone has dimension less than four.
4. Prepend the two T rows to every selected quotient-ray coefficient matrix. For h=4, every five-ray selection has ordered seven-minors of one common nonzero sign, with at least one strictly nonzero coefficient. Cauchy–Binet proves all ordered quotient five-minors are strictly positive. For h=3, the same calculation proves the five rays independent. For h=2 and h=1, the six-row or five-row coefficient space is nonnegative up to overall orientation, so its vectors have at most five or four sign changes. It cannot contain the alternating full-support kernel of the positive \(8\times7\) matrix. Projection is therefore injective on that coefficient space, proving the lower simplex statements.

The 92 full-height cells occur in base dimensions zero through six with respective counts

\[
13,\ 20,\ 22,\ 19,\ 12,\ 5,\ 1.
\tag{4}
\]

In particular, base-dimension induction has finitely many full-height members and begins with ordinary cyclic four-polytopes.

## Exact full-height source closure

Let \(B'\subset B\) be any positroid base closure whose open cell has h=4, and let \(\Sigma_{B'}\) be the generic positive height-lift source closure with both exterior coefficients positive. If \(r=\dim B'\), its source dimension is \(r+5\) and its image dimension is \(r+4\).

Its complete nonbasis pattern has three kinds of equations:

* exterior parallelism;
* two-internal/one-exterior minors forced by base nonbases of (B');
* internal triples whose three T columns have rank at most one throughout (B').

There is no further height equation. Indeed, h=4 means K(T) spans all of \(\mathbb R^6/T\). An internal three-minor vanishing on the interior of K(T) must therefore be the zero linear functional on this quotient. This happens exactly when all three base two-minors on its labels vanish. These base nonbases persist on the entire closure of (B'). An internal triple may consequently vanish identically despite full height; it then imposes no additional condition on b.

It follows that, over every \(T_0\in B'_{\geq0}\) with nonzero exterior block, the **entire closed positive source fiber** is exactly

\[
\mathbb P\bigl(K(T_0)\times\mathbb R_{\geq0}^{2}\bigr).
\tag{5}
\]

For the forward inclusion, the exterior rank-one condition recovers T, and its two-internal/one-exterior minors recover the nonnegative base plane and its required nonbases. The other inequalities are exactly (2). Conversely every point of (5) is nonnegative and satisfies every source nonbasis equation, so it belongs to the closed positroid source. The positroid closure theorem supplies approximation by the open source cell. When both exterior coefficients are zero, first add an arbitrarily small nonnegative exterior row in the same third-row direction. All rank conditions and inequalities remain valid, so the same statement identifies the closure in the incidence space.

This argument is specific to the full-height source. A lower-height source can have additional internal three-minor equations and must retain its actual positroid closure. The subsequent induction uses those lower-height sources as birational boundary geometries, not as arbitrary full cones over their own base closures.

## Normal ambient and the non-small incidence divisor

Let \(X_{B'}\) be the complex image of the full-height family. Set source column 8 to zero. Its remaining four height rays and one exterior ray span the five-dimensional quotient on the open base. Thus this source facet has dimension \(r+4\) and has the same complex image \(X_{B'}\). The seven rows \(Z_1,\ldots,Z_7\) are independent, so its external map is an ambient linear isomorphism. Therefore \(X_{B'}\) is isomorphic to a positroid variety: it is normal, has rational singularities, and has no regular top form. This argument is about the ambient complex image; the loop section's positive simplex is only part of the parent polytope.

The proper incidence model is

\[
E_{B'}=\{(T,Y):T\in B',\ TZ\subset Y\}\longrightarrow X_{B'},
\tag{6}
\]

a \(\mathbb P^4\)-bundle over (B'), birational because \(TZ=Y\cap L\) whenever \(Y\not\subset L\). In contrast with H₁, the sublocus \(Y\subset L\) is a \(\mathbb P^3\)-bundle and is a divisor in (6). It must not be discarded by a smallness argument.

Positively, this divisor is exactly \(b_7=b_8=0\). The two exterior rows have the same nonzero direction in the one-dimensional quotient \(\mathbb R^7/L\), since their coefficients in the alternating kernel have opposite signs. Hence a nonnegative exterior combination can vanish in that quotient only when both coefficients vanish. In the cyclic fiber, the four internal height rays form the tetrahedral facet omitting positions 5 and 6. Its source has loops 7 and 8.

For the root base B, this divisor maps birationally onto \(\operatorname{Gr}(3,L)\). A generic three-plane \(Y\subset L\) has \(\operatorname{Gr}(2,Y)\simeq\mathbb P^2\) of possible T. The two equations \(p_{12}(T)=p_{56}(T)=0\) are two independent linear equations there, so they select a unique T generically. Its positive image is \(\operatorname{Gr}_{\geq0}(3,6)\), transported through the six independent external rows: after imposing loops 7 and 8, every equation in (1) is automatic and there is no internal nonbasis, since the root base has no parallel triple. This is a known full positive geometry.

For a smaller full-height base (B'), the same incidence divisor may contract. If it has divisorial image, its actual positive source face still has loops 7 and 8 and its image is an invertible positroid image. If it contracts, it contributes no target first divisor or divisorial pole. No normality assertion is inferred from the connectedness of fibers. Proper birationality onto the separately proved normal target ensures that every target prime divisor is visible on (6), regardless of this possible contraction.

## First boundary and finite recursion

Outside the preceding support divisor, T is uniquely recovered. Every first boundary of a full-height \(r+4\)-dimensional family is therefore one of:

* a tetrahedral horizontal facet of its \(C_{6,4}\) fiber over the open base;
* the full-height family over a base positroid facet with h=4;
* a five-ray simplex family over a base positroid facet with h=3.

The support divisor is already the horizontal facet with the two exterior rays omitted. A base facet with h=2 has image dimension at most \((r-1)+3=r+2\), and h=1 is smaller still. A base stratum of codimension at least two has image dimension at most \(r+2\), because every fiber image has dimension at most four. Thus none supplies an additional first boundary, including after allowing incidence-rank jumps. Compactness of the source and (5) identify the closures of the listed regions as their actual closed positroid source images.

The root base has exactly the following eight first faces:

| Base degeneration | Generic height dimension |
| --- | ---: |
| Loop 1 | 4 |
| Loop 2 | 3 |
| Loop 5 | 3 |
| Loop 6 | 4 |
| Parallel class 123 | 4 |
| Parallel class 34 | 3 |
| Parallel class 456 | 4 |
| Wrapping parallel class 1256 | 4 |

Together with the nine cyclic fiber facets, these give seventeen distinct first-boundary closures of H₂. Horizontal boundaries dominate the open base, while vertical boundaries dominate different base divisors, so the latter do not identify with the former away from the support divisor. Among the horizontal faces, every one with at least one exterior ray present retains T and has a distinct tetrahedral generic fiber. The all-internal face lies in \(Y\subset L\), distinguishing it from the other eight. Thus none of these first residues is doubled by a generic component identification.

The three root height-drop faces have a particularly direct source description. A base loop at the internal label 2 forces \(b_2=0\), hence source loop 2; a base loop at label 5 forces source loop 5. The base merger 34 forces source columns 3 and 4 parallel. Generically these lie in the selected \(\Delta_{234}\), parallel-56, and \(\Delta_{234}\) sections, respectively, and in no other selected section. Both exterior coefficients are positive at their generic points. Thus their weight-one vertical residues can also be read directly from a single tile; the uniform thinness argument below is needed only to avoid a separate case list for later full-height base descendants.

Every h=3 vertical child is birational: its five coefficient rays are independent and T is recovered when its exterior coefficients are positive. The horizontal faces containing an exterior ray are also birational because their four rays are independent. A horizontal face with both exterior coefficients zero has source loops and is already an invertible positroid image. The only recursive nonbirational step is therefore the same full-height family over a strictly smaller base.

## Section catalog and its exact role

Use the cyclic triangulation of (3) obtained by omitting positions 2, 4, and 6. The three source sections are

| Omitted ray | Source positroid section | Catalog identifier |
| --- | --- | ---: |
| \(H_3\) | Main positroid closure with \(\Delta_{234}=0\) | 17905 |
| \(R_5\) | \(r(C_{56})\leq1\) | 14759 |
| \(Z_8\) | Source loop 8 | 14670 |

The second section must be specified by the parallel-pair rank condition. The equation \(\Delta_{456}=0\) is its dense height equation, but a raw intersection with that equation can also acquire base-degenerate components. Likewise the first entry denotes its designated positroid closure, not an unrestricted hypersurface intersection.

The [H-family catalog](rank-three/h-catalog.json), generated by [h-catalog.py](rank-three/h-catalog.py), contains all 347 nonloop birational positroid descendants of the two nonloop H₂ sections. Its facet-reachable list equals its full birational-descendant list. Source loops use invertible seven-row maps and need no additional normality theorem.

This all-descendant scope is sufficient for every birational first boundary in the full-height base recursion. At a generic h=3 vertical face, or a horizontal tetrahedral face with nonzero exterior block, the positive lift in the **entire original H₂ source** is a singleton. Equation (5) identifies the full original fiber; the five-ray simplex is injective, and the cyclic-polytope facet has zero coefficients at two circuit positions of opposite signs, which prohibits any nontrivial positive shift along the circuit. The three closed selected-section images cover the closed parent by dense triangulation and compactness. Thus the unique lift lies in a selected source section. A finite union of closed positroid intersections covering the dense positive source cell forces its irreducible source closure to lie in at least one section. All its later birational descendants are therefore covered by the catalog. The all-internal horizontal face is separately covered by its source loops.

At the time of this note's first write, the normality reduction leaves the following eleven complex classes for H₂:

| Image dimension | Representative identifiers |
| --- | --- |
| 9 | 6903, 7592, 11445, 11910, 15201 |
| 8 | 6408, 7594, 7600, 7610, 11922 |
| 7 | 7604 |

The catalog records actual source members and label-permutation witnesses. A representative can belong to another parent's positive pair: the witness transfers complex normality only, while the source-to-image theorem is applied to the actual H₂ descendant and its own orientation. The full geometry conclusion requires all these normality classes, not merely their dimension or first-divisor regularity.

The subsequent [Lam–Brion calculation](endpoint-height-class.md) proves normality for H₂ representatives 6903, 11445, 15201, and 6408. The current H₂ list therefore consists of seven classes: 7592 and 11910 in dimension nine; 7594, 7600, 7610, and 11922 in dimension eight; and 7604 in dimension seven. The table above preserves the earlier reduction rather than silently replacing its historical scope. The broader parent catalog also contains sources outside the three selected sections, but they are not required by the H₂ singleton-lift coverage argument just proved. In that argument the uniqueness is in the original closed source because T is recovered from the hyperplane L and (5) applies there; uniqueness only inside a smaller source would not suffice.

## Conditional form and geometry conclusion

Assume the unit source factorization

\[
\Omega_{\Sigma_{H_2}}=
\Omega_{B_{\geq0}}\wedge\Omega_{\Delta^5}
\tag{7}
\]

in the four height and two exterior coefficient coordinates, and normality of every birational descendant in the preceding catalog. Then H₂ and every full-height base family in (4) are positive geometries. The dense canonical form is

\[
\eta_{B'}=
\Omega_{B'_{\geq0}}(T)\wedge
\Omega_{C_{6,4}(Q(T))}.
\tag{8}
\]

Here is the precise reduction to the gluing argument, rather than an assumption that a union of three positive geometries is itself a positive geometry.

The adjugate valuation lemma in [fiber-one-gluing.md](fiber-one-gluing.md) makes every simplex fiber form regular along every complex base divisor, and makes a degenerate simplex vanish. At a base boundary, (5) and pointedness identify the positive limiting ray cone with the entire closed height cone. The surviving simplices therefore give the limiting canonical polytope with coefficient one. An h=4 vertical residue is (8) for the smaller base. An h=3 vertical residue is the simplex form. At \(h\leq2\), the limiting fiber dimension drops below four and the fiber form vanishes, cancelling the base pole. Thus no extra vertical pole appears.

The factorization (7) passes to every h=4 base child by the source positroid residue: its full six-coefficient source simplex persists and the relevant source divisor is unique. Horizontal tetrahedral residues are unit iterated coefficient residues. For a height-drop h=3 vertical child, its generic source is a codimension-two positroid face and its closed parent positive fiber is a point. The two source facets containing that face, counted by positroid thinness, are the two endpoints of the parent coefficient interval. Their circuit signs are opposite. The chosen odd/even cyclic triangulation selects exactly one endpoint, so the vertical residue has coefficient one. This is the uniform height-drop mechanism being recorded in the companion gluing extension; it does not require the two exterior loop sections available in H₁.

The birational frontier and normality theorem then identifies every horizontal and h=3 vertical residue with the canonical form of its entire closed boundary pair, including all recursive descendants. For the support divisor, use the loop-source form and its unit coefficient residue; proper birational incidence maps may have exceptional divisors, but divisors contracted to target codimension at least two supply no target first residue. Normality and absence of regular top forms on \(X_{B'}\) give uniqueness. Compact source images are regular closed, and their smooth oriented interiors are the open source-cell images by the corank-one interior theorem. The nonzero horizontal residues give nonvanishing.

Induction on r completes the theorem once the cited normality and unit inputs are supplied. Those inputs are now complete. At r=0 the family is \(C_{6,4}\); for higher r all nonbirational first children have strictly smaller base dimension and all other children are the birational catalog pairs or loop pairs. In particular, the new divisor \(Y\subset L\) is handled explicitly rather than excluded by an incorrect codimension-two estimate.

The resulting closed H₂ pair on \(D_{1234}\cap D_{3456}\) is a positive geometry for every positive external matrix, with the base form wedged with the cyclic-polytope fiber form and the complete unit-residue recursion. The all-positive H₃, H₄, and ambient \((3,8)\) conclusions use their separate geometric arguments and the [assembly proof](rank-three-assembly.md).
