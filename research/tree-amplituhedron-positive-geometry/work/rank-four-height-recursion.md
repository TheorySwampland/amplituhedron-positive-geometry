# A closed three-witness height recursion

For every positive \(9\times8\) external matrix, the rank-four image with a supported line in each of three disjoint cyclic intervals of size one or two is a positive geometry. Its dimension is \(p+4\), where \(p\leq3\) counts the two-label intervals. The compact incidence model has a product of \(p\) closed segments as base and a strictly positive \(C_{6,4}\) fiber at every base point. Its complete recursion closes through endpoint members of the same family, invertible loop images, and a laminar class of birational product images.

Status: complete current derivation, 2026-11-15; independent review pending, including the new laminar normality input. This proves a useful closed family inside the new rank-four height branch. It does not prove the four thirteen-dimensional endpoint families or all seven consecutive horizontal families of [rank-four-consecutive.md](rank-four-consecutive.md).

## Theorem

Let \(Z:\mathbb R^9\to E=\mathbb R^8\) have all ordered eight-minors positive. Choose three pairwise disjoint cyclic intervals \(I_1,I_2,I_3\subset[9]\), each with size one or two. Set

\[
p=\#\{q:|I_q|=2\},\qquad
L_q=\operatorname{span}Z_{I_q},
\]

\[
\Sigma=\{V\in\operatorname{Gr}(4,9):V\cap E_{I_q}\ne0\text{ for }q=1,2,3\},
\qquad
X=\{Y\in\operatorname{Gr}(4,E):Y\cap L_q\ne0\text{ for }q=1,2,3\}.
\tag{1}
\]

Then

\[
Q=\Sigma_{\geq0}Z=\mathcal A_{9,4,4}(Z)\cap X
\tag{2}
\]

and \((X,Q)\) is a positive geometry for every such \(Z\). Its dimension is \(p+4\). On its dense incidence chart, its canonical form is

\[
\Omega_Q=
\left(\bigwedge_{|I_q|=2}\Omega_{\Delta^1}(a_q)\right)
\wedge\Omega_{C_{6,4}(Q(a))}.
\tag{3}
\]

It has exactly \(2p\) vertical and nine horizontal first boundary pairs, all with their complete unit oriented residue recursion.

A cyclic cut can be chosen outside the three supports. Apply the usual simultaneous twisted cyclic rotation to the source and external matrix, so that

\[
I_1<I_2<I_3
\]

are ordinary intervals. At rank four both cyclic twists have sign \(-1\). All positivity statements below use this oriented ordering; a wrapping pair is not assigned two positive coefficients in the untwisted original coordinates.

Equality (2) follows from exact interval-rank preservation, since all three supports have size at most two.

## Complex incidence

The selected external rows, at most six of them, are independent. Thus the three spaces \(L_q\) form a direct sum. Their witness-line base is

\[
B=\prod_{q=1}^3\mathbb P(L_q)\cong(\mathbb P^1)^p.
\]

Its rank-three tautological sum \(\mathcal T\) has no indeterminacy. The incidence model

\[
\widetilde X=\mathbb P_B(E/\mathcal T)\longrightarrow X
\tag{4}
\]

is a smooth \(\mathbb P^4\)-bundle, hence rational, of dimension \(p+4\). The map is birational: generically each intersection \(Y\cap L_q\) is its unique witness line.

If one two-label support acquires intersection dimension two, then

