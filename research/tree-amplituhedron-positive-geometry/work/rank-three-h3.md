# Rank-three H3 closure

Date: 2026-11-15. Scope: the ten-dimensional H3 region on $D_{1234}\cap D_{4567}$ for positive $8\times7$ external data. Status: complete closed positive-geometry derivation, including the positive recovery exception and actual-boundary coverage below; independent review pending. The proof does not require normality of every unrelated birational descendant of the original source.

## Source and base

Write $L_J=\operatorname{span}\{Z_j:j\in J\}$. The source is the eleven-dimensional positroid variety

$$
\Pi=\{C\in\operatorname{Gr}(3,8):
r(C_{1238})\leq2,\quad r(C_{5678})\leq2\}.
\tag{1}
$$

Its image closure is the normal ten-dimensional two-divisor variety

$$
X=D_{1234}\cap D_{4567},
$$

and its actual closed H3 region is $Q=\Phi_Z(\Pi_{\geq0})$, with the orientation inherited from its parent consecutive facet. This is the same full-dimensional phase identified in [the interval reduction](rank-three-interval.md). The positive source-cell fiber has dimension one, and [the corank-one interior theorem](twist-fiber-rigidity.md) identifies the interior of Q with the image of that cell.

When $C_8\ne0$, its annihilating two-dimensional row-combination space gives T, supported on $1234567$, with parallel classes $A=123$, $B=567$, and singleton 4. Let $\mathcal B\subset\operatorname{Gr}(2,7)$ denote this six-dimensional positroid base. The remaining row is a height in $\mathbb R^7/T$, together with one nonnegative exterior coefficient at 8. Its full cone is

$$
K(T)=\{b\in\mathbb R^7/T:\Delta_{ijk}([T;b])\geq0\text{ for every }i<j<k\leq7\}.
\tag{2}
$$

The exact [base-cone certificate](h3-base-cone.md), [code](h3-base-cone.py), and [data](h3-base-cone.json) establish the following for every point of all 259 positive base cells. The reduction to finitely many representatives is exact because each base cell has at most three projective directions and hence no cross-ratio parameter.

| Height dimension h | Base cell count | Minimal lift-cell fiber dimension |
| ---: | ---: | ---: |
| 1 | 2 | 0 |
| 2 | 14 | 0 |
| 3 | 49 | 0 |
| 4 | 92 | 0 |
| 5 | 101 | 1 |
| 5 | 1 | 2 |

Every cone is pointed and simplicial. With exterior ray 8 added, its quotient image is a strictly positive cyclic four-polytope $C_{6,4}$ for h=5, and an h-simplex for $h\leq4$. The exceptional final row is the full-support cyclic merger of A and B, with singleton 4 a coloop. Its contraction is analyzed below.

## Recovery and exceptional image

Use the invertible external map on rows $1234567$ to regard a target Y as a three-plane $S\subset\mathbb C^7$. The equations of X are

$$
r(S|_{123})\leq2,\qquad r(S|_{567})\leq2.
$$

If both restriction ranks are two and their kernel lines are distinct, the base is recovered uniquely by

$$
T=\ker(S\to\mathbb C^{123})+
\ker(S\to\mathbb C^{567}).
\tag{3}
$$

This is a rational algebraic recovery. It also works when the chosen source representative has $C_8=0$: it is a construction from Y itself.

The incidence map

$$
q:E_{\mathcal B}=\{(T,Y):T\in\mathcal B,\ TZ\subset Y\}
\longrightarrow X
\tag{4}
$$

is a projective four-space bundle over the normal base, followed by a proper birational morphism. Its recovery-exceptional target is contained in three loci:

* $r(S|_{123})\leq1$. The rank-one Schubert locus has dimension eight in $\operatorname{Gr}(3,7)$; the other endpoint determinant cuts it nontrivially, leaving dimension seven.
* $r(S|_{567})\leq1$, likewise of dimension seven.
* $Z_4\in Y$, of dimension eight. This is precisely the case where both rank-two restriction kernels coincide.

The last locus shows why (4) is **not small**. A general Y containing $Z_4$ has a projective line of admissible T through $Z_4$, so its inverse image is nine-dimensional. It is an exceptional divisor over a codimension-two target. The rank-one endpoint loci have at most one-dimensional recovery fibers; the simultaneous rank-one locus has dimension four and recovery fibers of dimension at most two.

This does not invalidate a divisorial pole audit. A proper birational map from the normal incidence variety to the normal target identifies the local discrete valuation rings of a target prime divisor and its strict transform. Exceptional poles above codimension-two loci do not create target prime poles. What fails is an argument that every incidence boundary divisor must survive as a target boundary.

## Positive recovery exception

