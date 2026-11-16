# Vanishing for a linked component

Date: 2026-11-15. Status: current algebraic deduction, independent review pending. This gives canonical-form uniqueness on the new normal linked components without a rational-singularity assumption.

## Lemma

Let $G=\operatorname{Gr}(k,k+4)$, with Plücker class H. Let $Z\subset G$ be a reduced local complete intersection of r Plücker hyperplanes, of the expected positive dimension $4k-r$, and suppose $r<k+4$. Let M be an irreducible component with its reduced structure. If M is Cohen–Macaulay and normal, then

$$
H^0(M,\omega_M)=H^0(M,\Omega_M^{[4k-r]})=0.
\tag{1}
$$

No rational-singularity hypothesis is required.

## Proof

Adjunction gives the invertible dualizing sheaf

$$
\omega_Z\simeq\mathcal O_Z(-(k+4-r)H).
\tag{2}
$$

Write $i:M\hookrightarrow Z$. Since Z is Gorenstein and M is Cohen–Macaulay of the same dimension, finite duality in codimension zero gives

$$
i_*\omega_M
\simeq\mathcal Hom_Z(i_*\mathcal O_M,\omega_Z).
\tag{3}
$$

Locally, if $R$ is the Gorenstein coordinate ring of Z and $S=R/P$ is the same-dimensional Cohen–Macaulay component ring, its canonical module is $\operatorname{Ext}_R^0(S,\omega_R)=\operatorname{Hom}_R(S,\omega_R)$. This gives (3) on overlapping charts.

Evaluation at 1 is injective:

$$
\mathcal Hom_Z(\mathcal O_M,\omega_Z)\hookrightarrow\omega_Z.
\tag{4}
$$

Its image is the annihilator of the component ideal, tensored with the invertible sheaf $\omega_Z$. This statement is valid whether or not there are exactly two components.

The integer $k+4-r$ is positive. A negative ample line bundle has no section on any positive-dimensional irreducible projective component of Z. Since Z is reduced, a section vanishing on all its components is zero. Consequently $H^0(Z,\omega_Z)=0$. Equations (3)–(4) imply $H^0(M,\omega_M)=0$.

Finally, normality identifies the canonical module with the reflexive extension of top forms from the smooth locus. This proves (1).

## Application

The common-two-plane triple intersections in [rank-four-crossing-linkage.md](rank-four-crossing-linkage.md) and [common-core-seven-span.md](common-core-seven-span.md) are reduced complete intersections of three Plücker divisors. Their Schubert components and residual components are normal and Cohen–Macaulay. Thus each has vanishing regular reflexive top forms, in every rank covered by those notes.

The dual six-span configuration in [rank-four-triple-image.md](rank-four-triple-image.md) has the same conclusion. For the irreducible intersections of [three-divisor-irreducibility.md](three-divisor-irreducibility.md), it reduces to ordinary adjunction.

The new component-contact locus in [common-core-contact.md](common-core-contact.md) is a separate variety; (1) is not applied to it merely because it lies inside the same triple intersection. One must check a complete-intersection presentation or use another canonical-module calculation for that locus.

For an actual boundary pair with any of the covered complex ambients, this proves uniqueness once its simple poles and residues are given. It does not establish the real boundary region, existence of the canonical form, or the remaining recursive positive-geometry axioms.
