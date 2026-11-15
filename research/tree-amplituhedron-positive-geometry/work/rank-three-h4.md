# Closed geometry of the two four-label height family

The full height family with source ranks \(C_{1234}\leq2\) and \(C_{5678}\leq2\) has a closed positive base \(\Delta^3\times\Delta^3\). Its generic height fiber is \(C_{6,4}\). The complex base has one indeterminacy point, but the entire closed positive base avoids it. The positive region has exactly eight vertical and nine horizontal first boundary pairs. Explicit height cones describe every base face, including the forced loops that distinguish a boundary closure from a larger rank-intersection set.

This note supplies the real geometry and the absence of additional divisorial poles. The source-form normalization and the recursive positivity of the birational section images are separate inputs. The new deductions are recorded on 2026-11-15 and await independent review; no novelty is claimed.

Completion update: those inputs are now proved in [endpoint-height-unit.md](endpoint-height-unit.md), [endpoint-height-gluing.md](endpoint-height-gluing.md), and the completed H₄ part of [the image catalog](rank-three-h-catalog.md). Together they prove full closed H₄ positive geometry for every positive external matrix. The dependency discussion below records the earlier geometric reduction.

## Setup

Let \(Z:\mathbb R^8\to E=\mathbb R^7\) have all ordered maximal minors positive, and put

\[
A=1234,\quad B=5678,\quad L_A=\operatorname{span}Z_A,\quad L_B=\operatorname{span}Z_B.
\]

The source and target closures are

\[
\begin{aligned}
\Pi&=\{V\in\operatorname{Gr}(3,8):\operatorname{rank}C_A\leq2,\ \operatorname{rank}C_B\leq2\},\\
X&=\{Y\in\operatorname{Gr}(3,E):Y\cap L_A\ne0,\ Y\cap L_B\ne0\}.
\end{aligned}
\tag{1}
\]

The source is an eleven-dimensional positroid variety. The target is the ten-dimensional normal rational variety \(D_A\cap D_B\), with rational singularities, by [the two-divisor theorem](two-divisor-geometry.md). Write \(Q=\Pi_{\geq0}Z\).

The kernel of \(Z\) is spanned by a vector \(\lambda\) with strictly alternating signs. Fix its sign so that

\[
\operatorname{sgn}(\lambda_1,\ldots,\lambda_8)=(-,+,-,+,-,+,-,+).
\tag{2}
\]

Every seven rows are independent. Consequently \(L_A\cap L_B\) is the line

\[
\ell_0=\mathbb R(\lambda_A Z_A)=\mathbb R(-\lambda_B Z_B).
\]

The exact physical-support identity from [the incidence calculation](singular-boundary.md) will be used in its vector-space form:

\[
(VZ)\cap L_A=(V\cap E_A)Z,\qquad
(VZ)\cap L_B=(V\cap E_B)Z
\quad(V\in\operatorname{Gr}_{\geq0}(3,8)).
\tag{3}
\]

Here \(E_A,E_B\) are the two complementary coordinate four-planes in \(\mathbb R^8\).

## Complex base and resolution

Choose projective lines \(a\in\mathbb P(E_A)\), \(b\in\mathbb P(E_B)\). The rational span map

\[
\mathbb P^3\times\mathbb P^3\dashrightarrow\operatorname{Gr}(2,E),
\qquad (a,b)\longmapsto T=\operatorname{span}(aZ,bZ)
\tag{4}
\]

is undefined at exactly

\[
p=([\lambda_A],[\lambda_B]).
\]

Blowing up this point resolves (4). Indeed, write \(E=\ell_0\oplus F_A\oplus F_B\), with both \(F\)'s three-dimensional, and near \(p\) write the two vectors as \(e_0+x\) and \(e_0+y\). Their exterior product is

\[
e_0\wedge(y-x)+x\wedge y.
\]

Its coordinates generate the maximal ideal \((x,y)\). Hence the graph is the blowup at \(p\). Over its exceptional \(\mathbb P^5\), the limiting two-plane is \(\ell_0\oplus r\), where \(r\) is a line in \(E/\ell_0\).

Let \(\widetilde P=\operatorname{Bl}_p(\mathbb P^3\times\mathbb P^3)\) and let \(\mathcal T\) be its resulting tautological rank-two bundle. Then

