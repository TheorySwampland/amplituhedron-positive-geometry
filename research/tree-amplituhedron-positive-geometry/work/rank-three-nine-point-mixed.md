# Nine-point mixed phase and core section

**Completion update:** The [closed height theorem](nine-mixed-height.md) now verifies the remaining phase-boundary hypotheses and proves the full mixed phase positive for generic positive data. Earlier reductions and cautions below are retained as the proof route; they are not an outstanding gap in this phase.

Date: 2026-11-15. Scope of the fiber and tiling statements: the rank-three mixed phase with physical support $1256$ and gaps $G=34$, $H=789$, for every positive $9\times7$ matrix Z. Status: exact fiber description and finite closed birational positroid tiling, with unit generic residue normalization; independent review pending. The separate [middle-tile theorem](nine-mixed-middle-recursion.md#complete-generic-middle-tile-theorem) now proves the new tile's full positive geometry for generic positive data. The separate closed height theorem now completes the full phase recursion.

## Result

Let

$$
\Pi=\{C\in\operatorname{Gr}(3,9):r(C_{34})\leq1,\ r(C_{789})\leq1\},
\qquad P=\Phi_Z(\Pi_{\geq0}).
$$

The source has dimension twelve, P has dimension eleven, and its complex closure is the normal physical divisor $D_{1256}\subset\operatorname{Gr}(3,7)$. The generic positive fiber is an interval. Its endpoints are controlled by three core-minor inequalities as well as the three H weights; selecting gap coefficients alone misses valid targets, as proved in [the previous obstruction](rank-three-eight-row-cover-obstruction.md).

There is an exact closed cover

$$
\boxed{P=P_7\cup P_{2345}\cup P_9,}
\tag{1}
$$

where the three source positroid sections are

$$
\Sigma_7=\Pi\cap\{C_7=0\},\quad
\Sigma_{2345}=\Pi\cap\{r(C_{2345})\leq2\},\quad
\Sigma_9=\Pi\cap\{C_9=0\},
\qquad P_*=\Phi_Z((\Sigma_*)_{\geq0}).
$$

Each source section has dimension eleven and maps birationally onto $D_{1256}$. Its positive open cell maps injectively; these three open image pieces are disjoint. The loop-7 and loop-9 pairs are the established eight-point balanced positive geometries. The middle section is a new eleven-dimensional birational positroid image, and is exactly the extra type needed by the counterexample.

An alternative closed tiling uses

$$
\Pi\cap\{r(C_{1234})\leq2\},\qquad
\Pi\cap\{C_8=0\},\qquad
\Pi\cap\{r(C_{3456})\leq2\}.
\tag{2}
$$

Here “tiling” states the finite closed coverage and disjoint birational positive-cell images. It does not presume that an arbitrary closed birational image is already a positive geometry.

## Compression to an established eight-row family

Write

$$
C_3=t,u,\qquad C_4=(1-t)u,\qquad 0\leq t\leq1,
\quad g(t)=tZ_3+(1-t)Z_4.
$$

The effective eight external rows

$$
R(t)=(Z_1,Z_2,g(t),Z_5,Z_6,Z_7,Z_8,Z_9)
\tag{3}
$$

are strictly positive for every $t\in[0,1]$, by Cauchy–Binet and positivity of the original ordered seven-minors. After contracting the G pair, the source is exactly the H1 source on these eight rows, with its last three columns parallel. Its closed positive geometry, three-section fiber triangulation and unit source factor are established in [the H1 theorem](rank-three-height-boundary.md) and [the height-form calculation](rank-three-height-form.md).

The H1 six-ray coefficient order is its three internal height coordinates followed by H weights at $7,8,9$. Its even-ray sections are precisely the middle height equation, loop 7, and loop 9. The middle height equation is the compressed core minor $\Delta_{234}=0$, equivalent to $r(C_{2345})\leq2$. This proves (1) fiber by fiber for every closed compressed source point. If $C_3=C_4=0$, choose any t; the same argument still supplies a closed section image. Thus coverage is genuinely closed, not merely a statement on a generic dense set. The complementary odd-ray triangulation gives (2).

The retained [section proof](nine-mixed-section.md) gives this construction and its unit form interpretation directly. The next two sections describe the entire generic fiber and explain why these particular sections are globally the same endpoints.

## An affine line containing the entire generic fiber

Put $L=L_{1256}$ and suppose $\dim(Y\cap L)=1$, so $Y+L$ is a six-plane. Let $\eta$ annihilate it. At a mixed phase point with both G columns nonzero, $\eta(Z_3)$ and $\eta(Z_4)$ have opposite signs and determine the unique positive G ratio

$$
\gamma_3+\gamma_4=1,\qquad
g=\gamma_3Z_3+\gamma_4Z_4,\qquad \eta(g)=0.
$$

Let $E_0=\operatorname{span}(Z_1,Z_2,g,Z_5,Z_6)$, of dimension five. The H combinations lying in $Y+L$ form a projective line. Projection to $(Y+L)/E_0$ is a nonzero linear functional on that line. It never vanishes on a nonzero nonnegative H combination: otherwise that combination would have the same quotient direction modulo L as the positive G combination, contradicting the positive rank-three kernel variation bound. Normalize this functional to one. The H weights then run in an affine line, and the core H column v is fixed by the projection of a fixed target matrix Y to the one-dimensional quotient.

There is a unique vector $b\in\ker Z^{\mathsf T}$ with

$$
b_3=\gamma_3,\qquad b_4=\gamma_4.
\tag{4}
$$

Indeed, the projection of the two-dimensional external kernel to coordinates $3,4$ is invertible because the other seven external rows are independent. The entire fixed-target mixed fiber in this chart is

$$
\boxed{C(\tau)=C+\tau v b^{\mathsf T}.}
\tag{5}
$$

To verify completeness, any other lift has the same g ratio. After the preceding H normalization it has the same v, and its change in H weights changes the four anchor columns and the compressed G column only by multiples of v. The difference is therefore $v b'^{\mathsf T}$, where $b'\in\ker Z^{\mathsf T}$ and $b'_4/b'_3=\gamma_4/\gamma_3$. This one-dimensional kernel condition gives (5).

Equivalently, if $h$ is the effective H row, express it in the frame $(Z_1,Z_2,g,Z_5,Z_6,h_0)$. The frame differs from the reference frame only in its last row. Its inverse changes the first five core columns by multiples of the last core column. Every core maximal minor is consequently affine in the normalized H-line parameter. Thus the generic complex projection is an affine-line bundle over the open target locus under consideration.

All closed positivity inequalities in (5) are affine, since a rank-one update contributes at most one changed column to a maximal minor. The positive fiber is therefore a compact interval in this affine chart. Compactness also follows from normalizing the positive H-weight segment by a linear functional positive on its entire projective closure. This description concerns the indicated regular target locus; more degenerate closed fibers need not have this one-dimensional description.

## Fixed endpoint sign and exact interval

The external kernel has the variation property that every nonzero vector has at least seven ordinary sign changes. Since $b_3,b_4$ in (4) are both positive, this forces every entry of b to be nonzero and gives

$$
\operatorname{sgn}b=(+,-,+,+,-,+,-,+,-).
\tag{6}
$$

A zero outside the G pair would leave at most six changes after removing zeros; a zero in the G pair would force both to vanish, contrary to independence of the other seven rows.

Use core labels $(1,2,G,5,6,H)=(1,2,3,4,5,6)$, and write its minors as $\Delta_{ijk}$. In (5), the core changes by

$$
K(\tau)=K+\tau v\,(b_1,b_2,1,b_5,b_6,0).
$$

All minors containing H are constant. The three remaining cyclic core minors have derivatives $A,-B,C_0$, where

$$
\begin{aligned}
A&=b_1\Delta_{236}-b_2\Delta_{136}+\Delta_{126}>0,\\
B&=-b_2\Delta_{346}+\Delta_{246}-b_5\Delta_{236}>0,\\
C_0&=\Delta_{456}-b_5\Delta_{356}+b_6\Delta_{346}>0.
\end{aligned}
\tag{7}
$$

These signs follow term by term from (6) and positivity of the displayed H-containing minors. Write the original H weights as $\lambda_7,\lambda_8,\lambda_9>0$. Their derivatives are $b_7<0,b_8>0,b_9<0$.

For a starting point in the full positive source cell, the complete positive fiber is exactly

$$
\begin{aligned}
\tau_-&=\max\left\{-\frac{\lambda_8}{b_8},
-\frac{\Delta_{123}}A,-\frac{\Delta_{345}}{C_0}\right\},\\
\tau_+&=\min\left\{\frac{\lambda_7}{-b_7},
\frac{\lambda_9}{-b_9},\frac{\Delta_{234}}B\right\},
\qquad \tau_-\leq\tau\leq\tau_+.
\end{aligned}
\tag{8}
$$

The six displayed inequalities are necessary. They are also sufficient along this line. Starting at the positive source, a first exit from the nonnegative Grassmannian would lie on its boundary. In a nonnegative Grassmannian, positivity of every cyclic consecutive maximal minor characterizes the top positroid cell; hence no noncyclic maximal minor can vanish first while all cyclic minors remain positive. The three H-containing cyclic minors stay positive, and the other three are precisely those in (8). The splitting weights likewise remain positive before their displayed bounds. Continuity includes the two endpoints.

Thus the upper endpoint always lies on one of $C_7=0$, $C_9=0$, or $\Delta_{234}=0$, and the lower endpoint always lies on one of $C_8=0$, $\Delta_{123}=0$, or $\Delta_{345}=0$. A generic endpoint has exactly one active condition. At a point of the positive open cell of a chosen section, (7) or (6) gives a nonzero transverse fiber derivative, so that section maps injectively and birationally. Two distinct upper sections cannot contain positive open lifts of the same target: that would give two distinct upper endpoints of one interval. The same holds for the lower sections.

The previously computed example has an upper endpoint on $\Delta_{234}=0$ and a lower endpoint on $\Delta_{345}=0$. Formula (8) explains that example without re-running it and replaces the failed sparse-gap rule by a fixed set of core-minor sections.

## Unit form and generic boundary normalization

Parallel splitting of the G column gives the exact source canonical factor

$$
\Omega_\Pi=\frac{dt}{t(1-t)}\wedge\Omega_{\Pi_{\mathrm{H1}}}.
$$

The established H1 factorization then gives, with the compatible orientation,

$$
\Omega_\Pi=
\frac{dt}{t(1-t)}\wedge
\Omega_{\operatorname{Gr}_{\geq0}(2,5)}(T)\wedge\Omega_{\Delta^5}(w).
\tag{9}
$$

Taking the three upper coefficient residues and transporting them through their birational maps gives the rational eleven-form

$$
\eta_M=(\Phi_Z)_*\Omega_{\Sigma_7}
+(\Phi_Z)_*\Omega_{\Sigma_{2345}}
+(\Phi_Z)_*\Omega_{\Sigma_9}
=\frac{dt}{t(1-t)}\wedge
\Omega_{\operatorname{Gr}_{\geq0}(2,5)}(T)\wedge
\Omega_{C_{6,4}(Q(T,t))}.
\tag{10}
$$

Every summand has coefficient one. The lower tiling gives the same rational form by the complementary simplex triangulation of each positive cyclic-polytope fiber. The identity holds on a positive Zariski-dense set and hence is an identity of rational forms.

There is no arbitrary residue weight at an endpoint: each section form is the unit source positroid residue of (9). At a generic interface where two upper constraints become active, the two transported boundary residues cancel with opposite induced orientations; this is the usual simplex-triangulation cancellation, equally visible in the two possible orders of source residues. At a generic phase boundary where an upper and a lower constraint meet and the interval collapses, exactly one upper section contributes, with its unit source-face residue. The source-to-image valuation has degree one on these noncollapsed faces, so no ramification multiplicity is introduced. The parameter endpoints $t=0,1$ have the unit H1 forms under the positive eight-row configurations (3).

These statements establish the birational tiling and generic rational normalization. The [middle-tile theorem](nine-mixed-middle-recursion.md#complete-generic-middle-tile-theorem) now completes all three tiles on one common generic positive external-data set. The exact finite construction therefore gives a closed cover by three proved positive geometries. It does not by itself prove that every recursively regularized phase boundary union is a positive geometry; the [gluing caution](codimension-three-gluing-obstruction.md) rules out that inference in general. A direct height/product recursion can use the established tile descendants to handle surviving collapsed-height faces, but must still classify its full-height boundary family and contractions. Those obligations are separate from the theorem proved here.
