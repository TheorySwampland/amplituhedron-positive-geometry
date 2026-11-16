# Parallel-block fibers and nine-point middle admissibility

Research date: 2026-11-15. Status: complete uniform fiber and real-admissibility derivation; independent review pending. The argument applies in arbitrary rank and arbitrary external corank. The nine-point mixed middle tile and all its positroid descendants are the corank-two application.

## Uniform theorem

Let \(Z\in\mathbb R^{n\times(k+4)}\) have positive ordered maximal minors, and put

\[
c=n-k-4\geq1.
\]

Let H be a cyclic interval of \(c+1\) labels. Let \(\Pi\subset\operatorname{Gr}(k,n)\) be any positroid variety satisfying

\[
r(C_H)\leq1
\tag{1}
\]

identically. Write \(B=\Pi_{\geq0}\), \(S=\Pi_{>0}\), and \(Q=\Phi_Z(B)\).

**Fiber theorem.** Every closed positive fiber over Q is a compact convex polytope in an appropriate projective or affine Plücker chart. If the H block is nonzero in one positive lift, the entire ordinary complex fiber is a reduced affine-linear space in fixed-target lift coordinates, of dimension at most c. Its projective Plücker closure is linear. If the H block vanishes in a positive lift, it vanishes in every positive lift and the positive fiber is a singleton.

**Admissibility theorem.** If \(\Phi_Z|_\Pi\) is birational onto its normal reduced image closure W, then

\[
\operatorname{Int}_{W(\mathbb R)}Q
\subset W_{\mathrm{reg}}(\mathbb R).
\tag{2}
\]

More precisely, the interior consists exactly of the targets whose positive fiber is one point of S. Also

\[
\partial Q=\Phi_Z(B\setminus S).
\tag{3}
\]

These assertions allow positive-dimensional fibers that meet S; such fibers necessarily also meet the source boundary and map to target boundary points. The theorem does **not** assert \(\Phi_Z(S)=\operatorname{Int}Q\).

The rank-one block condition persists on every positroid descendant. Thus every normal birational descendant image in this structural class automatically satisfies the real-interior hypothesis of [the arbitrary-corank birational criterion](higher-corank-birational.md).

## A one-sign circuit on the block

Choose a real \(c\times n\) matrix A spanning the left kernel of Z:

\[
AZ=0.
\]

Complementary-minor duality says that, after one overall orientation choice, the matrix with columns

\[
B_i=(-1)^i A_i
\]

has positive ordered c-minors. In particular every c columns of A are independent.

After the simultaneous positive cyclic rotation of source and external data, take
\(H=(s,s+1,\ldots,s+c)\) without wrap. The two cyclic twists agree because the source sign \((-1)^{k-1}\) and external sign \((-1)^{k+3}\) are equal. Define the circuit of \(A_H\), with local indices \(j=0,\ldots,c\), by

\[
r_j=(-1)^j\det A_{H\setminus\{s+j\}}.
\tag{4}
\]

Every entry is nonzero. If \(S_H=\sum_{i\in H}i\), its sign is

\[
(-1)^{j+S_H-(s+j)}=(-1)^{S_H-s},
\]

independent of j. Multiplying the circuit by that common sign gives

\[
A_Hr=0,\qquad r_j>0\ \text{for all }j.
\tag{5}
\]

The one-dimensional kernel and the strict signs in (5) hold for every positive Z, not just generic external data.

Extend r by zero outside H to a vector \(\widetilde r\in\mathbb R^n\). Since \(A\widetilde r=0\), there is a unique target vector \(z_H\in\mathbb R^{k+4}\) such that

\[
Zz_H=\widetilde r.
\tag{6}
\]

For a fixed target frame \(M=CZ\), the vector

\[
h=C_Hr=C\widetilde r=M z_H
\tag{7}
\]

is therefore target-determined in that frame. Changing the target row frame changes h covariantly and does not change whether it vanishes or which source-column line it specifies.

## Positive meaning of h

In a nonnegative rank-k source matrix, the nonzero columns of a consecutive rank-one block are nonnegative multiples of a common nonzero vector. To see the signs, choose a nonzero maximal minor containing one block column; replacing it by another nonzero block column does not change its ordered position relative to the other chosen columns, since no second column of the rank-one block can occur in that minor. Nonnegativity forces the proportionality ratio to be positive.

Thus write \(C_j=\eta_j u\) on H, where \(\eta_j\geq0\). Equations (5) and (7) imply

\[
h=\left(\sum_{j\in H}r_j\eta_j\right)u.
\]

Consequently

\[
h=0\quad\Longleftrightarrow\quad C_H=0
\tag{8}
\]