\[
\widetilde X=\mathbb P_{\widetilde P}(E/\mathcal T)\longrightarrow X
\tag{5}
\]

is a smooth projective birational resolution. Its fibers over the base are \(\mathbb P^4\). Over a generic \(Y\), the two base lines are recovered as \(Y\cap L_A\) and \(Y\cap L_B\).

The divisor above \(p\) maps into

\[
\{Y:\ell_0\subset Y\}\cong\operatorname{Gr}(2,6),
\tag{6}
\]

which has dimension eight, hence codimension two in \(X\). The generic resolution fiber there is \(\mathbb P^1\). Thus this exceptional divisor produces no divisor downstairs.

The locus \(\dim(Y\cap L_A)\geq2\), subject also to \(Y\cap L_B\ne0\), has dimension at most seven; the same holds with \(A,B\) exchanged. Away from \(\ell_0\), choose the two-plane in \(L_A\) and the line in \(L_B\), giving dimension \(4+3=7\). The sublocus containing \(\ell_0\) is no larger. In particular these incidence exceptions have codimension at least three in \(X\).

## Closed positive base

The positive base is

\[
P_+=\{[a]:a_i\geq0\}\times\{[b]:b_j\geq0\}
=\Delta^3\times\Delta^3.
\tag{7}
\]

The point \(p\) lies outside \(P_+\), because each block of \(\lambda\) has both signs. It also lies on no coordinate boundary of the complex base.

More strongly,

\[
Y\cap\ell_0=0\qquad\text{for every }Y\in Q.
\tag{8}
\]

To prove this, suppose \(y\in Y\cap L_A\cap L_B\). The map \(V\to VZ=Y\) is injective on a nonnegative source plane. By (3), the unique preimage of \(y\) belongs both to \(E_A\) and to \(E_B\), and is therefore zero.

Thus the supported base lines never coincide anywhere on the positive region. The possible positive incidence ranks are only \((1,1),(2,1),(1,2)\). Rank \((2,2)\) would force the two two-planes inside the three-plane \(Y\) to intersect in \(\ell_0\).

On the locus with ranks \((1,1)\), the base point is unique and depends regularly on \(Y\). Its source coordinates are nonnegative: for instance a vector in the one-dimensional \(V\cap E_A\) has coefficients of one sign by expansion of the nonnegative three-minors against a nonzero two-minor on \(B\).

If the rank on \(A\) is two, then \(V=(V\cap E_A)\oplus(V\cap E_B)\). The first summand is a nonnegative two-plane after choosing the sign of the second summand: contract the source three-minors against a nonzero \(B\)-column. For an oriented matrix \(U\) of this nonnegative two-plane, let \(q\) be its first nonzero column. Then

\[
a_i=\det(U_q,U_i)
\]

is a nonzero nonnegative row combination of \(U\), because all earlier columns vanish and all later ordered minors are nonnegative. Thus one may still choose a nonnegative supported line \(a\). The analogous statement holds on \(B\). The choice need not be unique. This supplies an incidence lift over \(P_+\) of every point of \(Q\).

## Height cone on a support face

Write a lifted source plane as the row span of

\[
C=
\begin{pmatrix}
a_1&a_2&a_3&a_4&0&0&0&0\\
0&0&0&0&b_5&b_6&b_7&b_8\\
h_1&h_2&h_3&h_4&h_5&h_6&h_7&h_8
\end{pmatrix}.
\tag{9}
\]

Adding multiples of the first two rows to \(h\) does not change \(C\). The complete nonnegativity condition is

\[
a_jh_i-a_ih_j\geq0\quad(i<j\text{ in }A),\qquad
b_ih_j-b_jh_i\geq0\quad(i<j\text{ in }B).
\tag{10}
\]

Indeed, a minor with two \(A\)-columns and one \(B\)-column is a nonnegative \(b\)-coordinate times the first expression; the other mixed minors are nonnegative \(a\)-coordinates times the second expression. Minors wholly inside one block vanish.

Let \(p_1<\cdots<p_r\) be the positive support of \(a\). Modulo \(a\), the \(A\)-part of the height cone is the simplicial cone with the following rays:

* \(+e_i\) for zero coordinates before \(p_1\).
* \(\sum_{j\leq t}a_{p_j}e_{p_j}\), for \(1\leq t<r\).
* \(-e_i\) for zero coordinates after \(p_r\).

