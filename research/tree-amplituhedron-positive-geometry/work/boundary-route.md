# Boundary route

Research date: 2026-11-15. Status: partial reduction; the specified proposition remains unresolved by this route. The elementary deductions below have complete arguments here, but have not received a separate independent review.

## Source baseline

The source definition requires every recursive boundary pair to be positive, including nonzero forms and oriented unit residues at points. A tiling by positive geometries implies only pseudo-positivity without an additional exclusion of null boundary components; see [Arkani-Hamed–Bai–Lam, §3](../input/arxiv-1703.04541v2/source/positive.tex), especially `eq:triangulationclaim`. The general pushforward assertion in §4 is explicitly a heuristic, whose argument assumes compatible maps on boundaries after resolving indeterminacy.

A useful additional primary source is [Even-Zohar et al., *A cluster of results on amplituhedron tiles*, arXiv:2402.15568v1, §7](https://arxiv.org/html/2402.15568v1#S7). Proposition 7.14 expresses each BCFW candidate form as a wedge of rational logarithmic differentials of coordinate-functionary ratios. Proposition 7.16 gives a cluster-coordinate version for standard tiles. Conjecture 7.11 separately asserts that these are canonical forms of positive geometries. Thus the explicit formulas do not themselves establish the conjecture. This also agrees with [Krovi–Tessler, §2.2.4](../input/arxiv-2608.28561v1/source/Reflected_Lagrangian.tex).

The known formula can be written, with a tile-dependent orientation sign, as

$$
\omega_T=\bigwedge_{i=1}^{k}\left(
d\log\frac{\beta_i}{\alpha_i}\wedge
d\log\frac{\gamma_i}{\alpha_i}\wedge
d\log\frac{\delta_i}{\alpha_i}\wedge
d\log\frac{\varepsilon_i}{\alpha_i}\right).
$$

The rational functions here are on $X=\operatorname{Gr}_{\mathbb C}(k,k+4)$; their coefficients depend on the fixed external data. Let $\omega=\sum_T\epsilon_T\omega_T$ denote the associated oriented BCFW candidate sum, with $\epsilon_T\in\{1,-1\}$.

## Logarithmic residue lemma

**Lemma.** Let $X$ be a smooth complex variety of dimension $d$, and let $f_1,\ldots,f_d\in\mathbb C(X)^\times$. Then

$$
\eta=d\log f_1\wedge\cdots\wedge d\log f_d
$$

has at most a simple pole along every prime divisor. The same is true on any smooth birational model of $X$. Its residue along a prime divisor is an integer linear combination of wedges of logarithmic differentials of rational functions on that divisor. The conclusion persists under iterated residues, taking a normalization when required.

**Proof.** At the generic point of a prime divisor $D$, choose a uniformizer $t$ and write $f_i=t^{a_i}u_i$, where $a_i\in\mathbb Z$ and each $u_i$ is a unit. Then

$$
d\log f_i=a_i\frac{dt}{t}+d\log u_i.
$$

Every term containing two copies of $dt/t$ vanishes. All remaining coefficients are regular near the generic point except for a possible single factor $1/t$. With the Arkani-Hamed–Bai–Lam convention placing the normal differential last, the residue is

$$
\operatorname{Res}_{D}\eta
=\sum_{j=1}^{d}(-1)^{d-j}a_j
\bigwedge_{i\ne j}d\log\overline{u_i}.
$$

The bars denote restrictions to $D$. The argument applies to rational functions on every smooth birational model, and then inductively to the residue functions. This proves the assertions.

**Consequence for the research problem.** The BCFW candidate sum has at most simple divisorial poles. Its iterated divisorial residues are integer linear combinations of logarithmic forms, and any complete residue to a point is an integer. These conclusions do not require positive-geometry axioms for the image tiles. They do not identify the pole support, prove nonzero boundary residues, or force the final integer to be $\pm1$.

This narrows the form calculation: higher pole order is not an independent obstruction for these explicit rational candidates. The meaningful checks are cancellation of poles outside the actual boundary and the value of recursively restricted forms on actual boundary branches.

At a transverse complete flag with local coordinates $t_1,\ldots,t_d$, if

$$
f_i=u_i\prod_{j=1}^d t_j^{a_{ij}},
\qquad u_i\text{ a unit at the final point},
$$

then the complete residue is $\pm\det(a_{ij})$, with the sign determined by the residue order. This follows by expanding the wedge; any term involving a $d\log u_i$ lacks at least one logarithmic normal factor. For a BCFW sum, the corresponding value is a signed sum of these determinants. This supplies an exact integer test at a flag, but establishing that all admissible flags yield unit values remains a substantive task.

## Failure of a naive birational argument

A rational parametrization of the interior, even with a nonzero logarithmic top form, does not by itself prove the strict recursive axioms. The following elementary modification illustrates the missing condition.

Let $P\subset\mathbb P^2(\mathbb R)$ be the triangle with affine interior $x>0$, $y>0$, $x+y<1$. Blow up the point $p=(0,1/2)$ in the relative interior of its edge $x=0$. On the open triangle the inverse of the blowdown is a rational isomorphism. Let $P'$ be the closure of this lifted open triangle and $E$ the exceptional curve.

Every real tangent direction at $p$ is a limit of directions from $x>0$, because projectivization identifies opposite vectors. Consequently $P'\cap E=E(\mathbb R)\cong\mathbb P^1(\mathbb R)$. It is a real boundary curve. However, an entire real projective line has no zero-dimensional boundary and cannot be a strict one-dimensional positive geometry: a rational one-form without poles on $\mathbb P^1$ must be zero.

The form calculation displays the failure directly. Up to orientation, the triangle form is

$$
\Omega_P=\frac{dx\wedge dy}{x y(1-x-y)}.
$$

In the blowup chart $x=t$, $y=1/2+tu$, its pullback is

$$
\frac{dt\wedge du}{(1/2+tu)(1/2-t-tu)},
$$

which is regular along $E=\{t=0\}$ and has zero residue there.

This example is only a counterexample to *automatic preservation of strict positive geometry by a birational interior identification*. It is not asserted here to be a pseudo-positive pair satisfying all Appendix A assumptions. Near the tangent direction to $x=0$, the alternate blowup chart has the region described locally by $sv\geq0$, and the boundary chart and induced orientation conditions need care. Either such a technical condition fails, or the exceptional boundary is null; neither outcome yields the desired strict geometry.

For amplituhedron tiles, one therefore needs control of boundary limits of the inverse coordinate map, not just its rationality and interior bijectivity. The example is not an amplituhedron counterexample.

## Positroid support reduction

This section develops the parent investigation's Cauchy–Binet support observation into a finite image problem. Let $I_1,\ldots,I_r$ be physical four-element supports, with cyclic signs fixed so that each physical bracket expands with nonnegative coefficients on the nonnegative Grassmannian. For $I=\{i,i+1,j,j+1\}$ the expansion has the form

$$
b_I(CZ)=\sum_{\substack{B\in\binom{[n]}k\\B\cap I=\varnothing}}
c_{B,I}(Z)\Delta_B(C),\qquad c_{B,I}(Z)>0.
$$

Thus a positroid cell $S_M$, with matroid basis set $\mathcal B(M)$, lies in the common preimage of $b_{I_1}=\cdots=b_{I_r}=0$ exactly when

$$
B\cap I_a\ne\varnothing\quad
\text{for every }B\in\mathcal B(M)\text{ and every }a.
$$

Because the bracket is a sum of nonnegative terms, it cannot vanish on only a proper subset of a positroid cell: either every basis avoids the forbidden pattern, or it is strictly positive throughout that cell. Hence the common real intersection is exactly the finite union

$$
\mathcal A\cap\bigcap_a D_{I_a}
=\bigcup_{M\text{ satisfying the basis condition}}\Phi_Z(S_M).
$$

There are no existential sign choices in this reduction. It separates the relevant real image locus from arbitrary complex components of $\bigcap_aD_{I_a}$.

For an admissible cell choose a rational positive parametrization $C_M(t)$, with $t\in\mathbb R_{>0}^{\dim S_M}$. The dimension of $\Phi_Z(S_M)$ equals the generic Jacobian rank of $t\mapsto\operatorname{rowspan}(C_M(t)Z)$. Indeed, a nonzero rational minor cannot vanish on an open positive orthant, so its algebraic generic rank is achieved on a dense real positive subset; the constant-rank theorem and semialgebraic dimension give the equality. The Zariski closure of the whole common intersection is the union of the image closures of these finitely many cells, and its irreducible components are the maximal ones under inclusion.

This gives a concrete approach to locating real algebraic components: enumerate admissible positroids, compute generic image rank, and eliminate containments among their image closures. It does **not** prove that every recursive boundary is obtained simply by adding another top-level physical bracket. Projection critical values, singular loci, normalization branches, and boundaries internal to a facet region still require analysis. A source cell's codimension also need not equal that of its image.

## Next step

The promising constructive target is a boundary-compatible description of the rational BCFW inverse on the image strata selected above. For each actual normalized boundary branch, it should specify which positive coordinate limits occur, the induced residue form, and whether any component is null. The logarithmic residue lemma makes these calculations algebraic and integral once the correct real branch is known.

For uniqueness one must also establish the absence of holomorphic top forms under the applicable singular-boundary convention. Smooth rationality suffices; bare rationality of an arbitrary singular image variety should not be substituted for the necessary extension statement. The ambient Grassmannian has no such ambiguity, but lower boundary varieties need their own argument.

No claim here supplies the required Zariski-open set for all $(n,k)$, resolves the recursive boundary classification, or determines the truth of the general proposition.