for every positive lift. Because h is target-determined, either every positive lift has zero H block, or every positive lift has nonzero H block with the same direction h.

This positivity statement is not imposed on arbitrary complex lifts. The complex case is handled separately below.

## Every complex lift when h is nonzero

Normalize all source representatives over the fixed target by requiring \(C'Z=M\). Such a representative is unique for each ordinary source plane mapped to the target, since the projection has rank k there. All representatives are

\[
C'=C+XA,\qquad X\in\operatorname{Mat}_{k\times c}.
\tag{9}
\]

Suppose \(h\neq0\). Every complex alternative lift in \(\Pi\) still satisfies
\(C'_Hr=h\). Its H block has rank at most one, so its column space must be exactly \(\mathbb C h\). The original H columns already lie in that line. Therefore

\[
\operatorname{im}(XA_H)\subset\mathbb C h.
\]

Since \(A_H\) has row rank c, this is equivalent to

\[
X=h v^{\mathsf T},\qquad v\in\mathbb C^c.
\tag{10}
\]

Thus every ordinary complex lift, including all rank-degenerate complex descendants, is a rank-one update

\[
C'=C+h v^{\mathsf T}A.
\tag{11}
\]

There is no assumption about independence of any second parallel block.

This reduction is scheme-theoretic on the fixed-target fiber. Choose a row basis with \(h=e_1\). Since \(C'_Hr=e_1\), a suitable linear combination of the first row of \(C'_H\) is the constant 1. Its two-by-two rank-one minors then express every entry of the other rows as zero. Multiplying by a right inverse of \(A_H\) imposes the linear equations saying that the other rows of X vanish. No nilpotent thickening is introduced.

Every k-minor of (11) is affine-linear in v: an expansion containing two updated columns has two proportional h columns and vanishes. The nonbasis Plücker coordinates defining any positroid descendant are therefore linear equations in v. Their solution set is an affine-linear subspace \(V_y\subset\mathbb C^c\), containing the original lift \(v=0\). Conversely those nonbasis equations define the source positroid, so every solution belongs to the ordinary complex fiber. Its rank k is automatic because its product with Z is M.

This proves the asserted reduced affine-linear description for every positroid \(\Pi\) satisfying (1), and not just for the full rank-one-block parent.

## Plücker linearity and convexity

The Plücker vector of (11) depends affine-linearly on v. It gives an injective affine-linear map on \(V_y\): equal source planes have the same uniquely normalized target-frame representative, hence the same v. Projective proportionality cannot produce another identification, because the exterior map sends every normalized Plücker vector to the same nonzero target volume.

The projective closure \(L_y\) of this affine fiber is consequently a projective linear subspace contained in \(\Pi\). Normalize the sum of the nonnegative source basis Plücker coordinates to one. Its intersection with the nonnegative Grassmannian is a compact convex polytope. Every such point is an ordinary source point because positive external data have no nonnegative indeterminacy point; by continuity it maps to y.

This also resolves the orientation issue in the fixed-target chart. On \(L_y\), the exterior projection is a scalar linear functional times the fixed target volume. That scalar never vanishes on the positive projective polytope. Because the polytope is connected, it has one sign there. With the sign chosen from the original positive lift, passing to the target-volume-one section therefore preserves convexity. Compactness follows because that scalar is bounded away from zero on the compact normalized polytope.

Hence the entire positive fiber, rather than only one connected part of it, is a compact convex polytope in the affine coordinates (11). Allowing both signs of normalized source Plücker vectors would incorrectly split this fiber into two charts; the no-indeterminacy argument excludes that possibility.

## The zero-block stratum

Suppose \(h=0\). By (8), every positive lift has \(C_H=0\). Removing H leaves

\[
n-(c+1)=k+3
\]

external rows. They are independent: any such set extends to a positive ordered \((k+4)\)-minor. The external map on the remaining coordinate subspace is injective. Thus the positive fiber has exactly one point.

One must not strengthen this to a statement that every complex parent fiber is linear at \(h=0\). Complex H columns can have a nontrivial zero combination with the strictly positive r through complex or mixed-sign coefficients. Nonlinear complex fibers can occur there.

The distinction is harmless for the interior proof. If a point with \(C_H=0\) belongs to the **open cell S of the chosen descendant**, then every label of H is a loop of that descendant's matroid. Its entire complex source has \(C_H=0\). Its external map is then a closed embedding through the \(k+3\) independent remaining rows, so its complex fiber is a point as well.

This is the step that prevents the singleton-real-fiber loophole exhibited by the rational \(A_2\) example in [positive-singular-locus-model.md](positive-singular-locus-model.md).

## Interior proof without fiber-dimension constancy

Assume now that \(\Pi\dashrightarrow W\) is birational and W is normal. Source and target have the same dimension d. All closed positive fibers have just been proved acyclic, including the zero-block singleton fibers.

The [acyclic-fiber ball lemma](positive-singular-locus.md#acyclic-positive-fibers-cannot-carry-a-source-boundary-point-to-an-interior-value) applies. It uses proper Vietoris–Begle, Alexander duality for the source closed ball, and nonzero local top cohomology of a normal real target at an interior point. It gives

\[
y\in\operatorname{Int}Q
\quad\Longrightarrow\quad
F_y\subset S.
\tag{12}
\]

In particular, an interior fiber cannot contain even one source-boundary point.

If \(h(y)\neq0\), its fiber is the projective-linear polytope above. If it had positive dimension, its compact affine polytope would have a boundary point where a source basis Plücker coordinate vanished. This would be a point of \(B\setminus S\), contradicting (12). Its complex affine fiber must therefore have dimension zero: at a strict positive point all basis inequalities are open, so the positive polytope has the same local dimension as the complex linear fiber.

If \(h(y)=0\), (12) puts its unique source point in S. All labels of H are then loops of the descendant, so its complex fiber is a point by the preceding section.

In both cases f is complex quasi-finite at a smooth positive source point. On the normalized completed graph, the proper birational map to normal W is an isomorphism near y by [Stacks Project, Tag 0BFP](https://stacks.math.columbia.edu/tag/0BFP). Thus y is smooth, proving (2).

Conversely, if the positive fiber is a singleton in S, the same two cases make the complex fiber zero-dimensional there. The local isomorphism then maps a positive source neighborhood to an open target neighborhood. This proves the stated exact description of the interior. Equation (12) gives \(\Phi_Z(B\setminus S)\subset\partial Q\); the converse follows because a fiber disjoint from the source boundary would, by the same linear-polytope argument, be a singleton in S and hence interior. This proves (3).

The source open cell can still contain points of a positive-dimensional fiber that also reaches the source boundary. The argument deliberately leaves their image on \(\partial Q\), rather than asserting that all of S maps to the interior.

## Application to every nine-point middle descendant

For the nine-point mixed middle source

\[
\Sigma=\{r(C_{34})\leq1,\quad
r(C_{789})\leq1,\quad r(C_{2345})\leq2\},
\]

take \(k=3\), \(c=2\), \(H=789\). Every positroid descendant \(\Pi\subset\Sigma\) retains \(r(C_{789})\leq1\). The theorem therefore applies to every birational descendant whose image is normal.

For clarity, the proposed target-determined vector is quite literal here. The restricted \(2\times3\) kernel block \(A_{789}\) has a positive circuit r. The vector supported on 789 with coefficients r lies in the seven-dimensional column space of Z, so \(h=M z_H\) is fixed by the target frame. Any nonzero H block in any complex alternative lift must have that same direction. Rank-one updates make every descendant minor affine in the two remaining kernel parameters.

If the G direction is independent of h, its pair condition adds the one linear relation

\[
v^{\mathsf T}(\gamma_3 A_4-\gamma_4 A_3)=0.
\]

If G is zero or its direction is proportional to h, its rank-one condition is automatic. The middle rank bound and all later descendant equations remain affine in either case. Their dimensions may jump; no constancy assertion is necessary.

If H vanishes positively, deleting labels 7,8,9 leaves six independent external rows and gives a singleton positive fiber. At an open descendant point this is the known three-loop embedding case.

Consequently the entire finite birational descendant list in [nine-mixed-middle-recursion.md](nine-mixed-middle-recursion.md) now has its **real-admissibility condition uniformly proved as soon as its image normality is established**. Separate positive-singular-locus tests for each member are unnecessary. The earlier seven-facet coverage proof for the top middle tile remains valid, but is no longer the only available method.

The remaining requirements for full recursive positive geometry of the middle tile are the descendant image normality and the corresponding vanishing of global reflexive top forms. Rational singularities, when proved for those image models, supply the latter. Neither normality nor rational singularities is inferred from the fiber argument alone.

## Consequence for the broader route

For arbitrary \(k,n\), a birational positroid image whose source has a consecutive rank-one block of size \(n-k-3\) satisfies smooth positive interior whenever its target is normal. Every noncollapsed positroid descendant retains that block condition, so the same statement applies recursively.

Thus, within this structural class, the arbitrary-corank positive-geometry criterion reduces to the algebraic image requirements: normality and top-form vanishing along the noncollapsed descendant recursion. This extends the real-admissibility mechanism beyond corank one without reviving the false universal constant-fiber theorem. It gives a concrete family for continued tree-amplituhedron work, while leaving the universal conjecture unresolved.
