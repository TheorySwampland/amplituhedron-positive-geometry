# Excluding singular points from the positive interior

Research date: 2026-11-15. Status: two complete sufficient mechanisms and a concrete nine-point application; independent review pending. The first mechanism applies to birational positive images with projectively linear complex fibers. The second verifies the singular-locus coverage condition for the nine-point mixed middle tile by a six-column positivity argument. Neither argument assumes that the entire open source cell maps to the target interior.

## Result and scope

Let \(f:\Pi\dashrightarrow W\) be a birational positive amplituhedron projection, with \(\Pi\) a d-dimensional positroid variety and W its normal reduced image closure. Write

\[
B=\Pi_{\geq0},\qquad S=\Pi_{>0},\qquad Q=f(B).
\]

The [arbitrary-corank birational criterion](higher-corank-birational.md) reduces full recursive positive geometry to normality, absence of singular points in the actual interior, and vanishing of global reflexive top forms on the required descendant images.

This note proves:

* If the complex ordinary fiber closures over positive targets are projective linear spaces in Plücker coordinates, then \(\operatorname{Int}Q\subset W_{\mathrm{reg}}(\mathbb R)\), in any corank. Fiber dimensions are allowed to jump.
* For the specific nine-point middle source
  \[
  \Sigma=\{r(C_{34})\leq1,\ r(C_{789})\leq1,\ r(C_{2345})\leq2\},
  \tag{1}
  \]
  every positive singular point of its ambient \(D_{1256}\) belongs to a noncollapsed source-facet image. Thus its actual interior is smooth for every positive \(9\times7\) matrix Z.
* Rational singularities and even singleton real fibers do not imply singular exclusion for general birational maps. The [companion counterexample](positive-singular-locus-model.md) explains why the complex-fiber qualification is essential.

The second result settles the top-level real-interior obligation for the middle tile. Its descendants still require their own normality and real-interior analysis; no complete nine-point phase theorem is asserted.

## A top-cohomology lemma for a ball

Use \(\mathbb F_2\) coefficients. Let B be a closed d-ball, \(d\geq1\), and let \(F\subset B\) be a nonempty compact connected semialgebraic set. If \(F\cap\partial B\neq\varnothing\), then

\[
H^d(B,B\setminus F)=0.
\tag{2}
\]

Here semialgebraicity can be replaced by the local contractibility needed for Alexander duality.

To prove (2), identify B with the standard ball and double it to \(S^d\). Put
\(K=F\cup B_{\mathrm{outside}}\), where the second copy of the ball includes the common boundary sphere. K is connected because F meets that sphere. Compatible triangulation makes K locally contractible. Its complement is \(\operatorname{Int}B\setminus F\). Alexander duality gives

\[
\widetilde H_{d-1}(\operatorname{Int}B\setminus F)
\cong\widetilde H^0(K)=0.
\]

One may use [Hatcher, *Algebraic Topology*, Corollary 3.45](https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf). Over \(\mathbb F_2\), the corresponding cohomology group vanishes as well. The inclusion
\(\operatorname{Int}B\setminus F\hookrightarrow B\setminus F\) is a homotopy equivalence: push boundary points slightly radially inward, by a continuous displacement smaller than half their distance to F. The long exact sequence of the pair, using contractibility of B, now proves (2), with reduced degree-zero cohomology when \(d=1\).

This is stronger than the elementary special case \(F\subset\partial B\). F may pass through the ball interior, provided it remains connected and reaches its boundary.

## Acyclic positive fibers cannot carry a source-boundary point to an interior value

Assume every nonempty closed positive fiber of \(f:B\to Q\) is acyclic. The closed positroid cell B is a ball. The proper locally compact Vietoris–Begle theorem applies to both

\[
B\longrightarrow Q,\qquad
B\setminus F\longrightarrow Q\setminus\{y\},
\quad F=f^{-1}(y)\cap B.
\]

