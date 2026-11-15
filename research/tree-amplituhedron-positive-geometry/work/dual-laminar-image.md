# Dual laminar image normality

A second uniform class follows from laminar source normality by passing to annihilators. The corank-one image of a source defined by laminar lower bounds on supported intersections is normal with rational singularities. This is different from the direct coordinate-rank image theorem: it uses a fixed full-support hyperplane section and an elementary extension lemma.

Status: new derivation, 2026-11-15; independent review pending. The sole normality input is the laminar source corollary in [laminar-shadow-normality.md](laminar-shadow-normality.md#laminar-source-corollary).

## Statement

Let \(E=\mathbb C^n\), let \(K\subset E\) be a line with all coordinate entries nonzero, and let \(\mathcal L\) be a laminar family of coordinate supports. Prescribe integers \(s_A\), and suppose the reduced source

\[
\Sigma=\{V\in\operatorname{Gr}(k,E):
\dim(V\cap E_A)\geq s_A\text{ for all }A\in\mathcal L\}
\tag{1}
\]

is nonempty. Its reduced corank-one image closure in \(\operatorname{Gr}(k,E/K)\) is irreducible, normal, and has rational singularities.

Equivalently, put \(d=n-k-1\), \(H=K^\perp\subset E^*\), and \(r_A=|A|-s_A\). Under the dual Grassmannian identification, that image is exactly

\[
X_H=\{U\in\operatorname{Gr}(d,H):
\operatorname{rank}(U|_A)\leq r_A\text{ for all }A\in\mathcal L\}.
\tag{2}
\]

Only consistent nonnegative rank bounds need be retained; redundant inequalities can be discarded. The case \(d=0\) is immediate. No positivity assumption or cyclic ordering is needed for the complex theorem.

## One-dimensional augmentation

For any integer \(m\), write

\[
P_m=\{U\in\operatorname{Gr}(m,E^*):
\operatorname{rank}(U|_A)\leq r_A\quad(A\in\mathcal L)\}.
\]

Assume \(P_{d+1}\ne\varnothing\). Every \(U\in P_d\) extends to a \(W\in P_{d+1}\).

Call \(A\) saturated when \(\operatorname{rank}(U|_A)=r_A\), and retain the maximal saturated sets. They are disjoint because the family is laminar. An extending vector must lie in

\[
T_U=\{v\in E^*:v|_A\in U|_A
\text{ for each maximal saturated }A\}.
\tag{3}
\]

These are the only necessary restrictions: a smaller saturated set is contained in a maximal one, whose restriction already enforces it; an unsaturated rank bound can increase by at most one.

Disjointness gives

\[
\dim T_U=n-\sum_{A\text{ maximal saturated}}(|A|-r_A).
\tag{4}
\]

For any \(W_0\in P_{d+1}\), the rank inequality on these disjoint blocks gives

\[
d+1\leq
\sum_A r_A+\left(n-\sum_A|A|\right)=\dim T_U.
\]

Since \(U\subset T_U\), choose \(v\in T_U\setminus U\). Then \(W=U+\mathbb Cv\) has dimension \(d+1\) and obeys every rank bound. This proves the lemma, including all rank degenerations.

## Fixed hyperplane normality

The laminar source theorem makes \(P_d\) irreducible, normal, and rationally singular. Over it form the projective bundle

\[
J=\{(U,H'):U\in P_d,\ U\subset H',\ \dim H'=n-1\}
=\mathbb P((E^*/\mathcal S)^*).
\tag{5}
\]

It inherits the same properties. Restrict to hyperplanes \(H'\) whose defining linear functional has full coordinate support. This is a nonempty open set: a \(W\in P_{d+1}\) intersects a general full-support hyperplane in a member of \(P_d\).

The coordinate torus preserves all laminar rank bounds and acts transitively on the full-support hyperplanes. Normalize the last coefficient of the defining functional to one. A diagonal matrix then identifies the open incidence explicitly with

\[
J^\circ\cong(\mathbb C^*)^{n-1}\times X_{H_0},
\qquad
H_0=\{x_1+\cdots+x_n=0\}.
\tag{6}
\]

It follows that every fixed full-support fiber \(X_H\) is irreducible, normal, and has rational singularities. This is a product descent, not a claim that an arbitrary hyperplane section of a normal variety is normal.

## Equality with the quotient image

Under annihilators, (1) is \(P_{d+1}\), because

\[
\dim(V\cap E_A)=|A|-\operatorname{rank}(V^\perp|_A).
\]

For \(V\) avoiding \(K\), its quotient image has annihilator

\[
U=V^\perp\cap H,
\]

which belongs to (2). This proves one inclusion.

Conversely the augmentation lemma extends every \(U\in P_d\) to some \(W\in P_{d+1}\). Among hyperplanes containing \(U\), those not containing this \(W\) form a dense open subset. Thus pairs \((U,H')\in J^\circ\) admitting a transverse extension \(W\not\subset H'\) are dense in \(J^\circ\).

This condition is invariant under the coordinate torus. Through (6), it is a product with a subset of the fixed fiber. Total density consequently gives density in every fixed full-support fiber. Taking reduced closures proves equality with (2). The normality statement now follows from the preceding section.

The argument deliberately uses density and the explicit torus product; it does not require every special \(U\) to admit an extension transverse to the already fixed \(H\).

## Height-family application and scope

Disjoint supports are laminar. In particular, the image of any nonempty source requiring specified supported subspaces in several disjoint blocks has normal complex closure under a full-support corank-one projection. Three supported-line height families are included, even when their blocks are longer than the pairs treated by [the closed small-support theorem](rank-four-height-recursion.md).

Nested supported-incidence conditions are included as well. For positive external data, the kernel has full coordinate support, so this normality conclusion holds for every positive matrix, without a genericity exception.

This theorem alone does not prove complete positive geometry for a height family with positive-dimensional source fibers. Nor does it assert that every boundary of a dual-laminar source is again dual laminar. Its role is to supply normality for an exact supported-incidence presentation; the closed positive pieces, form residues, and descendant coverage still require their own arguments.
