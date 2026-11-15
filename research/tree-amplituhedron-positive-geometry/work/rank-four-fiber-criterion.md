# Fiber and rank-presentation criterion for the rank-four separated source

Research date: 2026-11-15. Status: direct mathematical reduction, independent review pending. The fiber criterion applies to every positroid descendant of

\[
\Pi_0=\{V\in\operatorname{Gr}(4,9):r_V(34)\leq1,\ r_V(789)\leq2\}.
\]

It uses no enumeration of \(\operatorname{Gr}(4,9)\). The presentation criterion below is an exact finite test on the bases of one supplied positroid. It does not assert that all descendants have a disjoint, two-chain, or laminar presentation.

## Fiber criterion

Let M be a rank-four positroid with \(\Pi_M\subset\Pi_0\), let C represent a point of its positive cell, and let Z be a positive \(9\times8\) external matrix. Fix a nonzero vector \(\kappa\in\ker Z^{\mathsf T}\). In row-space notation this means \(\kappa^{\mathsf T}Z=0\). Every lift of a fixed normalized target matrix has the form

\[
C+u\kappa^{\mathsf T},\qquad u\in\mathbb R^4.
\]

The notation \(\ker Z^{\mathsf T}\) identifies \(\kappa\) as a column vector; its transpose is the row relation on the rows of Z.

If M has a loop j, then \(C_j=0\) and preserving this loop forces \(u\kappa_j=0\). All coordinates of \(\kappa\) are nonzero, so the fiber dimension is zero. In this corank-one setting a loop source is also carried isomorphically to its image after deleting any one loop row: the remaining eight external rows are independent.

Suppose henceforth that M is loop-free. Then

\[
L=\operatorname{span}(C_3)=\operatorname{span}(C_4)
\]

is a nonzero line. Define the deficient interval family

\[
\mathcal F_M=
\{J\text{ cyclic interval}:r_M(J)<\min(4,|J|)\}.
\]

