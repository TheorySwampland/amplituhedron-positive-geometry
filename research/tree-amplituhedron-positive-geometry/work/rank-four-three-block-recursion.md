# Closed recursion with one three-label support

The rank-four three-witness theorem extends to three disjoint cyclic supports of sizes at most three, provided at most one support has size three. For every positive \(9\times8\) external matrix, the entire closed image is a positive geometry. The largest new case has support sizes \((3,2,2)\) and dimension eight.

The six-ray height fiber is unchanged. The new internal base face forces an original loop and has a unit five-ray simplex residue. The new nonloop tetrahedra close through direct laminar, dual laminar, and one auxiliary-positroid shadow model. No source catalog or numerical normality test is used.

Status: complete current derivation, 2026-11-15; independent review pending, including the direct and dual laminar inputs. The larger rank-four height families remain open.

## Statement

Let \(Z:\mathbb R^9\to E=\mathbb R^8\) have all ordered eight-minors positive. Choose pairwise disjoint cyclic intervals \(I_1,I_2,I_3\), with

\[
1\leq |I_q|\leq3,\qquad
\#\{q:|I_q|=3\}\leq1.
\]

Set

\[
b=\sum_{q=1}^3(|I_q|-1)\leq4,\qquad
L_q=\operatorname{span}Z_{I_q},
\]

\[
\Sigma=\{V\in\operatorname{Gr}(4,9):V\cap E_{I_q}\ne0\text{ for every }q\},
\qquad
X=\{Y\in\operatorname{Gr}(4,E):Y\cap L_q\ne0\text{ for every }q\}.
\tag{1}
\]

Then

\[
Q=\Sigma_{\geq0}Z=\mathcal A_{9,4,4}(Z)\cap X
\tag{2}
\]

and \((X,Q)\) is a positive geometry of dimension \(b+4\). On its dense incidence chart its canonical form is

\[
\Omega_Q=
\left(\bigwedge_{q=1}^3\Omega_{\Delta^{|I_q|-1}}(a_q)\right)
\wedge\Omega_{C_{6,4}(Q(a))}.
\tag{3}
\]

A singleton contributes the constant zero-form one. Cyclic rotation uses the simultaneous rank-four source and eight-dimensional external twist, both of sign \(-1\). Choose a cut outside the supports and order them \(I_1<I_2<I_3\).

When all supports have size at most two, this is [the completed small-support theorem](rank-four-height-recursion.md). The proof below concerns the extension by one triple.

## Incidence and closure

At most seven external rows occur in the three supports, so their spans form a direct sum. The witness base is

\[
B=\prod_{q=1}^3\mathbb P(L_q),
\]

of dimension \(b\). Its rank-three tautological sum \(\mathcal T\) gives a smooth rational incidence resolution

\[
\mathbb P_B(E/\mathcal T)\longrightarrow X
\tag{4}
\]

with fiber \(\mathbb P^4\). The generic supported lines are unique.

An incidence rank can increase only in one support. A double intersection with the triple contributes a two-plane in its three-space, of dimension two, and the two other witness lines. The corresponding target locus has dimension at most \(b\), hence codimension at least four in \(X\). A double intersection with a pair has dimension at most \(b-1\). No two supports can both have double intersections in a four-plane, since the third witness is independent of their sum. The resolution therefore has no exceptional divisor over a target divisor.

The source has the analogous \(\mathbb P^5\)-bundle witness model and dimension \(b+5\). Its cyclic interval rank constraints define one irreducible positroid variety; irreducibility follows from independent witness lines. In an adapted basis of \(E\), the same argument makes \(X\) a positroid variety. Thus \(X\) is normal, rational, and rationally singular, and

\[
H^0(X,\omega_X)=0.
\tag{5}
\]

Exact interval-rank preservation proves (2). The nonnegative source is the closure of its dense positroid cell, so its compact image is exactly the closed region used here.

## Scalar height cone

Choose nonnegative witness vectors \(a_q\) and write a source plane as

\[
V=\operatorname{span}(a_1,a_2,a_3,h).
\]

Let \(\epsilon_q=(-1)^{q+1}\). The complete within-block inequalities are

\[
\epsilon_q(a_i h_j-a_j h_i)\geq0
\qquad(i<j\text{ in }I_q).
\tag{6}
\]

An exterior label \(e\) after \(g\) supports satisfies

\[
(-1)^{g+1}h_e\geq0.
\tag{7}
\]

These conditions are necessary and sufficient. A nonzero four-minor uses either one column from every support and an exterior column, or two columns from one support and one from each other support. Its determinant is a nonnegative witness factor times exactly one expression in (6) or (7).