The precise topological inputs and their sources are recorded in [rank-three-u-closure.md](rank-three-u-closure.md#topological-input). The resulting cohomology isomorphisms and the long exact sequences of pairs give

\[
H^d(Q,Q\setminus\{y\})
\cong H^d(B,B\setminus F).
\tag{3}
\]

If F meets the source boundary, it is connected by acyclicity and (2) makes this group zero.

If instead \(y\in\operatorname{Int}_{W(\mathbb R)}Q\), excision identifies the left side with the local top cohomology of \(W(\mathbb R)\). It is nonzero: W is normal, hence \(R_1\), and y is a limit of smooth real d-dimensional points. The latter property follows from the dense birational isomorphism locus and regular closure of Q. The [local top-cohomology lemma](rank-three-u-closure.md#local-top-cohomology-from-r_1) proves the required nonvanishing even when y is singular.

Consequently

\[
\boxed{\quad
y\in\operatorname{Int}Q
\ \Longrightarrow\
f^{-1}(y)\cap B\subset S.
\quad}
\tag{4}
\]

Equivalently, under the acyclic-fiber hypothesis, \(f(\partial B)\subset\partial Q\). This does **not** assert \(f(S)\subset\operatorname{Int}Q\); an exceptional fiber can meet both S and \(\partial B\), as the compact birational hourglass example shows.

The equality of source and target dimensions in (3) is essential. It is supplied here by birationality.

## Projectively linear complex-fiber theorem

**Theorem.** Suppose that, for every \(y\in Q\), the reduced projective closure of the ordinary complex fiber
\(\{V\in\Pi:f(V)=y\}\) is a projective linear subspace \(L_y\) of the source Plücker projective space. Then

\[
\operatorname{Int}Q\subset W_{\mathrm{reg}}(\mathbb R).
\tag{5}
\]

No constancy of the dimensions \(\dim L_y\) is required.

**Proof.** All nonbasis coordinates of \(\Pi\) vanish identically on \(L_y\). The closed positive fiber is exactly the intersection of \(L_y(\mathbb R)\) with the nonnegative Plücker region. The external map is defined on every nonnegative source point, so projective limit points in that intersection still map to y.

Normalize the sum of the source basis Plücker coordinates to one. The fiber becomes a compact convex polytope cut out by linear equalities and weak coordinate inequalities. In particular every closed positive fiber is acyclic, so (4) applies.

Let y be interior. Its fiber F lies entirely in S. At any point of F, all basis Plücker coordinates of \(\Pi\) are strictly positive. Thus F is full-dimensional and relatively open near that point in the affine slice of \(L_y\). If \(\dim L_y>0\), a nonempty compact full-dimensional polytope must have a boundary point on one of its defining coordinate hyperplanes. That point is a source positroid boundary point, contradicting (4). Therefore \(\dim L_y=0\), and F is a single point x in S.

The ordinary complex fiber is zero-dimensional at x, so the map is quasi-finite there. On the normalized completed graph, x is still an ordinary point because f is defined near B. The proper birational graph map to normal W is then an isomorphism over a neighborhood of y by [Stacks Project, Tag 0BFP](https://stacks.math.columbia.edu/tag/0BFP). Since x belongs to the smooth open positroid cell, y is smooth. This proves (5).

The theorem concerns **complex** fiber closures. Replacing that hypothesis by “the real positive fibers are points” is false. It is also not enough to know linearity only over a dense open target set; the assertion must cover every positive target value used in the argument.

Together with the arbitrary-corank birational criterion, the theorem supplies a useful structural class: if every required noncollapsed descendant has a normal image, projectively linear complex fibers over its positive region, and the required top-form vanishing, then the full recursive image positive geometry follows. Rational singularities give the last condition when the image is birational to its rational positroid source.

## A six-column positivity lemma

The concrete application below uses a different mechanism and does not require linearity of all closed fibers.

**Lemma.** Let \(K=(c_1,\ldots,c_6)\) be a rank-three nonnegative matrix. Suppose

\[
c_3\neq0,\qquad c_6\neq0,\qquad
r(c_3,c_6)=1,\qquad
\Delta_{234}(K)=0.
\]

Then

\[
r(c_2,c_3)\leq1
\quad\text{or}\quad
r(c_3,c_4)\leq1.
\tag{6}
\]

**Proof.** Write \(a=c_3\) and \(c_6=\lambda a\), \(\lambda\neq0\).

If \(\lambda>0\), for each \(i\in\{1,2\}\), \(j\in\{4,5\}\), nonnegativity gives

\[
\Delta_{i3j}\geq0,\qquad
\Delta_{ij6}=-\lambda\Delta_{i3j}\geq0,
\]

so all these cross determinants vanish. Modulo the line a, every vector from the first arc \((c_1,c_2)\) wedges to zero with every vector from the second arc \((c_4,c_5)\). If both arc spans were nonzero, they would lie in the same one-dimensional quotient subspace, contradicting rank three of K. Thus one arc lies entirely in a. In particular, \(c_2\in a\) or \(c_4\in a\).

If \(\lambda<0\), the inequalities
\(\Delta_{123},\Delta_{126}=\lambda\Delta_{123}\geq0\) force \(\Delta_{123}=0\). Similarly
\(\Delta_{345},\Delta_{456}=\lambda\Delta_{345}\geq0\) force \(\Delta_{345}=0\).
The two arc spans modulo a therefore have dimension at most one. Rank three makes them nonzero and independent. The hypothesis \(\Delta_{234}=0\) now forces the image of \(c_2\) or that of \(c_4\) to vanish. This again gives (6).

Zero columns among the two arcs cause no exception: they already satisfy the corresponding rank-one condition. No sign assumption is made on the proportionality between \(c_3\) and \(c_6\).

## Positive singular locus of the nine-point middle tile

Return to (1), and put

\[
L=L_{1256},\qquad
Q_\Sigma=\Phi_Z(\Sigma_{\geq0}),\qquad
W=D_{1256}.
\]

The [three-section theorem](nine-mixed-section.md) proves that \(\Sigma\) has dimension eleven and maps birationally to W for every positive \(9\times7\) matrix Z. The normal Schubert divisor W has singular locus

\[
\operatorname{Sing}W
=\{Y:\dim(Y\cap L)\geq2\}.
\tag{7}
\]

Compress the two parallel blocks to vectors \(a\) and b, using positive weights within each nonzero block:

\[
C_3=\gamma_3a,\quad C_4=\gamma_4a,
\qquad
C_j=\lambda_jb\quad(j=7,8,9),
\]

with nonnegative coefficients summing to one in each nonzero block. The compressed six-column source is

\[
(c_1,c_2,a,c_5,c_6,b).
\tag{8}
\]

It is nonnegative, has rank three, and satisfies the core equation \(\Delta_{234}=0\), which is the last rank condition of (1).

The images of \(Z_3,Z_4,Z_7,Z_8,Z_9\) in \(\mathbb R^7/L\) form a positive \(5\times3\) configuration. Indeed, append the four physical labels \(1,2,5,6\) to any ordered three-minor; the reordering sign is even. A covector annihilating \(q_3,q_4\) has one strict sign on \(q_7,q_8,q_9\). Hence every nonzero nonnegative combination of the first pair and every nonzero nonnegative combination of the last triple are independent.

It follows that the target rank modulo L is exactly the rank of the two nonzero source block vectors \(a,b\). Therefore a positive point of (7) has one of three types:

* the entire G block \(C_{34}\) vanishes;
* the entire H block \(C_{789}\) vanishes;
* both blocks are nonzero and \(a,b\) are dependent.

In the last case, the six-column lemma applied to (8) gives

\[
r(C_{234})\leq1
\quad\text{or}\quad
r(C_{345})\leq1.
\tag{9}
\]

Thus every positive singular image point has a positive source lift on one of the following seven source facets:

\[
\begin{split}
&C_3=0,\ C_4=0,\ C_7=0,\ C_8=0,\ C_9=0,\\
&r(C_{234})\leq1,\qquad r(C_{345})\leq1.
\end{split}
\tag{10}
\]

The rank-one facets in (10) are the two components obtained by making the core pairs \(23\) or \(34\) parallel inside the core facet \(\Delta_{234}=0\). Their source dimension is ten. The five loop conditions are the corresponding splitting facets and likewise have dimension ten.

## Why the seven covering facets are noncollapsed

The coverage in (10) is useful only if its facets have ten-dimensional images. This follows without a new normality assumption on those child images.

For a G-loop facet, deleting label 3 or 4 leaves the established eight-row middle H1 source section, whose map is birational.

For an H-loop facet, deleting one of labels 7,8,9 leaves positive eight-row data and two nonzero, generically independent parallel pairs. In the corank-one fiber formula, a deficient rank-one pair constrains the affine update direction to its column line. The two independent lines have zero intersection. Thus the restricted source map is generically one-to-one and has zero-dimensional fiber, giving image dimension ten.

For either rank-one facet in (9), recover the splitting ratio of columns 3 and 4 from the target exactly as in the nine-point section theorem. The quotient separation just used ensures this recovery on its generic positive locus. At fixed splitting ratio, the effective eight-row source has independent parallel blocks \(2g\) and \(789\), or \(g5\) and \(789\), where \(g\) is the compressed G label. The same corank-one line-intersection argument makes this fixed-ratio map birational. Adding the recovered ratio gives a ten-dimensional image.

Consequently every facet in (10) is noncollapsed. The arbitrary-corank birational boundary theorem makes each of its compact positive images an actual first-boundary pair of \(Q_\Sigma\). We have proved the stronger coverage

\[
\boxed{
Q_\Sigma\cap\operatorname{Sing}D_{1256}(\mathbb R)
\subset
\bigcup_{D\text{ in }(10)}\Phi_Z(D_{\geq0})
\subset\partial Q_\Sigma.
}
\tag{11}
\]

This identifies positive regions, not merely an inclusion of complex singular varieties in a union of image divisors.

The actual middle-tile interior is therefore contained in the smooth locus of \(D_{1256}\). Regular closure and orientation follow from the birational criterion. Its ambient is a rational Schubert variety with rational singularities, so the required top-form vanishing also holds. All three **top-level** ambient/real/uniqueness requirements are now satisfied. The full middle-tile theorem still depends on the recursively required child image properties, which are being studied separately.

## A necessary distinction retained as a counterexample

The [companion note](positive-singular-locus-model.md) gives the birational map

\[
(u,v)\longmapsto
\bigl(u(u^2+v^2),\,v(u^2+v^2),\,u^2+v^2\bigr)
\]

to the normal rational surface \(x^2+y^2=z^3\). Its real map is a homeomorphism and every real fiber is a point, yet the origin is a singular interior point of the image of a positive square. The source canonical form has no zeros, and the projective target has rational singularities.

The complex fiber over the origin consists of two conjugate lines, rather than a point or a projective linear space. This explains precisely why it escapes the linear-complex-fiber theorem. It disproves an attempted implication from rational singularities plus connected, acyclic, or singleton **real** fibers alone. It is not asserted to arise from positive external amplituhedron data.

The durable advances are therefore a genuine complex-fiber sufficient theorem and an independent positive rank argument for the nine-point middle tile, with their hypotheses kept separate.