Every zero coordinate strictly between \(p_1\) and \(p_r\) has \(h_i=0\). These are forced original-column loops, not free height parameters. This follows directly from (10): the height ratios on the support are nonincreasing, and a zero coordinate bracketed by two positive coordinates is forced to have both signs.

Similarly, if \(q_1<\cdots<q_s\) is the support of \(b\), the \(B\)-part has rays

* \(-e_i\) for zero coordinates before \(q_1\).
* \(\sum_{j\geq t+1}b_{q_j}e_{q_j}\), for \(1\leq t<s\).
* \(+e_i\) for zero coordinates after \(q_s\).

Internal zero coordinates again have zero height. Order all \(A\)-rays as displayed, in their original position order, followed by all \(B\)-rays in original position order.

Let \(i\) be the total number of internal zero coordinates in the two supports. The number of height rays is

\[
N=6-i,
\tag{11}
\]

and all source coordinates outside \(8-i\) active labels are loops. The rays are linearly independent modulo \(\operatorname{span}(a,b)\) before applying \(Z\).

These descriptions are exact on the relative interior of every base support face. They are also compatible with closure of the full eleven-dimensional source cell. Here is an explicit approximation, including endpoint height coordinates that remain nonzero.

Reduce a block to data \((c_i,g_i)\) with \(c_i\geq0\) and nonincreasing height ratios; on \(B\), take \(g=-h\). Let \(p_1<\cdots<p_r\) be its positive support. At a support index retain \(c_i\) and set

\[
r_i^\varepsilon=g_i/c_i+\varepsilon(4-i).
\]

Interpolate these ratios linearly at internal zero indices, setting \(c_i^\varepsilon=\varepsilon\) and \(g_i^\varepsilon=\varepsilon r_i^\varepsilon\). Before the support use \(r_i^\varepsilon=(p_1-i)/\varepsilon\), and after it use \(r_i^\varepsilon=-(i-p_r)/\varepsilon\). At such an endpoint zero with \(g_i\ne0\), put \(c_i^\varepsilon=g_i/r_i^\varepsilon\), preserving \(g_i\) exactly; if \(g_i=0\), put \(c_i^\varepsilon=\varepsilon^2\) and \(g_i^\varepsilon=\varepsilon^2r_i^\varepsilon\).

For sufficiently small \(\varepsilon>0\), all \(c_i^\varepsilon\) are positive and the ratios strictly decrease. Every matrix entry converges to its prescribed value. Applying this construction to both blocks yields a rank-three source matrix for small \(\varepsilon\), since rank three holds at the limit. Its mixed maximal minors are all positive. Thus every admissible structured boundary matrix is a limit of the full source cell.

### Positive quotient ray

On the open base, denote the six rays by

\[
L_t=\sum_{j\leq t}a_je_j\quad(t=1,2,3),\qquad
R_t=\sum_{j>t}b_je_j\quad(t=5,6,7).
\tag{12}
\]

After applying \(Z\) and quotienting by \(T\), they are six vectors in a five-dimensional space. Their unique linear relation has coefficients

\[
\begin{aligned}
c_{L_t}&=\lambda_t/a_t-\lambda_{t+1}/a_{t+1},\\
c_{R_t}&=\lambda_{t+1}/b_{t+1}-\lambda_t/b_t.
\end{aligned}
\tag{13}
\]

Their signs in the order \((L_1,L_2,L_3,R_5,R_6,R_7)\) are

\[
(-,+,-,+,-,+).
\tag{14}
\]

Consequently every ordered five-minor has the same nonzero sign, and the projective height image is \(C_{6,4}\).

The same conclusion holds on every support face having no internal zero. For \(A\), the coefficients of the leading \(+e_i\) are \(\lambda_i\); those of the prefix rays are successive differences as in (13); and those of the trailing \(-e_i\) are \(-\lambda_i\). Their three signs are always \((-,+,-)\). On \(B\), the leading \(-e_i\), suffix differences, and trailing \(+e_i\) have signs \((+,-,+)\). Thus the six ordered quotient rays still have strictly positive ordered maximal minors after the fixed orientation choice.

If \(i=1\), the five rays are independent: the source has one loop, so \(Z\) is an isomorphism on its seven active coordinates. Their projectivization is a four-simplex. Its orientation is the positive limit of the six-ray configuration, with two adjacent rays coalescing.

