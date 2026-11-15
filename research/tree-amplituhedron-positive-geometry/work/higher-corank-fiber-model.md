# Higher-corank fiber structure and interior failure

Status: complete derivation of the consequences below, 2026-11-15; independent review pending. The exact positive-data witness and executable certificate are in [higher-corank-fiber.md](higher-corank-fiber.md) and its script. This note explains the tensor mechanism, proves that the closed image has a boundary point reached from the positive source cell, and gives a universal two-positive-sheet construction. None of these statements disproves positive geometry of the full amplituhedron.

## Tangent tensor model

Let \(C\in\operatorname{Gr}_{\geq0}(3,9)\) lie in an open positroid cell, and let the columns of \(A\in\mathbb R^{9\times2}\) span the kernel of a positive \(9\times7\) matrix Z. On a fixed target-frame chart, every infinitesimal lift with unchanged target is

\[
\delta C=UA^{\mathsf T},\qquad U\in\operatorname{Mat}_{3\times2}.
\]

For a cyclic interval J of source rank \(r_J\), set

\[
N_J=(\operatorname{colspan}C_J)^\perp,
\qquad W_J=A_J^{\mathsf T}(\ker C_J)\subset\mathbb R^2.
\]

The tangent condition for its determinantal rank bound is

\[
\lambda^{\mathsf T}Uw=0
\quad\text{for every }\lambda\in N_J,\ w\in W_J.
\]

Therefore the differential fiber dimension on the open positroid cell is

\[
\boxed{\ 6-\dim\sum_J N_J\otimes W_J\ }.
\tag{1}
\]

This is an equality: the cyclic-interval rank conditions define the positroid scheme, and at a point of its open smooth cell their determinantal linearizations give its tangent space. In corank one the second tensor factor is scalar. In corank two its direction can depend on the continuous source parameters, so a matroidal count of the normal spans alone no longer controls the rank.

## Four parallel pairs

Work first with a positive \(8\times6\) matrix Q, and choose its kernel rows in the form

\[
a_i=(-1)^i\alpha_i(1,s_i),\qquad
\alpha_i>0,\quad s_1<\cdots<s_8.
\tag{2}
\]

The positive-kernel duality used in the main note supplies this form. Let \(\Pi\subset\operatorname{Gr}(2,8)\) be the positroid with the four parallel pairs \((12),(34),(56),(78)\). Its dimension is eight. Put

\[
d_r=s_{2r}-s_{2r-1}>0,
\qquad\sigma_r=\frac{s_{2r-1}+s_{2r}}2,
\]

and choose the positive source matrix

\[
C_i=\alpha_i\frac{d_r}{2}(1,\sigma_r)^{\mathsf T},
\qquad i\in\{2r-1,2r\}.
\tag{3}
\]

All cross-pair minors are strictly positive because the \(\sigma_r\) are strictly ordered; precisely the four within-pair minors vanish.

Every ordinary lift of the fixed target representative is \(C+XA^{\mathsf T}\), where

\[
X=\begin{pmatrix}x&y\\z&w\end{pmatrix},\qquad h=\det X.
\]

The determinant on pair r, divided by the nonzero factor \(\alpha_{2r-1}\alpha_{2r}d_r\), is

\[
p(\sigma_r),\qquad
p(t)=-yt^2+(w-x)t+z-h.
\tag{4}
\]

Three distinct values of \(\sigma_r\) already force this quadratic to vanish identically. Hence the entire ordinary complex fiber is

\[
y=0,\qquad w=x,\qquad z=x^2,
\qquad
X_\lambda=\begin{pmatrix}\lambda&0\\\lambda^2&\lambda\end{pmatrix}.
\tag{5}
\]

This is a smooth parabola, not merely a nonzero differential kernel. Its source columns are exactly

\[
(C+X_\lambda A^{\mathsf T})_i
=\alpha_i\left(\frac{d_r}{2}+(-1)^i\lambda\right)
(1,\sigma_r+\lambda)^{\mathsf T}.
\tag{6}
\]

Thus the positive open fiber is

\[
|\lambda|<\frac12\min_r d_r,
\]

and its positive closed fiber is the corresponding closed interval on the parabola. These bounds are exact. Across different pairs every minor is a positive factor times the product of their displayed coefficients. Each pair has coefficient sum \(d_r>0\), so nonnegativity of all cross-pair minors forces every coefficient to be nonnegative.

The positive fiber is not convex in the affine lift coordinates. A nonconstant convex one-dimensional smooth subset would lie in an affine line, whereas (5) has a nonzero quadratic coordinate. Equivalently, midpoints of two nearby distinct points of (5) do not satisfy \(z=x^2\).

## An explicit missing target direction

The same model proves that the image of the positive open source cell need not be open in its complex image closure, and need not lie in the interior of its own closed positive image.

Perturb both columns of the fourth pair in opposite vertical directions:

\[
C^{\varepsilon}_7=C_7+\varepsilon\alpha_7e_2,
\qquad
C^{\varepsilon}_8=C_8-\varepsilon\alpha_8e_2,
\tag{7}
\]

leaving the other six columns unchanged. Put \(Y_\varepsilon=\operatorname{rowspan}(C^{\varepsilon}Q)\). Its rank is two for sufficiently small \(\varepsilon\), and \(Y_\varepsilon\to Y_0\).