For an odd-numbered group, the normalized heights \(h_i/a_i\) increase, giving weighted suffix rays. For an even group they decrease, giving weighted prefix rays. Each exterior label supplies the signed coordinate ray in (7). The number of rays on the open base is always

\[
\sum_q(|I_q|-1)+9-\sum_q|I_q|=6.
\tag{8}
\]

These six classes form a basis of \(\mathbb R^9/\operatorname{span}(a_1,a_2,a_3)\).

### Endpoint face

For a block with positive support interval \([l,r]\), use the following exact face basis:

* Before \(l\), use \(-\epsilon_q e_i\).
* Between successive positive positions, use the weighted increasing suffixes if \(\epsilon_q=1\), or decreasing prefixes if \(\epsilon_q=-1\).
* After \(r\), use \(+\epsilon_q e_i\).

The exterior sign rule remains (7). Endpoint zeros therefore preserve six rays. Shrinking a triple at either endpoint leaves a pair and makes the deleted endpoint a free signed exterior label. Shrinking a pair leaves a singleton. These are entire closed child families of (1).

### Internal face

Suppose the triple is \(\{i,i+1,i+2\}\) and

\[
a_{i+1}=0,\qquad a_i a_{i+2}>0.
\]

The two inequalities in (6) on neighboring pairs force

\[
h_{i+1}=0.
\tag{9}
\]

Thus the original column \(C_{i+1}\) is a loop. Only one block hinge remains, and the total height cone has five rays. The eight retained external rows are independent, so its quotient map is an invertible \(5\times5\) map. The fiber is a four-simplex.

This boundary means the compact image of the source positroid with the loop \(C_{i+1}=0\). That loop is retained at both endpoints of the base edge. The larger raw nine-label cone at a later vertex is not substituted for this closed face.

### Exact limiting argument

All admissible closed height data are limits of strict data. In each block choose strictly positive weights and strictly ordered normalized height ratios converging to the prescribed entries. At a zero before or after the positive support, use a ratio tending to the appropriate signed infinity and a weight tending to zero so their product converges to its prescribed nonzero height. At an internal zero, (9) requires zero height, obtained by a bounded interpolating ratio times a small weight. Add small positive exterior coefficients.

This gives rank-four nonnegative matrices converging entrywise, with strict inequalities on the open base. On a selected internal-loop face, keep its loop identically zero and apply the same construction on the eight retained labels. Hence the argument proves both the full closed family and its inherited-loop convention.

## Quotient positivity and degeneration

Let

\[
\lambda_i=(-1)^{i-1}\Delta_{[9]\setminus i}(Z)
\]

span the external kernel. In an open block chart, the coefficient on an adjacent-gap ray is

\[
\epsilon_q\left(\lambda_{i+1}/a_{i+1}-\lambda_i/a_i\right).
\tag{10}
\]

Before or after the support, its replacement coordinate-ray coefficient is respectively \(-\epsilon_q\lambda_i\) or \(+\epsilon_q\lambda_i\). Exterior coefficients are \((-1)^{g+1}\lambda_e\).

In chronological ray order these signs alternate as \((-1)^j\), \(1\leq j\leq6\). The adapted source basis has positive determinant, as in the small-support calculation. Cofactor expansion therefore proves strict positivity of all ordered five-minors of the six quotient rays, including endpoint faces.

At the internal triple face, two adjacent rays coalesce. For an increasing triple they are

\[
a_{i+1}e_{i+1}+a_{i+2}e_{i+2},
\qquad
a_{i+2}e_{i+2},
\]

and the decreasing-prefix case is analogous. The five distinct limiting rays are independent, because the deleted-label external matrix is invertible. The collision is transverse: maximal minors containing both colliding rays vanish to first order in \(a_{i+1}\), while the two maximal minors omitting one collider remain nonzero.

## First boundary

With one triple and \(p\in\{0,1,2\}\) other paired supports, the base has \(3+2p\) coordinate facets. Two triple facets and all paired-support facets are endpoint families. The remaining triple facet is the internal-loop image just described.

There are also nine horizontal tetrahedral facets of \(C_{6,4}\). Each omits two ray positions of opposite parity and is the compact image of the corresponding fixed two-coefficient-zero source face.

These exhaust the first boundary. Over a base stratum of codimension at least two the incidence dimension is at most \(b+2\), below first-boundary dimension \(b+3\). The higher-incidence image has dimension at most \(b\). On unique incidence, zero base coordinates and fiber facets have ordinary outside perturbations. At higher incidence, a mixed-sign supported line and a generic perturbation fixing the other witnesses supply nearby exterior points. Thus these exceptional strata neither create another first divisor nor another interior chamber.

All first divisors are noncontracted and generically have unique witness recovery. Distinct horizontal divisors remain distinct in the generic polytope fiber; vertical divisors project to different base facets.

