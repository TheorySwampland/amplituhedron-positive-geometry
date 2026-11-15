# Birational interior caution and a real-regularity criterion

Status: complete elementary derivations, 2026-11-15; independent review pending. The example below is birational, has a normal smooth target, has a source canonical form without zeros, and has compact convex positive fibers. Nevertheless an open-source point maps to the boundary of its closed image. It is **not** a counterexample with positive external data. Its role is to isolate which proposed birational repair does not follow merely from the form and normality assumptions.

The uniform codimension-one boundary and residue argument is developed separately in [higher-corank-birational.md](higher-corank-birational.md). The present note focuses on the stronger interior assertion and on the technical real-interior condition.

## A compact birational example

Take

\[
X=\mathbb P^1\times\mathbb P^1,\qquad
B=[-1,1]_u\times[1,2]_v,
\]

with its product positive-geometry orientation, and let

\[
f:X\dashrightarrow\mathbb P^2,
\qquad (u,v)\longmapsto(x,y)=(u,uv).
\tag{1}
\]

In homogeneous coordinates the map is

\[
([U_0:U_1],[V_0:V_1])
\longmapsto[U_0V_0:U_1V_0:U_1V_1].
\]

Its only indeterminacy point is \((u=0,v=\infty)\), outside B. It is therefore regular on the entire compact positive region. Its inverse on \(x\ne0\) is \(u=x,v=y/x\), so it is birational.

Equivalently, after the affine changes \(\widehat u=u+1\), \(\widehat v=v-1\), and \(\widehat y=y-x\), the source rectangle is \([0,2]\times[0,1]\), the map is \((x,\widehat y)=(\widehat u-1,(\widehat u-1)\widehat v)\), and the target form below becomes \(2x\,dx\wedge d\widehat y/((1-x^2)\widehat y(x-\widehat y))\).

The closed image is the hourglass region

\[
Q=f(B)=\{-1\leq x\leq1,
\ (y-x)(y-2x)\leq0\}.
\tag{2}
\]

It consists of the two triangles with vertices

\[
(0,0),(1,1),(1,2)
\quad\text{and}\quad
(0,0),(-1,-1),(-1,-2).
\]

The origin has fiber \(\{0\}\times[1,2]\); every other nonempty fiber is a point. All closed positive fibers are therefore compact and convex. Yet

\[
f(B^\circ)=\operatorname{int}Q\cup\{(0,0)\}.
\tag{3}
\]

The origin is a boundary point of Q, reached both from the open source and from its boundary. This proves that birationality, target normality, source-ball topology, and acyclic positive fibers do not imply the stronger interior identity without an additional condition preventing an exceptional fiber from meeting the open source.

## A source form without zeros does not remove the example

The canonical form of B is

\[
\Omega_B=
\frac{2\,du\wedge dv}
{(1-u^2)(v-1)(2-v)}.
\tag{4}
\]

Its divisor on \(\mathbb P^1\times\mathbb P^1\) is precisely the negative of its four coordinate boundary divisors: it has no zero divisor. In particular it is nonzero along the contracted curve \(u=0\), including its positive interior.

The birational image form is

\[
\eta=f_*\Omega_B
=\frac{2x\,dx\wedge dy}
{(1-x^2)(y-x)(2x-y)}.
\tag{5}
\]

It has exactly the four actual boundary-line poles \(x=1,x=-1,y=x,y=2x\), and no pole at infinity. Its zero divisor is the line \(x=0\). The Jacobian of (1) is u and vanishes on the exceptional curve, but this does not force the pullback form to vanish: the two slant-pole factors contribute order two there, while the numerator and Jacobian each contribute order one. The orders cancel, giving the nonzero source form (4).

Thus the argument “the source canonical form has no zeros, therefore the map has no critical point in the positive source” is invalid when the critical image lies on the polar support of the target rational form.

There is a valid restricted statement. If x is a smooth source point, f is regular at x, \(\Omega_B\) is regular and nonzero there, and \(y=f(x)\) is a smooth target point at which \(\eta\) is holomorphic, then

\[
\Omega_B=f^*\eta
\]

forces both \(\eta(y)\ne0\) and \(\det df_x\ne0\). Hence f is a local analytic isomorphism there. The hourglass origin fails the holomorphic-target-form hypothesis: it lies on both slant pole divisors.

## The target is itself a positive geometry

The example does not show that the birational image fails the canonical-form axioms. In fact \((\mathbb P^2,Q)\) is a positive geometry with form (5).