Any ordinary preimage of this target in \(\Pi\) would have a representative \(C^{\varepsilon}+XA^{\mathsf T}\). The first three pair equations are unchanged, so (4) forces \(X=X_\lambda\). On this parabola, the fourth determinant becomes the exact constant

\[
\det\bigl((C^{\varepsilon}+X_\lambda A^{\mathsf T})_7,
(C^{\varepsilon}+X_\lambda A^{\mathsf T})_8\bigr)
=-\varepsilon\alpha_7\alpha_8d_4.
\tag{8}
\]

The quadratic perturbation term vanishes because both perturbing vectors are vertical. Therefore, for every nonzero sufficiently small \(\varepsilon\), the target has **no preimage anywhere in the ordinary complex projection domain of the closed positroid variety**. In particular it has no nonnegative preimage in that variety; positivity excludes projection indeterminacy on the entire closed nonnegative Grassmannian.

The complex image closure is the whole \(\operatorname{Gr}(2,6)\). For example, perturb only the fourth pair's source slope in (3), retaining its positive coefficients. The first three linearized pair constraints force a tangent lift to be a scalar identity matrix; the changed fourth slope forces that scalar to be zero. The differential therefore has full rank eight at a nearby positive source point, proving dominance. Hence the missing targets (7) are points of the same complex image closure approaching \(Y_0\).

Let \(P=\Phi_Q(\Pi_{\geq0})\), which is compact. Equation (8) proves

\[
Y_0\in\Phi_Q(\Pi_{>0})\cap\partial P.
\tag{9}
\]

Thus both the corank-one open-cell-image assertion and its equality with the interior of the compact image fail in this higher-corank example. This is stronger than merely observing that a Jacobian has smaller rank at one point.

The point \(Y_0\) is nevertheless an interior point of the **full** rank-two amplituhedron. Every physical four-support has a four-label complement, which cannot fit inside one of the two-label parallel classes in (3). Its Cauchy–Binet physical bracket is therefore strictly positive. The established physical-boundary description excludes \(Y_0\) from the boundary of the full amplituhedron. Consequently, for sufficiently small \(\varepsilon\), the missing targets can also be taken inside that full amplituhedron. The failure concerns this particular positroid-cell image, not the already established rank-two amplituhedron geometry.

## Generic degree two with two positive lifts

The example is not birational, which is relevant when considering possible repairs restricted to birational source cells. A direct construction shows that its generic ordinary projection degree is two and that both lifts can be positive.

Choose \(c_1=c_2=c_3=1\), \(c_4=2\), put \(p_r=c_rd_r/2\), and take \(0<\lambda<\min_r p_r\). Define

\[
\widehat C_i=\alpha_i p_r(1,\sigma_r-\lambda/c_r)^{\mathsf T}.
\]

Then

\[
\widehat C'=\widehat C+\lambda I_2A^{\mathsf T}
\]

has pair directions \((1,\sigma_r)\) and coefficients

\[
\alpha_{2r-1}(p_r-\lambda),\qquad
\alpha_{2r}(p_r+\lambda).
\]

Both matrices are in the same positive cell and have the same target. They represent distinct source planes: the projective transformation matching the first three pair directions is the translation by \(\lambda\), which does not match the fourth shift \(\lambda/2\).

The differential at \(\widehat C\) has full rank. Its first three pair constraints uniquely prescribe that same projective translation for any nonzero tangent matrix; the fourth is incompatible. A rank-one tangent matrix cannot match four distinct projective source and kernel directions either. In the affine fiber based at \(\widehat C\), solving the four linear equations gives \(X=hI_2/\lambda\), because the nonzero solution is \(X=\lambda I_2\), \(h=\lambda^2\). The remaining equation is \(h=h^2/\lambda^2\), whose two roots are simple. Thus both positive branches persist over an open set of targets.

Finally, all four pair equations for a general source lift are linear in the five variables \((x,y,z,w,h)\), with the single nonlinear relation \(h=xw-yz\). On the full-linear-rank locus their common solution is an affine line intersected with this quadratic graph, so it has at most two ordinary solutions. The displayed distinct positive solutions and full differential rank show that the generic degree is exactly two.

This linear-space/quadric description also explains the special fiber: at (3), the four lifted equations have only three independent rows, so the line becomes a plane and its intersection with the quadratic graph is the conic (5).

## Embedding into k=3, n=9

For any positive \(9\times7\) matrix Z, project the first eight rows modulo \(Z_9\). The quotient matrix Q is positive of size \(8\times6\): append \(Z_9\) to each ordered quotient six-minor. Add the coordinate coloop 9 to the rank-two source plane above:

\[
V=T\oplus\mathbb R e_9\in\operatorname{Gr}_{\geq0}(3,9).
\]

Its target contains \(Z_9\), and quotienting by that line identifies its source-cell image and every fiber with the rank-two construction. Its complex image closure is the smooth eight-dimensional variety

\[
\{Y\in\operatorname{Gr}(3,7):Z_9\subset Y\}
\cong\operatorname{Gr}(2,6).
\]

Thus differential and actual positive fiber dimension jump, affine convexity fails, and the open-cell image can meet the boundary of its own compact image for every positive external datum in the \((3,9,4)\) family. These conclusions invalidate the corresponding corank-one proof mechanisms beyond corank one. They do not rule out a theorem restricted to birational cells, and they do not constitute a counterexample to the specified full-amplituhedron positive-geometry proposition.