The [rank-one update argument](global-obstruction.md#a-concrete-rank-drop-test-in-source-coordinates) and its [all-rank twist formulation](twist-fiber-rigidity.md#corank-one-tree-fiber) give the exact affine direction space

\[
U_M(C)=\bigcap_{J\in\mathcal F_M}\operatorname{span}(C_J).
\tag{1}
\]

Because \(34\in\mathcal F_M\), one has \(U_M(C)\subset L\). A line intersects any vector subspace either in itself or in zero. Moreover,

\[
L\subset\operatorname{span}(C_J)
\quad\Longleftrightarrow\quad
r_M(J\cup\{3\})=r_M(J).
\]

Thus

\[
\boxed{
\dim U_M=
\begin{cases}
1,&3\in\operatorname{cl}_M(J)\text{ for every }J\in\mathcal F_M,\\
0,&3\notin\operatorname{cl}_M(J)\text{ for some }J\in\mathcal F_M.
\end{cases}}
\tag{2}
\]

Every remaining basis inequality is strict near C, so the cell fiber is relatively open in (1) and has the displayed dimension. Since the positive cell is Zariski dense, this is also the generic complex fiber dimension. The test uses only matroid ranks, and is constant throughout the positive cell. No general twist-rank computation is needed once the line constraint 34 is retained.

A complete defining family of essential cyclic-interval rank bounds may replace \(\mathcal F_M\), after appending the redundant condition on 34 if needed. It is essential to test membership in the matroid closure, not membership in the label set: an interval containing 4 already spans \(C_3\), even when it omits label 3. Higher-rank interval flats can likewise contain this line without containing either displayed label.

The formula concerns the fiber of the descendant's own projection. A relative closed-parent fiber at a descendant point uses only parent bounds attained with equality there; deficient descendant intervals whose parent bounds are larger impose no first-order or affine rank-one-update restriction. See [the relative-fiber theorem](twist-fiber-rigidity.md#relative-fiber-on-a-boundary-cell).

## Kernel and cyclic sign

For a positive \(9\times8\) matrix, the cofactor kernel vector is strictly alternating. At rank four, moving the first source column to the end uses the twisted sign \((-1)^{4-1}=-1\). The corresponding external row rotation has sign \((-1)^{8-1}=-1\). Consequently the rotated kernel sequence is

\[
(\kappa_2,\ldots,\kappa_9,-\kappa_1),
\]

which remains strictly alternating, up to an overall scalar. Thus wrapping intervals satisfy the same sign-variation argument as ordinary intervals. One must not replace the rank-four cyclic action by a sign-free rotation.

On a deficient interval J of rank r, the appropriately rotated rank-r row space of \(C_J\) is nonnegative, whereas \(\kappa_J\) has \(|J|-1>r-1\) sign changes. Hence \(\kappa_J\) is outside that row space. This is the precise hypothesis making preservation of the interval rank equivalent to \(u\in\operatorname{span}(C_J)\).

For an arbitrary complex kernel line with all coordinates nonzero, the **generic complex** fiber dimension is still (2), by diagonal-torus transport from the alternating kernel; the diagonal torus preserves every positroid variety. Full support alone does not establish (1) at every untransported source point. For example, if \(C_3=C_4\) and \(\kappa_3=\kappa_4\), their updated columns remain equal for every u, so the condition on 34 does not itself force \(u\in L\). The alternating positive-data hypothesis prevents this exception. The generic all-support assertion is the same torus argument used in [corank-one-normality-route.md](corank-one-normality-route.md#universal-incidence-and-torus-trivialization).

## Exact rank-presentation test

For a supplied rank-four positroid M on nine labels, let \(\mathcal B_M\) be its bases. For any subset \(A\subset[9]\), use its actual matroid rank \(r_M(A)\), and define

\[
N_A=\{B\in\tbinom{[9]}4:|B\cap A|>r_M(A)\}.
\]

No M-basis belongs to \(N_A\). A family \(\mathcal C\) of coordinate rank bounds presents exactly the desired source if and only if

\[
\boxed{
\bigcup_{A\in\mathcal C}N_A
=\tbinom{[9]}4\setminus\mathcal B_M.
}
\tag{3}
\]

Equivalently, its allowed four-subsets are exactly \(\mathcal B_M\). This is a union or equality test on 126-bit masks.

To prove the geometric assertion, the rank bound on A forbids exactly the maximal minors indexed by \(N_A\). If (3) holds, the total forbidden Plücker coordinates are exactly the nonbases of M. Their common zero scheme in the Grassmannian is \(\Pi_M\), by the scheme-theoretic positroid theorem. Conversely, if a four-subset B satisfies all candidate bounds, its coordinate four-plane lies in the rank locus; equality with \(\Pi_M\) therefore requires B to be a basis. Thus (3) prevents accidentally using a larger rank variety with additional components or additional matroids.

Using actual ranks loses no possible presentation. If an exact presentation initially gives a looser numerical bound \(s_A\geq r_M(A)\), tightening it to \(r_M(A)\) still contains every M-basis and cannot add a forbidden basis. The resulting allowed family remains exactly \(\mathcal B_M\). It is enough to consider nontrivial subsets satisfying \(r_M(A)<\min(4,|A|)\); the other masks are empty.

## Structural certificate

Apply the exact coverage condition (3) with the following support restrictions:

* **Disjoint:** the selected nontrivial supports are pairwise disjoint. The resulting matroid is a truncation of a partition matroid, with unrestricted singleton blocks for unused labels. Its rank function is
    \[
    r(S)=\min\!\left(4,\ |S\setminus\cup_iA_i|+\sum_i\min(r_M(A_i),|S\cap A_i|)\right).
    \]
    Equality of this rank function with \(r_M\) is an equivalent certificate. The [disjoint-block theorem](separated-descendant-normality.md) then proves normality and rational singularities of the corank-one image.
* **Two disjoint chains:** the selected supports split into two nested chains whose largest supports are disjoint. Their actual ranks automatically satisfy
    \[
    0\leq r_M(B)-r_M(A)\leq|B\setminus A|\qquad(A\subset B),
    \]
    so the kernel defects \(|A|-r_M(A)\) are nondecreasing. Once (3) holds, all hypotheses of the [two-chain theorem](separated-quiver-extension.md#two-chain-theorem) match.
* **Laminar:** every pair of selected supports is disjoint or one contains the other. Together with (3), this is an exact laminar rank presentation. It is a broader structural certificate; the existing disjoint-block and two-chain image-normality theorems do not automatically cover a general branching laminar family.

These tests admit arbitrary coordinate subsets. Restricting candidates to cyclic intervals gives a useful sufficient recognition procedure but can miss an equivalent presentation using a noninterval support.

## Limit of an essential-interval shape test

A complete essential interval list determines the positroid and therefore contains all information needed in principle. The limitation concerns inspecting the shape of that list without reconstructing or testing the resulting matroid:

* Crossing essential supports do not alone prove the absence of an alternative disjoint, two-chain, or laminar presentation. Redundant bounds, parallel classes, loops, and noninterval flats can yield different equivalent families.
* Conversely, retaining only a conveniently shaped subfamily proves nothing unless it excludes every nonbasis in (3). It can define a larger source than the intended descendant.
* Interval ranks alone do not immediately give the closure test in (2): the set \(J\cup\{3\}\) need not be an interval. Its rank is computed from the full basis mask, or from the matroid reconstructed from the essential data.
* A complete source rank presentation does not identify the positive image's recursive boundary by itself. Contracting facets, regularized real pieces, and full normality hypotheses still enter the existing source-to-image induction.

Accordingly, the catalog should record an exact support/rank witness and its equality of basis masks when assigning a structural class; a failed test of one chosen essential list should be reported only as failure of that presentation search.
