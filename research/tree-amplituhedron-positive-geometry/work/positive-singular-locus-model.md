# A singular-interior counterexample and a real graph-fiber criterion

Date: 2026-11-15. Status: complete elementary construction and criterion; independent review pending. This note shows that normality, rational singularities, and even singleton positive real fibers do not imply that a birational image avoids its ambient singular locus in its real interior. The source can be a smooth positive geometry whose canonical form has no zeros. The example is not a projection with positive amplituhedron external data.

The separate [positive singular-locus note](positive-singular-locus.md) develops the stronger repair using linear complex fibers. The distinction between real positive fibers and full complex fibers is essential.

## The birational example

Let

\[
X=\mathbb P^1\times\mathbb P^1,
\qquad B=[-1,1]_u\times[-1,1]_v,
\]

and consider the normal projective cubic surface

\[
Y=\{[x:y:z:w]:w(x^2+y^2)=z^3\}\subset\mathbb P^3.
\tag{1}
\]

In the affine chart \(w=1\), put \(r=u^2+v^2\) and define

\[
f(u,v)=(x,y,z)=(ur,vr,r).
\tag{2}
\]

It is a birational map: away from \(z=0\), its inverse is

\[
u=x/z,\qquad v=y/z.
\tag{3}
\]

Indeed the equation of Y gives \((x/z)^2+(y/z)^2=z\), so (3) reconstructs (2).

For completeness the map extends rationally from the specified projective source. With \(u=U_1/U_0\), \(v=V_1/V_0\), and

\[
S=U_1^2V_0^2+V_1^2U_0^2,
\]

the homogeneous formula is

\[
[x:y:z:w]=
[U_1V_0S:V_1U_0S:U_0V_0S:U_0^3V_0^3].
\tag{4}
\]

Its unique basepoint is \((u,v)=(\infty,\infty)\), outside B. Thus f is regular on the entire compact positive region.

## Normality and rational singularity

Over \(\mathbb C\), set \(a=x+iy\), \(b=x-iy\). The cubic becomes

\[
wab=z^3.
\]

Its singular locus consists of the three coordinate vertices in the plane \(z=0\). Each local equation is \(ab=z^3\) after choosing the nonzero coordinate as the affine unit. These are isolated hypersurface singularities, so the surface is Cohen–Macaulay and regular in codimension one, hence normal.

Each singularity is an \(A_2\) quotient singularity, with explicit presentation

\[
\mathbb C[a,b,z]/(ab-z^3)
\cong
\mathbb C[s,t]^{\mu_3},
\qquad a=s^3,\quad b=t^3,\quad z=st,
\]

