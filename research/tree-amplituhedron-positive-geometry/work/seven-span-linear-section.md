# Seven span linear section

Research date: 2026-11-15. Status: complete intrinsic chart calculation, independent review pending. The threefold

$$
\mathcal B=\{T\in\operatorname{Gr}(3,Q):T\cap A\ne0,\ T\cap B\ne0,\ T\cap C\ne0\}
$$

defined below is integral and normal. It has exactly three singular points, each an ordinary threefold double point. This proves the required regularity in codimension one for the corresponding main crossing component away from the common-core Schubert locus, without using a corank-one source model.

## Configuration and linear section

Let $Q=\mathbb C^5$ have basis $x_1,\ldots,x_5$, and put

$$
A=\langle x_1,x_2\rangle,\qquad
B=\langle x_3,x_4\rangle,\qquad
C=\langle x_5,x_1+x_3\rangle.
$$

These three two-planes are pairwise disjoint and together span $Q$. Under annihilator duality $\operatorname{Gr}(3,Q)\cong\operatorname{Gr}(2,Q^*)$, the incidence conditions are the three Plücker hyperplanes

$$
p_{12}=p_{34}=p_{15}+p_{35}=0.
\tag{1}
$$

For the third condition, restriction of a dual two-plane to the ordered basis $(x_5,x_1+x_3)$ has determinant $-p_{15}-p_{35}$, confirming the stated sign.

Set

$$
a=p_{13},\quad b=p_{14},\quad c=p_{15},\quad
d=p_{23},\quad e=p_{24},\quad f=p_{25},\quad h=-p_{45}.
$$

The five Grassmannian Plücker relations restrict to

$$
I=(ae-bd,\ af-cd,\ bf-ce,\ ah-bc,\ dh-ce)
\subset\mathbb C[a,b,c,d,e,f,h].
\tag{2}
$$

Thus $\mathcal B$ is the projective subscheme of $\mathbb P^6$ defined by (2).

## Complete affine chart cover

The seven standard projective charts have the following exact coordinate presentations. Each row sets its first-column coordinate to one.

| Chart | Eliminated coordinate | Remaining equation |
| --- | --- | --- |
| $a=1$ | $e=bd$, $f=cd$, $h=bc$ | None; coordinates $(b,c,d)$ |
| $b=1$ | $d=ae$, $c=ah$, $f=aeh$ | None; coordinates $(a,e,h)$ |
| $c=1$ | $d=af$, $b=ah$, $e=afh$ | None; coordinates $(a,f,h)$ |
| $d=1$ | $b=ae$, $c=af$, $h=aef$ | None; coordinates $(a,e,f)$ |
| $e=1$ | $a=bd$, $c=bf$ | $dh-bf=0$ in $(b,d,f,h)$ |
| $f=1$ | $a=cd$, $b=ce$ | $dh-ce=0$ in $(c,d,e,h)$ |
| $h=1$ | $a=bc$, $d=ce$ | $bf-ce=0$ in $(b,c,e,f)$ |

These are scheme identities, not merely parametrizations of dense subsets. For example, on $e=1$ the first and third generators of (2) eliminate $a,c$; the fifth becomes $dh-bf$, and each remaining generator is a multiple of that equation. The other rows follow by the displayed substitutions. One exact SymPy calculation verified both ideal containments on all seven new charts.

Each chart is irreducible and reduced. The $a\ne0$ chart is affine three-space; it meets every other chart in a nonempty dense open subset. For the three quadric charts, this follows respectively from $a=bd$, $a=cd$, and $a=bc$. Hence all seven charts belong to the same irreducible reduced threefold.

The first four charts are smooth. Each of the final three charts is the irreducible hypersurface cone $uv-rs=0$ in affine four-space. Its gradient vanishes only at the origin. It is Cohen–Macaulay, and that isolated singularity has codimension three, so Serre's criterion gives normality. The chart cover therefore proves normality of the whole threefold.

## Singular point

The singular points are exactly

$$
[a:b:c:d:e:f:h]=[0:0:0:0:1:0:0],\quad
[0:0:0:0:0:1:0],\quad
[0:0:0:0:0:0:1].
$$

The corresponding primal three-planes are respectively

$$
\langle x_1,x_3,x_5\rangle,\qquad
\langle x_1,x_3,x_4\rangle,\qquad
\langle x_1,x_2,x_3\rangle.
$$

They contain respectively all of $C$, all of $B$, and all of $A$. Their local equations in the table are nondegenerate quadratic forms in four variables, proving the ordinary-double-point assertion. In particular, the singular locus is zero dimensional, stronger than the requested upper bound of one.

## Consequence away from the common core

Let $E=U\oplus Q$ with $\dim U=2$, and consider the triple incidence in $\operatorname{Gr}(3,E)$ defined by meeting $U\oplus A$, $U\oplus B$, and $U\oplus C$. Let

$$
R=\{Y:Y\cap U\ne0\}.
$$

Every three-plane outside $R$ is the graph of a unique map $T\to U$ for a unique $T\in\operatorname{Gr}(3,Q)$. It meets $U\oplus A$ exactly when $T$ meets $A$, and similarly for the other two blocks. Thus the full triple intersection away from $R$ is the total space of the rank-six vector bundle

$$
\operatorname{Hom}(\mathcal S_{\mathcal B},U)\longrightarrow\mathcal B.
$$

It is irreducible of dimension nine and determines the main component $M$ by closure. Its singular locus is the union of the six-dimensional fibers over the three singular points of $\mathcal B$. Consequently $M\setminus R$ is normal, Cohen–Macaulay, and regular in codimension one; its singular locus has codimension three there. Behavior along $M\cap R$ is a separate local contact and linkage calculation.