\[
Y=L_q\oplus\ell_{q'}\oplus\ell_{q''}.
\]

This locus has dimension at most \(p-1\). Two supports cannot acquire dimension two simultaneously, since the third witness is independent of their direct sum and would force dimension at least five. The exceptional image therefore has codimension at least five in \(X\); its preimage in (4) has codimension at least four. In particular every target prime divisor has a unique generic incidence lift.

The source has the analogous \(\mathbb P^5\)-bundle witness model and dimension \(p+5\). It is an irreducible positroid variety: the constraints are cyclic interval rank conditions on the complements, and the independent-witness incidence proves irreducibility of their intersection. The same argument, in an adapted basis of \(E\), makes \(X\) a positroid variety. Therefore \(X\) is normal with rational singularities. Its rational resolution implies

\[
H^0(X,\omega_X)=0.
\tag{5}
\]

This supplies the uniqueness input for the final recursion.

## Exact closed height cone

Let \(a_q\) be a nonnegative witness vector on \(I_q\), normalized so its coefficients sum to one. For a singleton take its unit coordinate vector. For a pair \(I_q=\{L,R\}\), \(L<R\), put

\[
\epsilon_q=(-1)^{q+1},\qquad
F_q=\epsilon_q(-a_R e_L+a_L e_R).
\tag{6}
\]

For an exterior label \(i\notin I_1\cup I_2\cup I_3\), let \(g(i)\) be the number of supports preceding it and put

\[
F_i=(-1)^{g(i)+1}e_i.
\tag{7}
\]

There are exactly six height rays: one for every pair and one for every exterior label. Order them along the source labels, placing a paired ray at its support's second label. Their classes are a basis of

\[
\mathbb R^9/\operatorname{span}(a_1,a_2,a_3).
\]

The endpoint-safe choice (6) stays nonzero modulo its witness line at both endpoints.

Write \(V\) as the row span of \(a_1,a_2,a_3,h\), with \(h\) considered modulo the first three rows. Every potentially nonzero ordered four-minor is of one of two kinds:

* One column from each support and an exterior column \(i\). Its sign condition is \((-1)^{g(i)+1}h_i\geq0\), times the nonnegative witness coefficients.
* Both columns of a paired support \(I_q\), and one column from each other support. Its sign condition is
  \[
  \epsilon_q(a_Lh_R-a_Rh_L)\geq0.
  \tag{8}
  \]

These inequalities isolate every height coefficient. Thus, including all base endpoints,

\[
V\geq0
\quad\Longleftrightarrow\quad
h\equiv\sum_{j=1}^6 \kappa_jF_j,\qquad \kappa_j\geq0.
\tag{9}
\]

For a pair, its coefficient is explicitly

\[
\kappa_q=
\frac{\epsilon_q(a_Lh_R-a_Rh_L)}{a_L^2+a_R^2}.
\tag{10}
\]

The denominator is positive on the whole closed segment. No minimal-incidence assumption is needed in (9) for a chosen nonnegative witness triple.

Consequently

\[
[0,1]^p\times\Delta^5
\longrightarrow\Sigma_{\geq0},\qquad
(a,\kappa)\longmapsto
\operatorname{span}\left(a_1,a_2,a_3,\sum_j\kappa_jF_j\right)
\tag{11}
\]

is continuous and everywhere rank four. It is surjective. A unique supported line on an adjacent pair has coefficients of a common weak sign by expansion of nonnegative source minors. If the whole pair plane lies in \(V\), any nonnegative line in it can be chosen. The minor calculation then gives (9).

The interior of (11) is the dense positroid cell. Its compact image is therefore the entire closed positive source. This is an exact closed cone model, not only a chart on a dense positive set.

## Positive quotient at every endpoint

Choose the external kernel vector

\[
\lambda_i=(-1)^{i-1}\Delta_{[9]\setminus i}(Z).
\tag{12}
\]

The coefficient of \(\lambda\), modulo the witnesses, on a paired ray is

\[
c_q=
\frac{\epsilon_q(a_L\lambda_R-a_R\lambda_L)}
{a_L^2+a_R^2},
\tag{13}
\]

and on an exterior ray it is \(c_i=(-1)^{g(i)+1}\lambda_i\). Since \(\lambda_L,\lambda_R\) have opposite signs, every coefficient in (13) remains nonzero at both endpoints.

In the ordered list of six rays, these signs are

\[
\operatorname{sgn}(c_j)=(-1)^j,\qquad 1\leq j\leq6.
\tag{14}
\]

Indeed, an exterior label \(i\) is at ray position \(i-g(i)\), with the same parity as \(i+g(i)\). A pair beginning at \(L\) in group \(q\) is at position \(L-q+1\), with the same parity as \(L+q+1\), the sign exponent in (13).

The adapted source basis

\[
S=(a_1,a_2,a_3,F_1,\ldots,F_6)
\]

has determinant \(\prod_{|I_q|=2}(a_L^2+a_R^2)>0\). To verify the sign, reorder it into label order. Each paired-ray inversion sign combines with its local determinant sign \(\epsilon_q\) to give an even exponent; the exterior-ray sign in (7) cancels its inversion sign in the same way.

Cofactor expansion now gives the ordered quotient five-minor omitting \(F_jZ\):

\[
M_{\widehat j}=(-1)^j\det(S)c_j>0.
\tag{15}
\]

Thus the six rows \(F_jZ\) modulo \(TZ\) form a strictly positive \(6\times5\) configuration at every point of the closed base. Every closed incidence fiber is precisely \(C_{6,4}\).

The real formula (6) is used for the closed geometry. For complex pole calculations, ordinary prefix or suffix gauges are preferable; the auxiliary complex zeros of \(a_L^2+a_R^2\) are not claimed to be singularities of the family.

## Interior and first boundary

The positive image \(Q\) is compact and is the closure of the product-chart interior. On unique incidence its interior is exactly

\[
a_q\in(0,1)\quad\text{for every pair},\qquad
[hZ]\in C_{6,4}^{\circ}.
\]

Base endpoints and fiber facets have ordinary nearby outside perturbations. A higher-incidence point contains an entire pair plane. Choose a mixed-sign line in that plane and perturb the remaining part of \(Y\), retaining the other two supported lines, so that its intersection with this pair plane becomes precisely the mixed-sign line. These arbitrarily close points belong to \(X\) but cannot belong to \(Q\). Hence higher incidence creates no extra interior.

There are \(2p\) vertical first pairs, obtained by replacing one pair support by one of its singleton endpoints. Formula (6) turns the other endpoint label into exactly the signed exterior ray prescribed by (7). The complete closed vertical family is therefore another member of (1), with \(p\) reduced by one.

There are nine horizontal first pairs, the tetrahedral facets of \(C_{6,4}\). A facet omits two ray indices of opposite parity. Its positive piece is the compact image of the fixed source face obtained by setting those two coefficients to zero.

No other first boundary occurs. A base stratum of codimension at least two has incidence dimension at most \(p+2\), below first-boundary dimension \(p+3\). The exceptional image has dimension at most \(p-1\). Generic horizontal and vertical divisors are distinct because the supported lines are uniquely recovered. All nine fiber facets remain noncontracted.

A closed horizontal face retains its original loop or parallel equations under every later base degeneration. It is not enlarged by allowing a formerly omitted hinge coefficient to become a new free exterior coefficient at an endpoint.

## Closed horizontal pair

### An omitted exterior ray

If either omitted coefficient belongs to an exterior label \(i\), then the original column \(C_i\) is a loop on the entire closed source face. At most eight source labels survive. Since every eight external rows are independent, the projection is an algebraic isomorphism on the supporting coordinate space. The full closed image pair is an established positroid positive geometry, with its complete recursion.

### Two omitted pair hinges

The remaining possibility omits hinges of two paired supports \(A,B\). There are at most two such tetrahedra, since there are at most three pair hinges and a facet must omit opposite parities.

Vanishing of these hinges makes the two columns in each of \(A,B\) parallel. Put \(R=[9]\setminus(A\cup B)\), so \(|R|=5\), and let \(C\) denote the third support. Subtract the \(A\)- and \(B\)-components of the height row to obtain

\[
V=U_A\oplus U_B\oplus W_R,\qquad
\dim U_A=\dim U_B=1,\quad \dim W_R=2.
\tag{16}
\]

Set \(D=R\setminus C\). The entire source face is the positroid

\[
\Pi_F=\{r(A)\leq1,\ r(B)\leq1,\ r(R)\leq2,\ r(D)\leq1\}.
\tag{17}
\]

If \(C\) is a singleton, it is a coloop in \(W_R\), and the other four columns form one parallel class. If \(C\) is a pair, the other three columns are parallel and the two \(C\)-columns give at most two more parallel classes.

The source map is injective on the entire closed positive pair. Normalize two lifts of the same target so their matrices differ by \(v\lambda\). On an adjacent rank-one pair \(A\), write \(C_A=(x a,y a)\), \(x,y\geq0\), \((x,y)\ne(0,0)\). Preserving rank one gives

\[
(x\lambda_{a_2}-y\lambda_{a_1})\,a\wedge v=0.
\]

The scalar is nonzero because the two kernel entries have opposite signs, including at a zero endpoint coefficient. Hence \(v\in\mathbb Ca\). The independent pair \(B\) gives \(v\in\mathbb Cb\), so \(v=0\). This also proves generic complex birationality, and applies to every positive descendant.

Every positroid descendant of (17) has an exact laminar rank presentation. The bounds force

\[
4=r([9])\leq r(A)+r(B)+r(R)\leq1+1+2=4,
\]

so the direct sum persists. The rank-two factor can only acquire loops or merge its at most three nonzero parallel classes. A rank-two matroid is determined by those loops and classes. Thus each descendant is specified by the disjoint root blocks \(A,B,R\), parallel-class children within \(R\), and loop singletons. These sets are nested or disjoint.

The [laminar image theorem](laminar-shadow-normality.md) makes every descendant image normal, with rational singularities, for every positive external matrix. Its statement is independent of the positions of the labels. When removing the two rank-one summands introduces signs in the induced cyclic order on \(R\), a fixed diagonal reorientation gives its ordinary nonnegative rank-two factor; this changes none of the complex rank equations.

The [uniform birational source-to-image induction](twist-fiber-rigidity.md), or directly the closed positive inverse together with the positroid pole theorem, now proves that every image (17) is a full positive geometry. Its canonical form is the birational transport of its source canonical form, with unit oriented residues throughout. This is a completed recursive input, not merely normality of the first image.

## Unit source form

Start with three fixed coloops, choosing the left member of an odd-numbered pair and the right member of an even-numbered pair. The other six columns carry the signed rank-one height simplex. Its canonical form is \(\Omega_{\Delta^5}\).

For an odd pair apply the adjacent positive bridge

\[
C_R\longleftarrow C_R+tC_L;
\]

for an even pair apply

\[
C_L\longleftarrow C_L+tC_R.
\]

The bridges are disjoint, introduce independent recoverable positive parameters, and each contributes its unit \(d\log t\). This produces the dense source cell in (11).

Changing from the bridge height coordinates \(\xi_j\) to any positive normalization of the six rays has the form \(\xi_j=d_j(a)\kappa_j\). The extra logarithmic differentials involve only base parameters and disappear after wedging all base factors. Hence, with a compatible orientation,

\[
\Omega_\Sigma=
\left(\bigwedge_{q=1}^{p}
\frac{du_q}{u_q(1-u_q)}\right)
\wedge
\frac{d\kappa_1\wedge\cdots\wedge d\kappa_5}
{\kappa_1\cdots\kappa_6},
\qquad \sum_j\kappa_j=1.
\tag{18}
\]

There is no multiplicity factor: the source chart is generically one-to-one, and both seed and bridges have unit residues.

Triangulating the six-ray four-polytope into three four-simplices identifies (3) with the sum of the corresponding birational coefficient-facet forms. Taking a horizontal residue omits two coefficients, and (18) gives the unit form of the source face \(\Pi_F\). Its four remaining quotient rays are independent, so its image residue is precisely the canonical form established in the preceding section.

## Pole and endpoint residue

The fiber canonical form in (3) has exactly the nine tetrahedral facet poles. Any spurious triangulation poles cancel as a rational identity over the function field of the base.

There are no noncoordinate vertical poles. In an ordinary complex gauge on each pair, the six quotient rows have rank five everywhere on the coordinate torus, and their kernel coefficients are nonzero constants for exterior rows and one adjacent-difference expression for each paired row. The latter expression depends only on that pair's base coordinate. Any two distinct vanishing conditions have codimension at least two.

Four quotient rays can be dependent only if two coordinates of the unique six-ray kernel vanish. Thus no noncoordinate base divisor makes four rays dependent. The simplex form denominators are brackets of the variable height point with four rays, so none can acquire a vertical factor there. Vanishing of a five-ray determinant occurs in the numerator.

At a base endpoint, the signed-ray change in (6)–(7) gives a strictly positive limiting six-ray configuration. The fiber form is regular and limits to that child's canonical polytope form. Taking the simple residue of the segment factor in (18) therefore gives exactly (3) for the smaller-\(p\) family, with coefficient one.

The incidence map (4) has no exceptional divisors over target divisors. Hence pushing the form down creates no further divisorial poles.

## Completion of the recursion

For \(p=0\), the pair is the ordinary cyclic four-polytope \(C_{6,4}\). Assume the theorem for \(p-1\).

Every vertical boundary of the \(p\)-family is a proved \((p-1)\)-family, with its unit residue. Every horizontal boundary is either an invertible loop-positroid image or a completed laminar product image (17), again with unit residue. The first-boundary classification is exhaustive. Formula (3) has only these simple poles and their canonical forms as residues. A vertical residue proves nonvanishing when \(p>0\), and (5) proves uniqueness.

Compactness, regular closure, and the smooth oriented interior were established above. These facts verify every recursive positive-geometry axiom, proving the theorem.

## Position in the rank-four height branch

For the representative supports

\[
I_1=12,\qquad I_2=34,\qquad I_3=56,
\]

the theorem gives a seven-dimensional closed positive geometry. Its scalar height rays are, up to positive rescaling,

\[
a_2e_2,\qquad b_3e_3,\qquad c_6e_6,\qquad e_7,e_8,e_9.
\]

It is a closed positroid descendant of the first consecutive horizontal family of the disjoint-four-plane model. Indeed its source satisfies

\[
\operatorname{rank}C_{6789}\leq2,\qquad
\operatorname{rank}C_{12349}\leq3.
\tag{19}
\]

The first bound follows from the \(6\)-column and the common height direction on \(789\); the second follows from the two supported rows on \(12,34\) and the height row. These are exactly the rank conditions for the fourteen-dimensional source of the thirteen-dimensional first lower consecutive horizontal family.

The completed theorem supplies a recursively closed lower-base class and a reusable mechanism: endpoint subdivision stays in the family, and its only nonloop tetrahedra have laminar descendant equations. It does not assert that all larger three-witness bases have this property. Longer support blocks can produce internal-zero faces, nonunique witness recovery, and nonlaminar nonloop tetrahedra. Those are the remaining obstacles to extending this proof to the full thirteen-dimensional height family.
