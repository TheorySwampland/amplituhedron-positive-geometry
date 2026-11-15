# Affine configuration model in corank one

Status: complete elementary reduction, 2026-11-15; independent review pending. This model helps explain the hidden recursive boundary found in [the rank-two experiment](rank-two-experiment.md). It does not prove positive geometry for the corank-one family.

## Configuration quotient

Suppose $n=k+5$ and $Z$ has positive ordered maximal minors. Its kernel has dimension one. After positive row scaling and a target linear change of coordinates, one can arrange

\[
Z=\begin{pmatrix}I_{n-1}\\-a_1\ \cdots\ -a_{n-1}\end{pmatrix},
\qquad a_i=(-1)^{n-i},\quad a_n=1.
\]

Indeed, the kernel coefficients are the alternating signed maximal minors, all nonzero and alternating in sign. Positive row scaling equalizes their absolute values, and the first $n-1$ rows then give the target basis. Positive diagonal scaling is an automorphism of the nonnegative Grassmannian. Thus all positive external matrices in this corank-one family yield isomorphic real pairs.

Choose a $k\times(n-1)$ representative of $Y$ and a lift $C^0$ with $C^0Z=Y$. For instance, take $C^0=[Y\mid0]$. Every lift with this fixed target representative is uniquely

\[
C(u)=C^0+u a^{\mathsf T},\qquad u\in\mathbb R^k.
\]

Define labeled points $p_i=-C^0_i/a_i\in\mathbb R^k$. Then

\[
C_i(u)=a_i(u-p_i).
\tag{1}
\]

A different lift translates all the $p_i$ by the same vector. Changing the basis of $Y$ applies a common invertible linear map. Conversely, an affinely spanning configuration determines the target plane: the $(k+1)$-plane spanned by the rows of

\[
\begin{pmatrix}
a_1&\cdots&a_n\\
a_1p_1&\cdots&a_np_n
\end{pmatrix}
\]

contains the kernel line, and its quotient by that line is $Y$. Thus $Y$ is equivalently an affinely spanning configuration of $n$ labeled points in $\mathbb R^k$ modulo affine transformations. The dimension is $nk-k(k+1)=4k$, as required.

## Convex fiber

For an increasing $k$-subset $T=\{t_1,\ldots,t_k\}$, equation (1) gives

\[
\Delta_T(C(u))=
\left(\prod_{i\in T}a_i\right)
\det(u-p_{t_1},\ldots,u-p_{t_k}).
\tag{2}
\]

The right side is affine-linear in $u$: terms containing $u$ in two columns vanish. If the $k$ points are affinely independent, its zero set is their affine hyperplane. If their affine rank is smaller, the determinant is identically zero.

For an oriented target representative, the positively oriented lifts are therefore exactly an intersection of closed affine half-spaces in $\mathbb R^k$. To decide membership of an unoriented target plane, choose a representative compatible with the positive source orientation, or test the two common signs of the source Plücker coordinates. The [corank-one route](corank-one-route.md) fixes this choice explicitly on a positive pivot chart and places every feasible fiber in a standard simplex.

A loop in the source at label $i$ is equivalent to $u=p_i$. Consequently a loop-containing preimage exists exactly when at least one configuration point lies in the feasible fiber. Feasibility itself does not imply this stronger condition: a convex fiber can have vertices at intersections of its hyperplanes that are not among the $p_i$. The explicit no-loop example in the corank-one route demonstrates this on a physical facet.

## Incidence as affine dependence

Let $I$ be any four-element support, without requiring the physical adjacent-pair pattern, and put $T=[n]\setminus I$, so $|T|=k+1$. Write $L_I=\operatorname{span}\{Z_i:i\in I\}$ and $W=Z^{-1}(Y)$, a $(k+1)$-plane containing the kernel line.

Since $Z$ is injective on the coordinate four-plane $\mathbb R^I$,

\[
\dim(Y\cap L_I)
=\dim(W\cap\mathbb R^I)
=k+1-\operatorname{rank}(W|_T).
\]

The restriction $W|_T$ is represented, up to invertible row operations and nonzero column scaling, by the affine-coordinate matrix with columns $(1,p_t)$. Hence

\[
\boxed{\ \dim(Y\cap L_I)=k-\operatorname{affdim}\{p_t:t\in T\}\ }.
\tag{3}
\]

In particular,

\[
D_I=\left\{\det\begin{pmatrix}
1&\cdots&1\\
p_{t_1}&\cdots&p_{t_{k+1}}
\end{pmatrix}=0\right\}.
\tag{4}
\]

The physical divisors are a distinguished subset of these affine-dependence loci. In the case $(k,n)=(2,7)$ they are fourteen specified triple-collinearity equations. The singular locus of an individual such divisor is the coincidence locus of its three complementary points.

## The hidden recursive boundary in planar coordinates

For $(k,n)=(2,7)$, the pair

\[
D_{1234}\cap D_{2345}
\]

imposes collinearity of $(p_5,p_6,p_7)$ and of $(p_1,p_6,p_7)$. It has two components:

* $B$: $p_6=p_7$;
* $A$: the four points $p_1,p_5,p_6,p_7$ are collinear.

These descriptions follow by separating the cases $p_6=p_7$ and $p_6\ne p_7$. Their closures give the two components. Both have dimension six; their common locus has dimension five and is

\[
p_6=p_7,\qquad p_1,p_5,p_6\text{ collinear}.
\tag{5}
\]

In Grassmannian language, $B=\operatorname{Gr}(2,\operatorname{span}(Z_1,\ldots,Z_5))$, while $A$ is the locus of planes meeting $\operatorname{span}(Z_2,Z_3,Z_4)$. Their common locus is the Schubert incidence divisor on $B$.

The rank-two experiment proves that the positive part of $B$ is exactly the image of $\operatorname{Gr}_{\ge0}(2,5)$ and that (5) is its cyclic $\Delta_{15}=0$ boundary. On $B$, the three physical equations with complementary triples $567$, $167$, and $367$ vanish identically. A generic point of (5) has the same physical vanishing pattern as a generic point of $B$.

The extra boundary equation can instead be supplied by the nonphysical support $\{2,3,4,7\}$: its complementary triple is $156$, so its restriction to $B$ is exactly the second condition in (5). This does not introduce an extra top-level pole of the amplituhedron form. A pole of a residue on $B$ can occur along such a locus because $B$ already arose as one component of an intersection with another component, rather than as an independent top-level ambient divisor.

## Scope of the model

The affine model replaces the corank-one membership problem with feasibility of a convex polytope and turns all four-support incidences into explicit affine determinants. It explains why point coincidences and component intersections need separate treatment from the original physical zero pattern.

It does not establish that all recursive boundaries are affine-matroid strata. Fiber hyperplanes may undergo additional incidence changes, and a full recursive classification still requires the real positive-region structure and singular component geometry. Nor does an affine determinant description by itself give normality or the required residue identities.