Orient its positive-x triangle by the usual \(dx\wedge dy\) orientation and its negative-x triangle by the opposite one, as induced from (4) through the Jacobian u. The two slant boundary pairs are the full line segments \(-1\leq x\leq1\), including the origin as an interior point of each segment. Their residues are, up to the inherited boundary signs,

\[
\frac{2\,dx}{1-x^2}.
\]

The vertical boundary residues are the canonical forms of their respective intervals. All endpoint residues are \(\pm1\). The origin is not a recursive zero-dimensional boundary of either slant segment. Since \(\mathbb P^2\) has no holomorphic two-form, the form is unique.

This illustrates why the codimension-one boundary/residue theorem can survive even when the exact open-cell interior theorem fails. The problematic source-interior image is confined here to codimension two, while every actual first boundary pair is still the correct source-facet image.

## Realization as a nonpositive external projection

The source product is the positroid variety in \(\operatorname{Gr}(2,4)\) with parallel blocks 12 and 34. Use positive coordinates \((a_0,a_1)\) and \((b_0,b_1)\), and write

\[
u=\frac{a_1-a_0}{a_0+a_1},\qquad
v=\frac{b_0+2b_1}{b_0+b_1}.
\]

The external rows

\[
Z_1=(1,-1,0),\quad Z_2=(1,1,0),\quad
Z_3=(1,0,1),\quad Z_4=(2,0,1)
\tag{6}
\]

give (1), after identifying \(\operatorname{Gr}(2,3)\) with \(\mathbb P^2\) by its Plücker coordinates. The block lines are

\[
(a_0+a_1)e_1+(a_1-a_0)e_2,
\qquad
(b_0+2b_1)e_1+(b_0+b_1)e_3.
\]

Their wedge has homogeneous coordinates proportional to \([1:u:uv]\).

The ordered three-minors of (6) are \((2,2,-1,1)\), so these external data are not positive. Their kernel vector is \((1,1,2,-2)\); its first block restriction is positive and puts the exceptional first-factor point inside the positive interval. Positive ordered external minors would instead force the alternating kernel sign pattern. Thus this example cannot be imported as a positive-external-data counterexample. It shows that the missing protection must use that positivity or another genuine geometric hypothesis, rather than just birationality and the source canonical form.

## A checkable technical interior criterion

Let f be a birational rational map from a projective normal positive geometry \((X,B)\), regular on the compact region B, to a normal image variety Y. Let \(Q=f(B)\). Normalize its projective graph and write \(q:\Gamma\to Y\) for the proper birational map. There is a closed algebraic set \(E\subset Y\) of complex codimension at least two such that q is an isomorphism over \(Y\setminus E\).

For \(y\in Q\setminus E\), the unique graph point comes from an ordinary source point, because f is defined at every point of B. The graph projection to X is an isomorphism near that source point. Compactness prevents other positive preimages from approaching y from outside this neighborhood. Hence the real pairs are locally isomorphic there, and

\[
y\in\operatorname{int}Q\setminus E
\iff f^{-1}(y)\in\operatorname{int}B.
\tag{7}
\]

In particular Q is regular closed: the ordinary isomorphism locus in the positive source is dense, maps to interior points, and its compact closure maps onto Q.

A sufficient remaining real-regularity condition is

\[
\operatorname{int}Q\cap\operatorname{Sing}Y(\mathbb R)=\varnothing.
\tag{8}
\]

Under (8), the actual interior is a smooth real manifold. Its orientation on the complement of E is inherited from the source through (7), and extends uniquely across E. Indeed the real dimension of E is at most \(\dim Y-2\), so its complement in a sufficiently small coordinate ball is connected. The inherited orientation agrees there with precisely one of the ball's two orientations. These local extensions agree on overlap by density. Equivalently, every loop in the smooth interior can be perturbed off this semialgebraic subset, so the orientation obstruction vanishes on the whole interior if it vanishes off E. This gives a practical technical criterion without requiring equality of the entire open-source image with the target interior.

Condition (8) is automatic for a smooth target. For singular normal image varieties it is a separate geometric requirement: finding nearby real points outside Q at each candidate singular interior point is one way to verify it. The source form having no zeros does not establish (8) on its own.

Combining this real condition with the separate codimension-one boundary/residue theorem and an appropriate uniqueness theorem is a possible birational-only repair. No proof here asserts that (8), positive-cell injectivity, or acyclicity of all positive fibers holds for every positive higher-corank positroid projection.