If \(i\geq2\), the same injectivity argument gives a simplex of dimension \(N-1=5-i\). This proves the height description uniformly for every positive base support.

### Boundary closure convention

The full cone at a smaller support face can be larger than the closure of the cone chosen on a particular earlier face. For example, on the generic face \(a_2=0\), with \(a_1,a_3>0\), equation (10) forces \(h_2=0\). If one subsequently sets \(a_1=0\), the full H4 cone permits \(h_2\geq0\), since label \(2\) is now before the support. But the closure of the boundary originally defined by \(a_2=0\) still has the loop \(C_2=0\).

Accordingly every recursive boundary piece below means the compact image of its specified source positroid closure. A later raw incidence intersection is not substituted for that closure.

## Real interior and exceptional stratum

On the rank-\((1,1)\) incidence locus, the positive region is locally the family of the preceding height polytopes over \(P_+\). Its interior is precisely

\[
a_i>0,\quad b_j>0,\quad [hZ]\in C_{6,4}^{\circ}.
\tag{15}
\]

A zero base coordinate gives nearby points of \(X(\mathbb R)\) with a negative recovered base coordinate. A height facet gives nearby points outside its fiber polytope. Thus neither kind of point is interior.

Higher incidence points are not interior either. Suppose \(Y\cap L_A\) is a two-plane and \(Y\cap L_B=b\) is a line. Choose in \(Y\cap L_A\) a line \(a'\) having mixed signs in its \(A\)-coordinates; every real two-plane contains such a line. Write \(Y=\operatorname{span}(a',a'',b)\). Perturb

