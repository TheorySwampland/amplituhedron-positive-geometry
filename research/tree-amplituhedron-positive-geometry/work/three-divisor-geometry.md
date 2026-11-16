# Three incidence divisor geometry

Date: 2026-11-15. Status: current uniform derivation, independent review pending. This extends the earlier two-divisor theorem. Every reduced irreducible component of three four-label incidence divisors is normal and has no regular top forms, for all positive external data and every $k\geq3$. This is a complex-geometry theorem, not a full positive-geometry theorem for their real intersections.

## Theorem

Let $k\geq3$, $n\geq k+4$, and let Z be an $n\times(k+4)$ complex matrix whose maximal minors are all nonzero. Choose three distinct four-subsets $I_1,I_2,I_3\subset[n]$, and put

$$
A_i=\operatorname{span}Z_{I_i},\qquad
D_i=\{Y\in\operatorname{Gr}(k,k+4):Y\cap A_i\ne0\}.
$$

Every reduced irreducible component W of

$$
D_1\cap D_2\cap D_3
\tag{1}
$$

is normal, and, writing $d=\dim W$,

$$
H^0(W,\Omega_W^{[d]})=0.
\tag{2}
$$

The four-subsets need not be physical adjacent-pair supports for this complex statement. In particular the theorem applies to every triple of physical divisors for every positive external matrix.

Neither purity nor reducedness of the entire three-equation scheme is asserted in every configuration. A third divisor can contain a component of a two-divisor intersection.

## Reduction by subspace dimension

Every set of at most $k+4$ external rows is independent: extend it to a maximal row subset. Thus the row configuration has the uniform matroid. Let $N=k+4\geq7$.

Two distinct four-subsets give distinct four-spaces. Their intersection dimension is

$$
\dim(A_i\cap A_j)=
8-\min(N,|I_i\cup I_j|)
=\max(|I_i\cap I_j|,8-N).
\tag{3}
$$

There are four exhaustive cases.

### A three-plane pair intersection

If any pair intersects in dimension three, [three-divisor-overlap.md](three-divisor-overlap.md) applies. The two-divisor support is the union of a three-plane line-incidence Schubert variety and a five-plane two-incidence Schubert variety. Cutting either by the third divisor involves only two fixed subspaces, which admit a common interval basis. Every reduced component is a positroid variety in one of those auxiliary bases.

It is therefore normal with rational singularities. It is rational and projective, so its reflexive top forms extend to a rational resolution and (2) follows.

From now on assume every pair intersection has dimension at most two.

### At most one common dimension and span at least seven

If

$$
\dim(A_1\cap A_2\cap A_3)\leq1,\qquad
\dim(A_1+A_2+A_3)\geq7,
$$

the [uniform three-divisor criterion](three-divisor-irreducibility.md) proves that (1) is a reduced irreducible normal complete intersection. Its intrinsic codimension-one regularity argument does not assume a corank-one source map.

Adjunction gives $\omega_W=\mathcal O_W(-(k+1)H)$, proving (2).

### A common two-plane

Suppose the common intersection has dimension two. Since every pair intersection is at most two, every pair intersection has dimension exactly two. Formula (3), with $N\geq7$, then forces every pair of label sets to share exactly two labels.

Each pair-intersection space is the span of those two shared rows. Intersecting it with the third four-space involves at most six external rows, all independent. The common geometric intersection is therefore the span of the common labels. Consequently the three label sets have the form

$$
I_i=J\sqcup P_i,\qquad |J|=|P_i|=2,
$$

where the three $P_i$ are pairwise disjoint. Their union has eight labels, so

$$
\dim(A_1+A_2+A_3)=\min(8,N).
\tag{4}
$$

If $N=7$, this is the [seven-span common-core theorem](common-core-seven-span.md). If $N\geq8$, it is the [eight-span common-core theorem](rank-four-crossing-linkage.md), including its extension to every larger rank.

In both cases the intersection is a reduced complete intersection of codimension three, with a Schubert component and one residual component. Both components are Cohen–Macaulay and normal. Their vanishing (2) follows from the [component dualizing lemma](component-dualizing-vanishing.md): their canonical modules inject into the negative dualizing line bundle of the whole three-hyperplane complete intersection. Rational singularities of the residual component are not required or claimed.

### Span at most six

Finally suppose the total span has dimension at most six. Since $N\geq7$ and the row configuration is uniform, the union of the label sets has at most six elements. Each pair of four-subsets has union of size at least six, because pair intersections are at most two. Hence the total union has exactly six elements and every pair intersection has exactly two.

Inclusion–exclusion forces the common label intersection to be empty. Equivalently the complements of the three four-subsets inside their six-label union are three disjoint pairs. Their external rows are independent, so this is precisely the six-span triangle configuration.

The [uniform six-span component theorem](six-span-triple-component.md) gives a reduced codimension-three complete intersection with two normal Cohen–Macaulay components: the Schubert locus with $\dim(Y\cap S_6)\geq3$, and the residual component whose generic intersection with $S_6$ is a two-plane with three parallel-pair projection bounds. The component dualizing lemma again proves (2).

The cases exhaust all subspace dimensions allowed by (3), proving the theorem.

## Scope for recursive boundaries

When an actual recursive boundary image is an irreducible component of (1), the theorem supplies its normality and top-form uniqueness uniformly, including in higher external corank. It does not require a generic restriction beyond nonvanishing of the external maximal minors.

A matching dimension is needed before identifying a source image with a component. If a triple intersection retains a larger codimension-two component, a smaller boundary image inside it may carry a new equation invisible to the three physical zeroes. The hidden-boundary phenomenon is not removed by the theorem.

Even for a matched component, its real boundary region must still be the recursively regularized compact positive image. Normality and (2) do not themselves prove existence of a canonical form or that every lower boundary has the required unit residues.

Thus the result resolves one uniform algebraic layer of the original conjecture while leaving the full recursive positive-geometry problem active.
