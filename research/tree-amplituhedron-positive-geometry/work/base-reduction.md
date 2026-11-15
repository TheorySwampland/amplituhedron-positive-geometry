# Basic case and residue reduction

This note records deductions for the proposition in [the authoritative problem](../input/06-tree-amplituhedron-positive-geometry.md). The general proposition remains unresolved. The arguments below are complete at the stated level and await independent review; the known positive-geometry results used as inputs are not re-proved.

## Established case

For $k=1$, the image is the projective cyclic polytope with vertices given by the rows of $Z$. Every projective polytope is a positive geometry, including its recursively induced faces. This proves the proposition for every positive $Z$, without a further generic restriction. See [Arkani-Hamed–Bai–Lam, §6.1](../input/arxiv-1703.04541v2/source/positive.tex), especially the subsections on projective and cyclic polytopes.

For $n=k+4$, positivity says $\det Z>0$. The map $C\mapsto CZ$ is an algebraic automorphism of $\operatorname{Gr}(k,k+4)$, carrying the nonnegative Grassmannian and its full positroid boundary recursion to the amplituhedron. The positive-Grassmannian theorem in [Arkani-Hamed–Bai–Lam, §5.4](../input/arxiv-1703.04541v2/source/positive.tex) therefore proves this family. One can take $U_{k+4,k}=\{\det Z\ne0\}$.

Neither argument extends to all $k\ge2$, $n\ge k+5$: the amplituhedron map then has positive-dimensional generic fibers on the full Grassmannian.

## Top form uniqueness

Write $X=\operatorname{Gr}_{\mathbb C}(k,k+4)$, $d=4k$, and let $H$ be the Plücker hyperplane class. The tautological sequence and $T_X\simeq S^*\otimes Q$ give

\[
K_X=-(k+4)H.
\]

Consequently $H^0(X,K_X)=0$. If two rational top forms have at most simple poles along a fixed reduced divisor, no other poles, and equal rational residues on every component, their difference has no divisorial pole. Since $X$ is smooth, this difference is a global holomorphic top form and vanishes. Thus top-level uniqueness is automatic once existence with the required residues has been established. This is precisely the uniqueness principle of Appendix A.2 of the supplied positive-geometry source.

## First boundary uniqueness

For a four-dimensional subspace $L\subset\mathbb C^{k+4}$, put

\[
D_L=\{Y\in X:\dim(Y\cap L)\ge1\}.
\]

This is an irreducible Plücker hyperplane section. An explicit birational resolution is the incidence variety of pairs $(\ell,Y)$ with $\ell\subset L\cap Y$, a $\operatorname{Gr}(k-1,k+3)$-bundle over $\mathbb P(L)$. Its dimension is $3+4(k-1)=4k-1$.

For $k\ge2$, the singular locus is $\dim(Y\cap L)\ge2$. The incidence parameterization by a two-plane in $L$ gives dimension $4+4(k-2)=4k-4$; thus this locus has codimension three in $D_L$. For $k=1$, $D_L\simeq\mathbb P^3$ is smooth. As a hypersurface in a smooth variety, $D_L$ is Cohen–Macaulay; regularity in codimension one implies normality. Adjunction gives

\[
\omega_{D_L}\simeq\mathcal O_{D_L}(-(k+3)H).
\]

This anti-ample line bundle has no nonzero section. Normality identifies it with the extension of top forms from the smooth locus. Therefore the same residue-uniqueness argument applies on each actual facet supported by a physical divisor $D_I=D_{\operatorname{span}(Z_i:i\in I)}$. The actual facet condition matters: a physical vanishing equation need not support a facet for every $(n,k)$.

## A finite numerator space

Suppose the reduced algebraic boundary is the union of $h$ distinct physical Schubert divisors, and write $D$ for that reduced union. All rational top forms with at most simple poles on $D$ and no other poles belong to

\[
H^0(X,K_X(D))=H^0(X,\mathcal O_X(h-k-4)).
\]

This gives a finite-dimensional numerator ansatz in the Plücker coordinate ring, with the product of the $h$ boundary equations as denominator. Once the recursive boundary forms are actually known, matching their residues gives linear conditions in this space. Matching poles or a chosen collection of leading residues alone does not prove the recursive axioms.

In particular, $h\ge k+4$ is necessary for a nonzero form of this type. The minimal family $n=k+4$ has its $n=k+4$ cyclic positroid facets and a one-dimensional numerator space. Counting every expression $\langle Y\,i\,i+1\,j\,j+1\rangle$ as an actual facet would give the wrong count in this family.

## Facet caution

The broad physical-hypersurface list must be distinguished from the reduced algebraic boundary. For example, take $(k,n)=(2,6)$ and $Z=I_6$, which is positive in the required maximal-minor sense. The physical support $I=\{1,2,4,5\}$ gives $D_I=\{\Delta_{36}=0\}$. On the nonnegative Grassmannian the Plücker relation

\[
\Delta_{14}\Delta_{36}
=\Delta_{13}\Delta_{46}+\Delta_{16}\Delta_{34}
\]

implies that $\Delta_{36}=0$ forces $\Delta_{13}\Delta_{46}=0$ and $\Delta_{16}\Delta_{34}=0$. In particular its positive part lies in a finite union of proper algebraic subsets of the irreducible divisor $\{\Delta_{36}=0\}$, so it is not Zariski dense there. This divisor is not an actual facet. The six cyclic adjacent minors give the actual facets in this example.

Thus the all-hypersurface formulation of Proposition “prop:m=4_alg_boundary” in the supplied positive-genus source cannot be used unqualified at $n=k+4$. The topological statement that the boundary is the union of its intersections with physical hypersurfaces remains consistent with this example. This is a source-interpretation correction; it does not refute the problem's proposition, and the disjoint-support exclusion does not depend on it.

## Gluing formulation

The reduced divisor $D$ is Cartier, even if singular. Adjunction provides the exact sequence

\[
0\longrightarrow\omega_X\longrightarrow\omega_X(D)
\longrightarrow\omega_D\longrightarrow0.
\]

Kodaira vanishing, applied to the ample line bundle $-K_X$, gives $H^q(X,\mathcal O_X)=0$ for $q>0$. Serre duality then gives $H^1(X,\omega_X)=0$, since $d\ge4$. Together with $H^0(X,\omega_X)=0$, the sequence yields

\[
H^0(X,\omega_X(D))\simeq H^0(D,\omega_D).
\]

On smooth points of a component away from the others, this map is the ordinary residue, with the sign fixed by the residue convention. Hence a collection of facet forms that glues to a global section of the dualizing sheaf of the whole boundary admits a unique top-form lift. At a transverse intersection of two components, gluing requires the two further residues to cancel with the appropriate signs. At singular or nontransverse intersections, compatibility is stronger than that elementary test.

This separates the top-level existence problem: the Grassmannian supplies the unique lift. The later [facet-extension theorem](facet-extension.md) proves that full positivity of the actual oriented facet pairs supplies the required gluing section through residue balance and a local logarithmic construction. The unresolved hypothesis in higher rank is therefore the full facet geometry, not an additional top-form lifting assumption.
