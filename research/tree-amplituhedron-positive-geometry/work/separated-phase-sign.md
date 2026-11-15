# Separated phase dimension and sign

Date: 2026-11-15. Status: current derivation, independent review pending. This note classifies which separated source allocations have full facet images for arbitrary n and k, and recovers the allocation from target bracket signs. It does not assert positive geometry of each phase or of their union. No novelty claim is made.

## Setup

Let Z be an n by k+4 real matrix with positive ordered maximal minors. Write a separated physical support as

$$
I=\{1,2,p,p+1\},\qquad G=\{3,\ldots,p-1\},\qquad H=\{p+2,\ldots,n\},
$$

with both gaps nonempty, of sizes g,h. Put $L_I=\operatorname{span}Z_I$. For an integer r, put $s=k-1-r$ and consider the source rank variety

$$
\Pi_r=\{V\in\operatorname{Gr}(k,n):\operatorname{rank}C_G\leq r,\quad\operatorname{rank}C_H\leq s\}.
\tag{1}
$$

Only $0\leq r\leq g$ and $0\leq s\leq h$ are feasible. These are irreducible positroid rank varieties: the two rank conditions concern disjoint cyclic blocks, their matrix rank loci are irreducible, and their full-row-rank quotient is the corresponding irreducible cyclic rank locus. Let $P_r$ be the compact image of the nonnegative part of (1).

The parity and basis-exchange argument in [corank-one-separated-facet.md](corank-one-separated-facet.md) applies without the corank-one restriction. At a source point whose supported line on I has four nonzero coordinates, it proves

$$
\operatorname{rank}C_G+\operatorname{rank}C_H=k-1.
\tag{2}
$$

Thus (1) exhausts the generic source allocations. Higher supported incidence and a zero supported coordinate have smaller target dimension and cannot supply another full facet phase.

## Positive quotient configuration

Quotient the external space by $L_I$, obtaining a k-dimensional space Q and external rows $q_j$, $j\in G\cup H$. Give Q the orientation induced by the ordered anchor list $1,2,p,p+1$.

Every ordered k-minor of the matrix of the q rows is positive. Indeed, putting the four anchors first and then ordering the exterior labels moves each G label past precisely two anchors; the permutation has even sign. The resulting determinant is an ordered maximal minor of Z.

At a target point $Y\in D_I$ with $\dim(Y\cap L_I)=1$, the image $\bar Y\subset Q$ is a hyperplane. Let $\eta\ne0$ annihilate it, and define the target-determined sequence

$$
w_j=\eta(q_j),\qquad j\in G\cup H.
\tag{3}
$$

The sequence is determined up to one common nonzero scalar. Because it belongs to a strictly positive k-plane, its upper sign variation is at most $k-1$.

For a source in the open cell of $\Pi_r$, the two exterior spans are complementary of ranks r,s. After a row change, its exterior submatrix consists of a rank-r block $B_G$ and a rank-s block $B_H$. Each block can be oriented to have all its maximal minors positive: contract a basis in the other gap and one nonzero anchor column in the source maximal minors. Moreover,

$$
B_Gw_G=0,\qquad B_Hw_H=0.
\tag{4}
$$

These are exact consequences of the source equations and the target hyperplane, without a converse sign-flip characterization of the amplituhedron.

## Dense flip count

Assume $g\geq r+1$ and $h\geq s+1$. Project Q further through the s-plane spanned by $B_Hq_H$. The resulting G configuration has g rows in dimension r+1 and has positive ordered maximal minors. By Cauchy–Binet, each such minor, with the H rows placed last, is a sum of positive maximal minors of q multiplied by positive maximal minors of $B_H$. At least one summand occurs. Choose the quotient orientation accordingly.

The sequence $w_G$ therefore lies in a positive (r+1)-plane and is orthogonal to a positive r-plane. At a point where all its coordinates are nonzero, the two standard variation bounds give

$$
\operatorname{var}(w_G)\leq r,\qquad\operatorname{var}(w_G)\geq r.
$$

The same argument with the gaps exchanged proves

$$
\operatorname{var}(w_G)=r,\qquad\operatorname{var}(w_H)=s.
\tag{5}
$$

The nonzero-coordinate locus is dense: no q-coordinate vanishes identically on the open rank-r Grassmannian image when $g>r$, and similarly on H. Thus distinct allocations have disjoint generic target regions.

If the supported source line is represented by u and $u_1\ne0$, expansion of the target bracket gives

