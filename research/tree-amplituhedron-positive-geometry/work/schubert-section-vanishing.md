# Vanishing on a Schubert linear section

Date: 2026-11-15. Status: current derivation, independent review pending. This supplies canonical-form uniqueness on small-incidence Schubert linear sections, including the new center-weight-two nine-point images. It does not assume that the section has rational singularities.

## Statement

Let $k\geq2$, let $E$ have dimension $k+4$, and let $A\subset E$ have dimension $1\leq a\leq4$. Put

$$
X_A=\{Y\in\operatorname{Gr}(k,E):Y\cap A\ne0\},
\qquad d=\dim X_A=4k+a-5.
$$

Let $Z\subset X_A$ be the scheme intersection of r Plücker hyperplanes which form a regular sequence, with

$$
1\leq r\leq k+2,\qquad r<d.
\tag{1}
$$

Then Z is Cohen–Macaulay and

$$
H^0(Z,\omega_Z)=0.
\tag{2}
$$

Every normal Cohen–Macaulay reduced irreducible component M of Z, of the same dimension, consequently satisfies

$$
H^0(M,\Omega_M^{[d-r]})=0.
\tag{3}
$$

Neither normality nor rational singularities of Z follows merely from this vanishing theorem.

## Incidence resolution and canonical bundle

The Schubert variety $X_A$ is normal with rational singularities. Its standard resolution is

$$
\mu:\widetilde X_A
=\{(\ell,Y):\ell\subset A\cap Y\}\longrightarrow X_A.
$$

Over $b:\widetilde X_A\to\mathbb P(A)$ it is the relative Grassmannian $\operatorname{Gr}(k-1,E/\ell)$. Write h for the base hyperplane class and L for its relative Plücker class. The ambient Plücker class pulls back as

$$
\mu^*H=h+L.
$$

The quotient bundle $E/\ell$ has rank $k+3$ and determinant $\mathcal O(h)$. The relative Grassmannian canonical formula, followed by the base canonical bundle, gives

$$
K_{\widetilde X_A}
=-(k+3)L-(a+k-1)h
=-(k+3)\mu^*H+(4-a)h.
\tag{4}
$$

Thus, for $1\leq j\leq k+2$, the restriction of
$\omega_{\widetilde X_A}(j\mu^*H)$ to a Grassmannian fiber is

$$
\mathcal O_{\operatorname{Gr}(k-1,k+3)}(-(k+3)+j).
\tag{5}
$$

All its cohomology vanishes. For example, Serre duality changes this to the cohomology of the canonical bundle tensored with $\mathcal O(k+3-j)$. Kodaira vanishing kills positive degrees, and the remaining possible section is a negative Plücker twist. This is also the elementary line-bundle case of Bott's theorem.

Relative cohomology and base change therefore imply

$$
H^i(\widetilde X_A,\omega_{\widetilde X_A}(j\mu^*H))=0
\quad\text{for all i and }1\leq j\leq k+2.
\tag{6}
$$

For $j=0$, the Grassmannian bundle has no higher structure-sheaf cohomology, because both its base and its fibers do not. Serre duality gives

$$
H^i(\widetilde X_A,\omega_{\widetilde X_A})=0
\quad(i<d).
\tag{7}
$$

Rational singularities of $X_A$, duality, and the projection formula identify these with the corresponding cohomology of $\omega_{X_A}(jH)$. In particular (6)–(7) hold on $X_A$ itself. This uses the rational singularities of the original Schubert variety, not an unproved property of its section.

## The section

The regular sequence in (1) is also regular on the maximal Cohen–Macaulay canonical module of $X_A$. Its dualizing Koszul complex is exact:

$$
0\longrightarrow\omega_{X_A}
\longrightarrow\omega_{X_A}(H)^{\binom r1}
\longrightarrow\cdots
\longrightarrow\omega_{X_A}(rH)
\longrightarrow i_*\omega_Z
\longrightarrow0.
\tag{8}
$$

All terms with positive twist are acyclic by (6). Consequently

$$
H^0(Z,\omega_Z)\simeq H^r(X_A,\omega_{X_A})=0,
$$

using $r<d$ and (7). This proves (2).

For a same-dimensional Cohen–Macaulay component $j:M\hookrightarrow Z$, finite duality gives

$$
j_*\omega_M=
\mathcal Hom_Z(j_*\mathcal O_M,\omega_Z).
$$

Evaluation at 1 injects this sheaf into $\omega_Z$, so (2) implies $H^0(M,\omega_M)=0$. Normality of M identifies its canonical module with reflexive top forms, proving (3).

The whole section need not be Gorenstein: the argument uses its canonical module and the Cohen–Macaulay regular sequence. This extends the simpler Grassmannian complete-intersection argument in [component-dualizing-vanishing.md](component-dualizing-vanishing.md).

## Nine-point use

For $k=3,a=3,r=2$, $X_A$ has dimension ten and the section has dimension eight. Its resolution has base $\mathbb P^2$, fiber $\operatorname{Gr}(2,6)$, and

$$
K_{\widetilde X_A}=-5h-6L.
$$

The two positive twists in (8) restrict to $\mathcal O(-5)$ and $\mathcal O(-4)$ on the fiber and are acyclic. Therefore every normal Cohen–Macaulay two-hyperplane section in this setting has the required uniqueness of a canonical eight-form.

This is the vanishing input used in [nine-middle-center-two.md](nine-middle-center-two.md). That note proves the separate expected-dimension, reducedness, irreducibility, and normality hypotheses. The present calculation does not replace those geometric checks.