where \(\zeta\in\mu_3\) acts by \((s,t)\mapsto(\zeta s,\zeta^{-1}t)\). Consequently these are rational singularities by the finite-group case of the reductive-quotient theorem. A primary statement available in full text is [Greb, Theorem 1.1](https://arxiv.org/html/0906.4623#S1), which extends Boutot's theorem and includes this case. Only this standard quotient theorem is external to the elementary construction.

The affine origin \(o=(0,0,0)\) is the only real singular point. The other two projective singularities are conjugate nonreal points.

## A singular point in the positive interior

Every real affine point of Y satisfies \(z\geq0\). If \(z=0\), the equation forces \(x=y=0\). If \(z>0\), (3) is real and satisfies \(u^2+v^2=z\). Thus (2) is a bijection from \(\mathbb R^2\) onto \(Y(\mathbb R)\cap\{w=1\}\).

Its inverse is continuous at o as well: \(u^2+v^2=z\to0\). Hence this real map is a homeomorphism. In particular every closed positive fiber of \(f:B\to Q=f(B)\) is a singleton. Such fibers are connected, acyclic, and convex in the affine source chart.

Nevertheless o is in the relative real interior of Q. For example,

\[
Y(\mathbb R)\cap\{w=1,\ z<1\}\subset Q,
\]

because \(u^2+v^2=z<1\) implies \(|u|,|v|<1\). This is a real open neighborhood of o in Y. Therefore

\[
o\in\operatorname{int}_{Y(\mathbb R)}Q
\cap\operatorname{Sing}Y.
\tag{5}
\]

The real surface is topologically a plane near o but is not an algebraically smooth surface there. Thus abstract manifold topology or a homeomorphism of closed positive regions does not verify the required smooth-interior condition for the ambient algebraic pair.

## The source form still has no zeros

The source square has canonical form

\[
\Omega_B=
\frac{4\,du\wedge dv}{(1-u^2)(1-v^2)}.
\tag{6}
\]

On \(\mathbb P^1\times\mathbb P^1\) its divisor is the negative of its four edge divisors; it has no zero divisor. Its birational transport is

\[
\eta=
\frac{4z^2\,dx\wedge dy}
{3(z^2-x^2)(z^2-y^2)}.
\tag{7}
\]

Indeed \(\det\partial(x,y)/\partial(u,v)=3r^2=3z^2\), while \(z^2-x^2=z^2(1-u^2)\) and \(z^2-y^2=z^2(1-v^2)\). These identities give \(f^*\eta=\Omega_B\) directly.

There are precisely four pole curves, the images of \(u=\pm1\) and \(v=\pm1\). There is no additional pole at infinity. One can check the latter on the generic infinity line in the chart \(x=1\): the surface has \(w=z^3/(1+y^2)\), the affine coordinates used in (7) are \(1/w,y/w,z/w\), and substitution gives

\[
\eta=-\frac{4z\,dz\wedge dy}{(z^2-1)(z^2-y^2)},
\]

which has a zero rather than a pole along the generic point of \(z=w=0\).

The residues on the four pole curves are transported edge canonical forms with coefficient one, since the map is an isomorphism at their generic points. Thus neither the absence of source zeros nor the matching of divisorial poles and residues removes the singular-interior point.

The pole curve \(x=z\), for example, has affine equation

\[
y^2=z^2(z-1).
\]

Its actual positive edge has \(1\leq z\leq2\). At o the curve instead has two nonreal local branches and only an isolated real point. This explains how an algebraic polar divisor can pass through a singular real interior point without creating a nearby real positive boundary there.

The full complex affine fiber over o is

\[
f^{-1}(o)=\{u^2+v^2=0\}
=\{u=iv\}\cup\{u=-iv\}.
\tag{8}
\]

It is one-dimensional and consists of two conjugate lines, although its real locus is a single point. This is exactly why the real singleton fiber does not imply complex quasi-finiteness or a local isomorphism to the normal target.

## A real graph-fiber criterion

There is a useful boundary test which does not assume that the open source maps onto the target interior.

Let \(f:X\dashrightarrow Y\) be birational over \(\mathbb R\), with X projective and f regular on a compact set \(B\subset X(\mathbb R)\). Put \(Q=f(B)\). Choose a smooth projective real resolution of its graph,

\[
\widetilde\Gamma
\xrightarrow{p}X,
\qquad
\widetilde\Gamma
\xrightarrow{q}Y.
\]

For every \(y\in\operatorname{int}_{Y(\mathbb R)}Q\),

\[
p\bigl(q^{-1}(y)(\mathbb R)\bigr)\subset B.
\tag{9}
\]

To prove this, choose \(r\in q^{-1}(y)(\mathbb R)\). The common birational isomorphism locus is dense in a real neighborhood of r: the resolved graph is smooth over \(\mathbb R\), and a proper algebraic subset cannot contain a real open neighborhood of a smooth real point. Choose ordinary isomorphism points \(r_j\to r\). For large j, \(q(r_j)\in Q\), because y is an interior point. The unique inverse of \(q(r_j)\) therefore belongs to B, so \(p(r_j)\in B\). Closedness gives \(p(r)\in B\).

Consequently, any real point of the resolved fiber whose source image lies outside B certifies that y is not an interior point. This includes real limits at source indeterminacy points, which cannot lie in B because f is regular on B.

An elementary special case is often easy to check. Suppose an actual fiber contains a real affine line or higher-dimensional affine linear space L, contains a smooth source point, and the positive part of L is bounded in those coordinates. The smooth source locus is dense in L, so one can choose a smooth real point of L outside B. Its graph point has a real lift to a graph resolution chosen to preserve that smooth locus. Equation (9) then proves that y lies on the boundary of Q.

The complex-fiber linearity must be genuine. Merely saying that the positive real fiber is convex, or even that it is a single affine point, does not give this test: (8) is the counterexample.

## Scope for the mixed nine-point section

The middle section in [nine-mixed-section.md](nine-mixed-section.md) has a normal physical-divisor target. Its positive external data, rank constraints, and recovered splitting parameter supply additional structure that is absent from (2). The present example does not refute its positive geometry or any singular-exclusion statement using that structure.

What is ruled out is a shortcut relying only on rational singularities, a no-zero source canonical form, and connected, acyclic, or convex positive real fibers. To apply the real graph-fiber test at a rank-degenerate point, one must exhibit an accessible real direction in the full fiber reaching a nonpositive or indeterminate source point. Alternatively, the separate linear-complex-fiber argument can convert a singleton positive fiber into complex quasi-finiteness. No uniform such certificate for arbitrary higher-corank positroid images is asserted here.