## Horizontal source classification

If an omitted coefficient is exterior, its original column is a loop. The closed source image then uses at most eight independent external rows and is an invertible positroid image, with complete positive-geometry recursion.

It remains to omit two hinge coefficients. There are three types.

### Two separate pair hinges

Both two-label supports become rank-one column blocks. The source splits as

\[
V=U_P\oplus U_Q\oplus W_R,
\qquad \dim U_P=\dim U_Q=1,\quad \dim W_R=2,\quad |R|=5.
\tag{11}
\]

The triple lies in \(R\), and the other two \(R\)-labels form one parallel class. Thus the rank-two factor has at most four parallel classes.

Every source descendant retains the component ranks \(1,1,2\). Within the rank-two component it can only introduce loops or merge parallel classes. Consequently every descendant has a laminar rank presentation: the three disjoint component supports, with parallel-class children inside the rank-two support, and loop singletons. The [direct laminar theorem](laminar-shadow-normality.md) proves normality of every image. Generic birationality follows from the four independent retained height rays and unique supported-line recovery. The uniform source-to-image induction therefore proves the entire closed tetrahedral image is a positive geometry, with unit source residues.

The extra fourth parallel class introduces moduli, but it does not obstruct the laminar presentation. No torus-orbit assertion is needed in this case.

### Both hinges of the triple

The whole triple \(T\) becomes a rank-one component:

\[
V=U_T\oplus M_R,\qquad |T|=3,\quad |R|=6,\quad \dim M_R=3.
\tag{12}
\]

Let the other supported blocks be \(B,C\), of sizes \(s,t\in\{1,2\}\). The annihilator \(N=M_R^\perp\subset\mathbb C^R\) has rank three and satisfies

\[
r_N(B)\leq s-1,\qquad r_N(C)\leq t-1.
\tag{13}
\]

A singleton support becomes a dual loop; a pair becomes a parallel class. The other labels are singleton classes. There are always exactly four nonzero classes in the dense dual matroid, and its simplified core is \(U_{3,4}\). The dual of the \(T\)-factor is \(\operatorname{Gr}(2,3)\).

This is a product of projectively unique torus-orbit closures. A nonnegative positroid cell inside it has fixed Plücker support, hence lies in the corresponding single toric orbit; its closure is the associated matroid-polytope face. These faces have a uniform laminar description. For the four-class rank-three factor, the inequalities are nonnegative coordinates, class sums at most one, and total sum three. A face deletes coordinates and saturates some class sums. Each saturated class becomes a rank-one direct summand; the residual factor is again a truncation of a partition matroid, of corank one in its remaining classes. If only enough classes to attain the rank survive, all become rank-one summands. The \(\operatorname{Gr}(2,3)\) factor has the same description without parallel duplication.

Hence every dual source descendant has a laminar presentation. The [dual laminar image theorem](dual-laminar-image.md) proves normality of every original descendant image. The generic four-ray map is birational. The uniform source-to-image induction again proves full positive geometry for this closed tetrahedral pair.

### One triple hinge and one pair hinge

The omitted pair \(P\) is a rank-one direct summand. The triple is split into a parallel pair \(F\) and its remaining singleton \(b\).

If the third supported interval is a singleton, that label is a fixed coloop. The remaining rank-two factor has the parallel classes \(F\), the exterior labels, and \(b\). All descendants are directly laminar, so the preceding argument applies.

Only support sizes \((3,2,2)\) produce a new model. Write the other pair as \(\{c,d\}\), and let \(D\) be the two exterior labels. The seven-label rank-three factor has constraints

\[
r(F)\leq1,\quad r(D)\leq1,\quad
r(F\cup\{b\}\cup D)\leq2,\quad
r(\{c,d\}\cup D)\leq2.
\tag{14}
\]

Its generic configuration consists of two three-point lines through the central class \(D\). The other classes are \(F,b,c,d\). This source is neither directly nor dually laminar, so it requires a separate argument.

The [mixed tetrahedron theorem](rank-four-mixed-tetrahedron.md) supplies that argument. Its universal five-plane shadow is a positroid component in the auxiliary block order

\[
D,\ P,\ F,\ b,\ c,\ d.
\]

On the open ranks \(r_W(P)=2,r_W(R)=4\), the source witness is uniquely

\[
V=(W\cap E_P)\oplus(W\cap E_R),
\]

and the residual rank formula is \(r((W\cap E_R)|J)=r_W(P\cup J)-2\). The five translated rank conditions are cyclic interval conditions in the displayed order. Their exact open locus identifies the irreducible shadow component; normality and rational singularities then descend to every full-support kernel image.