The complex exceptional description sharpens considerably on positive source points. Let $V\in\Pi_{\geq0}$ be represented by C and let $Y=\Phi_Z(V)$.

**Lemma.** If $C_8\ne0$, recovery (3) fails exactly when 4 is a coloop of V, equivalently $e_4\in V$. For every positive lift, including one with $C_8=0$, the condition $Z_4\in Y$ is equivalent to $e_4\in V$.

Use the established [interval rank-preservation identity](rank-three-interval.md#region-and-closed-source),

$$
\dim(Y\cap L_I)=\dim(V\cap\mathbb R^I)
=3-r(C_{I^c})
\tag{8}
$$

for the intervals $I=4567,1234$, and the singleton $I=\{4\}$. If the first target endpoint restriction has rank at most one, then $\dim(Y\cap L_{4567})\geq2$, so (8) gives $r(C_{1238})\leq1$. Since $C_8\ne0$, this is the line spanned by $C_8$. The other parent condition says that $C_{5678}$ spans at most a plane containing the same line. Thus all columns outside 4 span at most two dimensions. Rank three of C forces 4 to be a coloop. The reflected argument handles the other endpoint restriction.

If both endpoint restrictions have rank two but their kernel lines coincide, that common kernel gives a target vector supported only at coordinate 4 after deleting row 8. Therefore $Z_4\in Y$. The singleton case of (8) gives $e_4\in V$. Conversely, a source coloop 4 maps to a target containing $Z_4$, so recovery fails. This proves the lemma.

The hypothesis $C_8\ne0$ in the first assertion is essential: a loop-8 source can have an endpoint triple of rank one without having coloop 4. Such sources are nevertheless known invertible seven-row images. Accordingly, every positive source cell required at a recovery-exceptional target belongs to one of two already controlled classes: an original-loop cell, or a coloop-4 cell. A loop-free cell without coloop 4 has a uniquely recovered original T at every positive point.

## Seventeen first boundary pairs

On the dense base, order the six quotient rays as

$$
(P_1,P_2,H_4,S_1,S_2,Z_8),
\tag{5}
$$

where $P_1,P_2$ are the prefix indicators on $1$ and $12$, $H_4$ is the middle hinge, and $S_1,S_2$ are the suffix indicators on $67$ and $7$. Positive weights and base-dependent rescalings are understood. The nine tetrahedral facets of $C_{6,4}$ are indexed by omitted pairs of opposite parity.

All nine horizontal incidence divisors survive. In particular, omitting rays $1,2$ makes the *source* columns $123$ parallel, but does not force the target restriction rank to be one. After deleting row 8, target coordinates are $D_i=C_i-a_iC_8/a_8$, where a spans the external kernel. The exterior coefficient on this face is generically positive, and the endpoint restriction has rank two. The source fiber direction is the intersection of the line spanned by $C_{123}$ with the different plane spanned by $C_{5678}$, hence is zero. The reflected argument applies to omitting $4,5$. These two faces are therefore nine-dimensional birational images, as are the other seven.

| Omitted ray pair | Generic source condition | Closed boundary type |
| --- | --- | --- |
| $1,2$ | Parallel $123$ and $r(C_{5678})\leq2$ | Birational positroid descendant of (1) |
| $4,5$ | Parallel $567$ and $r(C_{1238})\leq2$ | Reflected birational descendant |
| $1,6$ | Parallel $12$ and loop 8 | Seven-row positroid image |
| $3,6$ | Middle hinge zero and loop 8 | Seven-row positroid image |
| $5,6$ | Parallel $67$ and loop 8 | Seven-row positroid image |
| $1,4$ | Parallel $12$ and $56$, with the two parent rank conditions | Established balanced U descendant |
| $2,5$ | Parallel $23$ and $67$, with the two parent rank conditions | Established balanced U descendant |
| $2,3$ | Parallel $23$ and $\Delta_{345}=0$ | Birational positroid descendant of (1) |
| $3,4$ | Parallel $56$ and $\Delta_{345}=0$ | Reflected birational descendant |

For example, the first new nonloop face has $r(C_{2345})\leq2$ because $C_2\parallel C_3$. The two new faces are exchanged by reflection $i\mapsto8-i$ on $1,\ldots,7$, fixing 4 and 8.

The [nine-face coefficient calculation](rank-three-h3-face.py) reproduces the birationality assertion exactly. It uses base slopes $(0,0,0,1,2,2,2)$, sums the four retained source rays, and computes the linear corank-one fiber equations from every nonbasis three-minor. All nine fiber dimensions are zero. Positive coefficients in the retained-ray cone put each representative in its generic source cell; the established fiber-rigidity theorem then makes this a cellwise assertion, not a numerical test on external data. This calculation specifically guards against confusing source endpoint rank one with target endpoint rank one after the exterior contribution is eliminated.

The base has nine facets. Eight survive as vertical first boundaries:

| Base facet | Height h | Closed boundary type |
| --- | ---: | --- |
| $T_2=0,T_3=0,T_5=0,T_6=0$ | 4 | Original source loop; seven-row positroid image |
| $T_1=0,T_7=0$ | 5 | Smaller full-height family |
| A merges with 4; 4 merges with B | 5 | Smaller full-height family |

The remaining cyclic A/B merger has h=5 but forces $e_4\in T$. All its images contain $Z_4$, so its nine-dimensional incidence region maps to dimension eight. It is a contracted divisor, not a first boundary. At $T_1=0$ or $T_7=0$, the rank-three source column can remain nonzero and becomes parallel to column 8; these must not be confused with original source loops.

The nine horizontal and eight vertical images are distinct. Their generic target points lie outside the recovery-exceptional locus, since they have dimension nine. Formula (3) distinguishes vertical from horizontal components and distinguishes different base facets. The horizontal components are distinct on each generic fiber. Strata of base codimension at least two have incidence dimension at most eight, and cannot create an additional first boundary. Thus the list of seventeen is complete.

## Closed family over every base face

For a base positroid closure $\mathcal B'\subset\mathcal B$ with h=5 generically, let $\Sigma_{\mathcal B'}$ be the positroid closure of the generic lifts in (2), with positive exterior coefficient. Over $C_8\ne0$, its entire closed source is exactly the full cone (2) over $\mathcal B'_{\geq0}$. This follows from the nonbasis equations: minors involving 8 are base two-minors, while an internal three-minor can vanish on a full-dimensional height cone only when the corresponding three T-columns have rank at most one. These rank conditions persist on the base closure. Points with exterior coefficient zero are obtained by adjoining an arbitrarily small positive coefficient, so the assertion also identifies the closed positive incidence lift.