$$
\langle Y\,2\,j\,p\,p+1\rangle=\gamma\,w_j
\tag{6}
$$

for one nonzero scalar $\gamma$ independent of j. The terms involving $u_2,u_p,u_{p+1}$ vanish, and the remaining determinant is the quotient determinant defining (3). Consequently (5) can be read directly from the two restricted target bracket sequences.

The factorization discussion of Arkani-Hamed, Thomas, and Trnka already organizes physical boundaries by lower ranks and restricted bracket sign flips; see [*Unwinding the amplituhedron in binary*, §6, especially equations (6.6)–(6.7)](https://arxiv.org/pdf/1704.05069). The argument here uses only source positivity, Cauchy–Binet, and variation bounds, and does not import a converse sign-flip description or a closed positive-geometry theorem from that discussion.

## Full phase threshold

The source dimension follows from the two independent determinantal blocks:

$$
\begin{aligned}
\dim\Pi_r
&=k(n-k)-(k-r)(g-r)-(k-s)(h-s)\\
&=r(g-r)+s(h-s)+3k.
\end{aligned}
\tag{7}
$$

Its image has full physical-divisor dimension $4k-1$ exactly when

$$
g\geq r+1,\qquad h\geq s+1.
\tag{8}
$$

For necessity, if $g=r$, equation (4) forces $w_G=0$, because $B_G$ has full column rank. The g rows $q_G$ are independent. The annihilator $\eta$ is therefore restricted to a proper linear subspace of $Q^*$, which is a proper algebraic condition on the smooth incidence locus of $D_I$. Since the gap is nonempty, its image cannot be a full facet phase. The same argument applies when $h=s$. Rank loss in a closed source does not evade this condition: rank-one target incidence forces the total exterior rank to remain k-1.

For sufficiency, choose r+1 labels in G and s+1 labels in H and set all other exterior columns to zero. Together with the four anchors this gives k+5 rows. Their external configuration remains strictly positive. The [corank-one separated source theorem](corank-one-separated-facet.md) says that this selected source maps birationally onto the full physical divisor. It is contained in $\Pi_r$, so the latter is dominant onto that divisor. Its open positive cell is Zariski dense and consequently also has full image dimension. This works for every positive Z, without a generic external-data exception.

Equivalently, the full allocations are precisely

$$
\max(0,k-h)\leq r\leq\min(k-1,g-1).
\tag{9}
$$

For each of them the generic complex fiber dimension is

$$
\dim\Pi_r-(4k-1)=r(g-r-1)+s(h-s-1).
\tag{10}
$$

This is a generic dimension statement. It does not assert constancy on a positive source cell beyond corank one.

When $n=k+5$, (9) has the single value $r=g-1$, recovering the birational source theorem. When $n=k+4$ and both gaps are nonempty, (9) is empty: the corresponding physical bracket vanishes on a lower-dimensional part of the minimal positive Grassmannian, rather than defining an actual facet there. When both gaps have at least k labels, every allocation $r=0,\ldots,k-1$ is full.

## Closed facet and remaining requirement

The actual regularized facet on $D_I$ is the union of the compact phase images $P_r$ over (9). Indeed, (2) lists all generic full-dimensional pieces; the coordinate-degenerate supported lines and higher-incidence loci have smaller dimension; and the other allocations have proper algebraic images by the necessity argument. Each retained compact image is the closure of the image of its positive open cell.

The companion [phase contact argument](rank-three-larger-n-phase.md) strengthens the dense distinction: two different full phase closures can meet only where $\dim(Y\cap L_I)\geq2$, a codimension-three locus inside $D_I$. It uses upper sign variation and remains valid for arbitrary k. This removes possible full-dimensional overlaps but does not by itself supply strict recursive gluing. Coincident complex boundary varieties can still carry different real regions, and their lower unions require their own canonical-form and boundary arguments.

Thus a finite, explicit list of full phases and their generic fibers is now available in every rank. Positive geometry of each closed phase and compatibility of their full recursive boundaries remain separate obligations.

The selected-row argument used to prove dominance is not a cover theorem. The [nine-point mixed-phase counterexample](rank-three-eight-row-cover-obstruction.md) has no positive lift on the four anchors plus two labels from each gap. Its entire positive fiber retains all nine columns. Thus the corank-one pieces prove fullness in (8), but do not by themselves reduce a larger phase to already proved small-row positive geometries.