\[
Y_t=\operatorname{span}(a',a''+tz,b)
\]

with \(z\) generic outside \(L_A+\operatorname{span}(b)\). Then \(Y_t\in X\), the incidence ranks are \((1,1)\), and its unique \(A\)-line is the mixed-sign line \(a'\). By (3), \(Y_t\notin Q\). The other higher-rank case is identical.

The source nonnegative positroid closure is compact and is the closure of its open cell. Hence \(Q\) is compact semialgebraic and equals the closure of (15). The preceding outside perturbations show that (15) is its complete interior. In particular no higher-rank incidence stratum fills an additional interior chamber.

The smoothness of (15) also follows directly from the incidence resolution, which is an isomorphism there. Every higher-incidence positive stratum has dimension at most seven. The other exceptional center (6) has no positive points by (8).

## First boundary pair

There are exactly seventeen nine-dimensional boundary pairs.

### Vertical pair

The eight coordinate facets of \(\Delta^3\times\Delta^3\) each have a four-dimensional generic height fiber.

For the internal zeros \(a_2,a_3,b_6,b_7\), equation (10) forces an original-column loop. Deleting that column leaves seven external rows, so the image pair is linearly isomorphic to its source positroid pair. Its complete positive-geometry recursion is therefore already known.

For the endpoint zeros \(a_1,a_4,b_5,b_8\), the complex boundary varieties respectively are

\[
\begin{array}{ll}
\{Y:Y\cap L_{234}\ne0,\ Y\cap L_{5678}\ne0\},&
\{Y:Y\cap L_{123}\ne0,\ Y\cap L_{5678}\ne0\},\\
\{Y:Y\cap L_{1234}\ne0,\ Y\cap L_{678}\ne0\},&
\{Y:Y\cap L_{1234}\ne0,\ Y\cap L_{567}\ne0\}.
\end{array}
\tag{16}
\]

Each involves disjoint complementary three- and four-planes in \(E\). It is an irreducible nine-dimensional normal rational positroid variety in an adapted common basis. A resolution chooses its two witness lines, then a three-plane containing them. The positive piece is the compact image of the corresponding fixed source boundary; its height fiber remains \(C_{6,4}\).

### Horizontal pair

The nine tetrahedral facets of \(C_{6,4}\) omit one odd and one even ray from the six-ray order in (12). Four source boundary conditions are

\[
C_{123}\text{ parallel},\quad C_{234}\text{ parallel},\quad
C_{567}\text{ parallel},\quad C_{678}\text{ parallel}.
\tag{17}
\]

The other five have the following two parallel pairs:

\[
(12,56),\quad(12,78),\quad(23,67),\quad(34,56),\quad(34,78).
\tag{18}
\]

All retain both parent block-rank conditions from (1). For instance omitting \(L_1,L_2\) makes the first three height ratios equal and gives the first condition in (17). Omitting \(L_1,R_5\) gives the first pair in (18).

Each source boundary has dimension nine and maps birationally onto its image: the recovered base is unique on a dense open subset and the remaining four quotient rays are independent. Its actual closed positive piece is the image of that source positroid closure.

The nine horizontal complex boundary closures are distinct because over the generic base they are the nine distinct fiber hyperplanes. They are distinct from the eight vertical closures, which dominate base divisors instead of the full base. Distinct vertical closures have distinct recovered base divisors.

No further first boundary can occur. Base strata of codimension at least two have image dimension at most \(4+4=8\). The higher-incidence exceptions have image dimension at most seven. On the remaining dense incidence chart, every boundary point lies on one of the listed base or fiber facets.

## No additional vertical pole

Consider the rational top-form candidate

\[
\Omega=\Omega_{\Delta^3}(a)\wedge\Omega_{\Delta^3}(b)
\wedge\Omega_{C_{6,4}(a,b)}.
\tag{19}
\]

The fiber form is expressed as the sum over any fixed cyclic-polytope triangulation. The unit identification with source positroid forms is a separate form calculation; this section proves that (19) has no additional divisorial poles.

On the coordinate torus of the base, the eight source vectors

\[
(a,b,L_1,L_2,L_3,R_5,R_6,R_7)
\]

form a basis of \(\mathbb C^8\): their determinant is, up to a fixed sign, \(\prod a_i\prod b_j\). Thus the quotient matrix of the six rays always has rank five there. Its kernel is precisely (13).

Four chosen rays can be dependent only if the unique kernel is supported on those four indices, so at least two coefficients from (13) must vanish. Conversely this condition characterizes four-ray dependence. In the reciprocal base coordinates, the six vanishing conditions in (13) are pairwise distinct adjacent-difference linear equations; any two impose codimension at least two. Equations from different blocks are independent as well.

It follows that no noncoordinate base divisor is a four-ray degeneracy divisor. A simplex canonical-form denominator is a product of brackets involving the variable height point and four rays. Such a bracket vanishes identically in the height fiber only when its four rays are dependent. Consequently no simplex term, and therefore no sum, has a vertical pole over a noncoordinate divisor. A single vanishing five-ray determinant occurs in a numerator and does not alter this conclusion.

At an endpoint coordinate divisor, positive rescaling of the ray tending to zero gives the appropriate signed basis vector listed after (10). The limiting six-ray configuration remains strictly positive by (14), so the fiber form has a regular limit, namely the canonical form of the limiting \(C_{6,4}\).

At an internal coordinate divisor, two adjacent rays coalesce and the other five distinct rays are independent. The fiber form limits to the canonical form of their four-simplex. One can see this directly in a simplex triangulation: a simplex containing both colliding rays has determinant numerator of order four and at most three vanishing bracket factors, and therefore contributes zero in the limit. The remaining simplex pieces give the limiting simplex with total multiplicity one.

Thus the eight vertical residues of (19) have coefficient one relative to the appropriate limiting fiber form, and the only horizontal poles are the nine tetrahedral facets. They are simple. The resolution exception over \(p\) and the other nonunique-incidence loci have images of codimension at least two, so cannot supply an additional divisorial pole on \(X\).

## Recursive interface

This geometric calculation separates the remaining requirements.

* The four internal vertical pairs are source positroid pairs on seven external rows.
* The four endpoint vertical pairs have the normal ambient varieties (16), with their positive closures fixed by their source descendants.
* The nine horizontal pairs are the birational source images (17)–(18), with no ambiguity about their actual positive pieces.
* The whole target \(X\) is normal and rational with rational singularities, so its top canonical form has the required uniqueness once all residues are specified.

The three selected \(C_{6,4}\) sections and their facet-reachable descendants are recorded in [the H catalog](rank-three/h-catalog.json). At the time of this note, the H4 section catalog isolates five remaining complex normality models, represented by source IDs \(6048,6433,7488,6408,6794\); this is a catalog dependency, not an additional geometric boundary of \(Q\).

Once the indicated birational descendant pairs and the oriented unit pushforward are established, the standard residue and gluing induction applies to (19) and proves the full H4 positive geometry. The present note does not replace that induction by a claim that normality of a first ambient variety alone proves its positive-geometry recursion.