For each of the 101 h=5 bases with minimal fiber dimension one, the image $X_{\mathcal B'}$ has dimension $r+4$, where $r=\dim\mathcal B'$. Its incidence map from the projective four-space bundle is birational. To see the degree assertion, for fixed Y identify $\operatorname{Gr}(2,Y)$ with a linearly Plücker-embedded $\mathbb P^2$. The base positroid nonbasis equations restrict to linear equations on that plane. Every complex recovery fiber is consequently a projective linear space; a generic zero-dimensional fiber is one reduced point.

Moreover, $X_{\mathcal B'}$ is normal with rational singularities. Set the exterior coefficient to zero. The five height rays are independent and span the full five-dimensional quotient on the seven independent external rows, so this loop-8 section has full image dimension $r+4$. Its generic source is a positroid cell and its closure maps isomorphically through the seven-row external map. Hence its complex image equals $X_{\mathcal B'}$. Its positive simplex occupies only part of the full cyclic-polytope region; the argument proves ambient normality, not equality of those two regions.

The exceptional full-support cyclic base is omitted from this family induction, because its image dimension is $r+3$ instead. Smaller cyclic bases with endpoint loops need not be omitted: additional base equations can restore unique recovery. This is exactly why the 259-cell fiber classification is retained, rather than substituting the simple generic formula (3) at every descendant.

All h-at-most-four minimal lift cells are birational by the certificate. A noncontracted horizontal tetrahedral source face is also birational. These supply the remaining first-boundary cases at each smaller full-height base. Contracted horizontal faces and the sole extra base contraction are discarded precisely when their image dimension is below that of a first boundary.

## Source form and finite recursion

The [unit source-form derivation](h3-base-cone.md#unit-source-factor) proves

$$
\Omega_\Pi=\Omega_{\mathcal B_{\geq0}}\wedge\Omega_{\Delta^5},
\tag{6}
$$

with coefficient one. Four endpoint positroid residues derive this from the standard $\operatorname{Gr}(3,8)$ form. The same factorization is inherited along every h=5 base-facet chain by the unit source residue and the nondegenerate rescaled simplex limit. On the dense incidence chart the rational candidate is

$$
\eta_{\mathcal B'}=\Omega_{\mathcal B'_{\geq0}}\wedge
\Omega_{C_{6,4}(Q(T))}.
\tag{7}
$$

The adjugate valuation argument of [the fiber-one gluing proof](fiber-one-gluing.md#a-vertical-regularity-lemma) excludes nonboundary vertical poles and gives coefficient-one limiting fiber forms. Proper birational incidence, rather than smallness, transfers the divisorial audit to $X_{\mathcal B'}$. Horizontal target residues come from noncontracted coefficient faces of (6); h=4 vertical faces have the unit simplex limit; h=5 surviving vertical faces have the smaller form (7). This is the same finite base descent with the contractions specified above.

The source normalization at an h=4 vertical face does not require two exterior loop tiles. At its generic target divisor the normal target is smooth, and the generic parent complex affine fiber remains a line: a jump to dimension two over a divisor would give a proper closed subset of the irreducible graph with its full dimension. The affine coefficient system therefore gives a smooth local line-bundle source chart. The minimal positive source face has codimension two and belongs to exactly two source positroid facets. The unit iterated positroid residue makes these two divisors transverse. Neither facet can be vertical over this base facet, since its full positive height preimage has dimension $r+3$, two below the parent source dimension $r+5$. Their local equations have nonzero, opposite derivatives along the fiber: a zero derivative would leave a positive half-interval in the closed fiber, while equal signs would also leave a half-interval, contradicting the singleton positive fiber supplied by the independent five-ray limit and generic base recovery. They are therefore the two opposite-parity coefficient facets at that collapsed circuit interval. Exactly one of either odd/even triangulation's three source sections contains this source face. Its transported residue is the unit source-face form by the pole-center theorem; the other sections cannot contribute a pole with the same full-dimensional positive boundary region. This supplies the h=4 unit residue without importing the special H1 middle-versus-two-loops argument.

H3's three selected fiber tiles are the source sections with parallel $23$, parallel $56$, and loop 8, obtained by omitting rays $2,4,6$. They cover the entire closed target region: they triangulate every dense cyclic-polytope fiber, and compactness extends the coverage to its regular closure. Their source closures do **not** contain every birational source descendant of (1). The exact [H source catalog](rank-three-h-catalog.md) lists 530 loop-free birational descendants, of which only 381 belong to the two nonloop selected sections. Source membership cannot be inferred merely from the target cover.

The positive recovery lemma proves the narrower coverage statement actually needed for the recursion. Let S be a birational source face supplying a noncontracted horizontal tetrahedral boundary or an h=4 vertical boundary in any smaller active full-height family.

* If S has an original loop, its entire closed pair and every descendant are known seven-row positroid images.
* If S has coloop 4, all its descendants retain that coloop. The retained catalog identifies their normal image models with established coloop or disconnected families. The source-to-image theorem gives their full closed positive geometries.
* Otherwise S is loop-free and has no coloop 4. The lemma gives unique recovery of T in the **original** H3 parent, not only in the smaller current family. The original closed source has the full cone $K(T)$. At an h=4 boundary its five coefficient rays are independent. At a horizontal tetrahedral boundary, the two omitted circuit positions have opposite signs, so a positive coefficient representative cannot move along the circuit. In either case the entire original closed positive fiber is a singleton.

In the third case, the original three-section target cover must use that same unique positive source lift. Hence the positive cell of S is covered by its intersections with the three closed source sections. Each is a positroid intersection, and S is irreducible with Zariski-dense positive cell. A finite union of proper closed subsets cannot contain that cell, so at least one original section contains the entire source closure S. Every required birational descendant of S is then a descendant of that section. All such image normality cases are complete in the [H catalog](rank-three-h-catalog.md), and the source-to-image theorem proves their full positive geometries.

This trichotomy is exhaustive. It distinguishes an actual boundary need from an arbitrary birational source descendant. In particular, the connected loop-free non-coloop model 7597 is outside the selected source sections, so it cannot be one of the additional birational boundary faces required by this recursion. Its separate normality computation is not a premise of the H3 theorem. The argument does not declare its image empty, nor does it discard a boundary by convention.

## Closed H3 theorem

**Theorem.** For every positive $8\times7$ external matrix Z, the entire closed H3 pair

$$
\left(D_{1234}\cap D_{4567},\ \Phi_Z(\Pi_{\geq0})\right)
$$

is a positive geometry. Its canonical ten-form is (7) on the dense height chart, with the parent-induced orientation.

Every birational boundary needed in the base descent is now a full positive geometry by the preceding coverage proof. Every surviving h=5 vertical boundary is a smaller full-height family; its ambient is normal by the loop-8 argument, and the 259-cell certificate supplies its full closed cone and recovery dimension. The [endpoint-height gluing criterion](endpoint-height-gluing.md) therefore applies by induction on the base dimension, starting with an ordinary polytope. Its single-endpoint residue lemma supplies the h=4 unit normalization without requiring two exterior loop sections.

The unit form (6), the valuation and limiting-simplex argument, and the classified incidence contractions give the prescribed residues on exactly the noncontracted first boundaries. Uniqueness follows because each $X_{\mathcal B'}$ is the image of an invertible loop-8 positroid model and has no regular top forms. The source-cell interior theorem supplies the actual smooth oriented interior and regular closure throughout. The resulting recursive residues terminate at oriented points with values $\pm1$. This proves the theorem, subject to the stated independent-review status.