Every proper loop-free degeneration of the residual five-direction configuration merges directions within one of its two triangles. It then splits into components of rank at most two, giving a directly laminar presentation. Loop descendants are invertible eight-row images. Thus the normality theorem covers the root and the entire recursive descendant scope, and the mixed tetrahedral pair is a full positive geometry.

This is a complete structural treatment of the new model, not a normality assumption on an unlisted descendant.

## Unit source normalization

The source form is

\[
\Omega_\Sigma=\Omega_{B_{\geq0}}\wedge\Omega_{\Delta^5}
\tag{15}
\]

with coefficient one. Paired supports use the adjacent bridges from the small-support theorem. For an increasing triple, start with its first label as a coloop and perform

\[
C_2\leftarrow C_2+xC_1,\qquad
C_3\leftarrow C_3+yC_2.
\]

The supported weights are \((1,x,xy)\), and the two positive height increments are the original height parameters divided by \(x\) and \(xy\). For a decreasing triple, start at its last label and reverse the bridges; the weights are \((xy,y,1)\).

The two bridge factors \(d\log x\wedge d\log y\) are the unit triangle canonical form. Base-dependent rescalings of height coordinates disappear after wedging the complete base form. Together with the rank-one simplex seed, this proves (15).

A horizontal tetrahedron is obtained by two coefficient residues of (15). Its four remaining quotient rays are independent, so the resulting form is the birational image of the canonical source-face form with coefficient one. The preceding classification proves that each such closed image pair has the full recursive positive geometry needed to identify this residue.

## Internal-loop residue

The fiber form has a unit limit at the middle-zero triple face. Triangulate the positive six-ray four-polytope into three four-simplices by omitting alternating vertices. The colliding rays are adjacent, so exactly one simplex omits one of them. That simplex tends to the five-ray limiting simplex.

Each other simplex contains both colliding rays. Its determinant numerator vanishes to order four in the middle base coordinate, while precisely three of its facet brackets contain both colliders and vanish to first order. Thus its form tends to zero to at least first order at a generic height point. Therefore

\[
\lim_{a_{i+1}\to0}\Omega_{C_{6,4}}=\Omega_{\Delta^4}
\tag{16}
\]

with multiplicity one.

The base logarithmic residue of (3) is consequently

\[
\pm\Omega_{\text{base edge}}\wedge\Omega_{\Delta^4}.
\tag{17}
\]

This is exactly the canonical form of the closed loop-positroid image. After deleting the loop, the external matrix is an isomorphism on eight coordinates. The same adjacent-bridge source calculation, now with five height coefficients, gives its source canonical form as the unit product in (17). Its full recursion retains the inherited loop at the base-edge endpoints.

No unrestricted raw-incidence replacement is used at those corners.

## Pole support

Away from the coordinate base divisors, the quotient six-row matrix has rank five. A four-ray subset is dependent only when both coordinates of the omitted pair vanish in its unique kernel.

Exterior kernel coordinates are nonzero constants. A pair hinge contributes one adjacent difference. For the triple, the two numerator equations are

\[
\lambda_{i+1}a_i-\lambda_i a_{i+1}=0,\qquad
\lambda_{i+2}a_{i+1}-\lambda_{i+1}a_{i+2}=0.
\tag{18}
\]

They are independent on the base torus. Equations in distinct support factors are independent as well. Thus two kernel coordinates can vanish only in base codimension at least two. No noncoordinate base divisor makes four rays dependent, so no simplex denominator acquires an additional vertical factor. A vanishing five-ray determinant belongs to a numerator.

At an endpoint base divisor the rescaled six-ray configuration stays strictly positive, giving an ordinary child form limit. At the middle divisor the regular limit is (16). Therefore the only vertical poles are the simple base-facet poles, with the unit residues already identified. The only horizontal poles are the nine polytope facets. Smallness of (4) prevents an additional target divisor from an incidence exception.

## Completion

Induct on the number of paired supports accompanying the triple. A triple endpoint gives the already proved small-support theorem. An endpoint of another pair gives a smaller member of the present theorem. The middle triple boundary is an invertible loop-positroid image. All horizontal boundaries are complete positive geometries by the three source classifications above.

Formula (3) has exactly these simple poles and their canonical residues. It is nonzero by an endpoint residue. Equation (5) gives uniqueness. Compactness, regular closure, and the smooth oriented interior follow from the exact scalar-cone description and the incidence analysis.

This proves the whole closed pair for every support pattern allowed in the statement, including \((3,2,2)\). The theorem retains all inherited loop restrictions and all lower boundary pieces through its recursion.

The next enlargement, with two longer supported blocks, can produce nonloop tetrahedra beyond the rank-two and five-direction models used here. The present proof makes no claim that those additional source types are laminar or covered by this argument.
