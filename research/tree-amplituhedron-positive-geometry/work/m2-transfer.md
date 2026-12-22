# Transfer from the m=2 proof

Status: exploratory deduction, 2026-11-15. The general m=4 proposition remains unresolved. The elementary lemma below has a complete argument; the proposed transfer remains conditional and awaits independent review.

## Source

The retrieved [arXiv:2610.27903v2](https://arxiv.org/abs/2610.27903v2) is by **Joris Koefler, Dmitrii Pavlov, and Rainer Sinn**, revised **2026-11-04**; its initial submission was 2026-10-20. The input README now reflects this version's author list and revision date. The author source was kept as `article.tex`, with the bibliography `literature.bib`; both were later replaced by a [source note](m2-source/README.md). It was fetched on 2026-11-15 from `https://arxiv.org/src/2610.27903v2`; the archive SHA-256 is `d4a37cb323c4be3d3a29e2516627beb932eca3f363ebe590332a24230ef8ed23`, and `article.tex` SHA-256 is `a8fb3c6fe736415ae76d4c1774ecf7b009e3c2e10d4dc4b895aee8a2a82186de`.

The proof's mechanism is residual deletion, followed by a recursive Hodge-theoretic criterion; it does not deduce positivity from a tiling. The main inputs are face geometry, rational singularities, and unirationality. Useful source locators are Theorem 3.22 (`thm:fromBDtoPG`), Lemma 4.11 (`lem:faces_have_rational_singularities`), Lemma 4.13 (`lem:rationality`), Proposition 4.15 (`prop:faceshavegenuszero`), Lemma 4.18 (`lem:genuszero_open`), and the proof of Theorem 5.3 (`thm:ampli_pos_geo`).

The m=4 transfer barrier already appears explicitly in [Lam, *On the face stratification of the m=2 amplituhedron*, Remark 4.5](https://escholarship.org/uc/item/890692zw): the m=4 physical hyperplanes do not belong to the target's ordinary positroid stratification. A focused search on 2026-11-15 located no later primary source resolving the general m=4 recursive statement; that search is evidence of availability, not proof of absence.

## Lemma: positivity loci of physical intersections are unirational componentwise

Fix any positive external matrix Z; genericity is unnecessary. Write

\[
f_Z:\operatorname{Gr}_{\geq0}(k,n)\longrightarrow\mathcal A_{n,k,4}(Z).
\]

A physical support is a four-element set \(I=\{i,i+1,j,j+1\}\), with cyclic indices and disjoint pairs. Let \(D_I\) denote its physical divisor. For a finite family \(\mathcal H\) of physical supports, set

\[
S_{\mathcal H}=\mathcal A_{n,k,4}(Z)\cap\bigcap_{I\in\mathcal H}D_I.
\]

**Claim.** Every irreducible component of the complex Zariski closure of \(S_{\mathcal H}\) is unirational.

Choose the sign of the bracket defining \(D_I\) so that its Cauchy–Binet expansion is positive on the nonnegative Grassmannian. For a non-wrapping support and the rows in increasing order, the expression is

\[
q_I(CZ)=
\sum_{J\in\binom{[n]\setminus I}{k}}
\Delta_J(C)\Delta_{J\cup I}(Z).
\]

The sign is uniform because moving an index of J past either consecutive pair contributes an even number of transpositions. For a support containing the cyclic pair \(\{n,1\}\), the same argument gives a uniform factor \((-1)^k\), which is absorbed into the chosen sign. Every coefficient \(\Delta_{J\cup I}(Z)\) is strictly positive. Consequently

\[
q_I(CZ)=0
\iff
\Delta_J(C)=0\quad\text{for all }J\cap I=\varnothing.
\]

A positroid cell has a fixed set of nonzero Plücker coordinates. Therefore it is either wholly contained in \(f_Z^{-1}(S_{\mathcal H})\), or wholly disjoint from this preimage. Since there are finitely many positroid cells, there is a finite set \(\mathcal P_{\mathcal H}\) of them such that

\[
S_{\mathcal H}
=\bigcup_{P\in\mathcal P_{\mathcal H}}f_Z(P).
\]

For each such cell P, let \(\Pi_P\) be its complex positroid variety. The positive cell is Zariski dense in \(\Pi_P\), and \(\Pi_P\) is rational, by its positroid parametrization. The rational map induced by Z is defined throughout P. Thus

\[
V_P:=\overline{f_Z(P)}^{\mathrm{Zar}}
=\overline{f_Z(\Pi_P)}^{\mathrm{Zar}}
\]

is irreducible and unirational. Here the right-hand image is taken on the rational map's domain of definition. Taking Zariski closure of the finite union gives

\[
\overline{S_{\mathcal H}}^{\mathrm{Zar}}
=\bigcup_{P\in\mathcal P_{\mathcal H}}V_P.
\]

Every irreducible component is one of the maximal \(V_P\), proving the claim.

This argument uses the same positive expansion as the hitting-set criterion in [obstruction-route.md](obstruction-route.md). It also shows that the *source* selection \(\mathcal P_{\mathcal H}\) is independent of the choice of positive Z, although the dimensions and relations of its *images* need not be.

### Corollary

If V is an irreducible component of a direct physical-divisor intersection and \(V\cap\mathcal A\) is Zariski dense in V, then V is unirational.

Indeed, V is then an irreducible component of \(\overline{S_{\mathcal H}}\). In particular, this settles unirationality for every genuine facet. Facet varieties are also Schubert divisors for the incidence condition \(Y\cap\operatorname{span}(Z_I)\ne0\), so their rational singularities follow from the corresponding standard Schubert result. The first nontrivial missing algebraic issue lies at deeper intersections, rather than at a single facet.

### Limitation

The lemma does **not** assert that every complex component of \(\bigcap D_I\) is unirational. A component whose positive locus is empty or lower-dimensional is not covered. It also does not cover every recursive face: taking intersections of previously separated irreducible components, or taking intrinsic boundaries on a singular face, can produce a variety that is not a maximal component of a direct intersection of original physical divisors. The subsequent [rank-two experiment](rank-two-experiment.md) gives an explicit genuine boundary of this kind. Selecting a component can cut a positroid image in a proper subvariety. No argument above says that every such cut is a union of whole source cells.

## Conditional reduction

Here is a sufficient route to the target theorem, stated to expose its assumptions. The later [regularization example](boundary-regularization.md) shows that assumption 2, interpreted as deleting all full closed nonface components, is false for $m=4$ already at $(2,7)$; this route therefore needs revision, rather than merely a proof of that assumption. Put \(X=\operatorname{Gr}_{\mathbb C}(k,k+4)\), \(S=\mathcal A_{n,k,4}(Z)\), and let D be its known physical algebraic boundary. Let \(\mathcal L(D)\) be the closure of its irreducible components under taking irreducible components of intersections. The following hypotheses would suffice on a common nonempty Zariski-open set of positive external data.

1. The recursive faces have closures in \(\mathcal L(D)\), and form a graded poset of rank \(4k\).
2. The union R of strata that are not face closures is disjoint from S.
3. Every face closure V is unirational and has rational singularities.
4. For every face closure V, its singular locus is contained in the union of the codimension-two members of \(\mathcal L(D)\) contained in V; its face interior avoids all codimension-one members contained in V.

Then the source's Theorem 3.22 proves the desired positive geometry. This is a sufficient reduction, not a claimed equivalence.

To see why no additional Hodge obstruction remains under these assumptions, delete R. Every surviving stratum is an open subset of a face closure. Unirationality and rational singularities give genus zero on these opens and \(H^{\dim V}(V,\mathcal O_V)=0\) for positive-dimensional V. The recursive genus bound then applies to every remaining pair. Normality follows from rational singularities, while assumption 4 supplies the smoothness and face-interior hypotheses. Assumption 1 supplies descending chains ending at vertices; this is needed for the nonzero residue condition. The canonical form produced by the criterion therefore extends to X with the required recursive residues and is unique. Regularity and interior orientability of S are separate geometric prerequisites, already available for amplituhedra; they must still be included when invoking the criterion.

The lemma above proves part of assumption 3 for all direct-intersection face components. It does not prove rational singularities. It does not prove assumptions 1, 2, or 4.

## Why the direct transfer stops

For m=2, the twistor embedding lands in \(\operatorname{Gr}(2,n)\), with physical equations \(p_{i,i+1}=0\). These fit the cyclic positroid stratification. For m=4, it lands in \(\operatorname{Gr}(4,n)\), with physical equations

\[
p_{i,i+1,j,j+1}=0.
\]

When the two pairs are separated, this is not a cyclic consecutive-minor divisor. Each individual hypersurface is a permuted Schubert divisor, but this does not give a *common* positroid stratification for all their intersections. Applying a separate permutation to each divisor cannot justify the simultaneous intersection claim. Thus a generic-transversality argument needs a new, explicitly identified collection of target varieties with controlled singularities. Positroid structure of the source alone is insufficient: rational images of varieties with rational singularities need not inherit rational singularities.

The next useful target is a first nontrivial m=4 face-intersection model, such as \((k,n)=(2,7)\), retaining irreducible components, source-cell incidence, and scheme singularity information together. The hitting-set test can first discard intersections with no positive points; the lemma then gives unirationality of dense positive components. What remains is to find a uniform geometric description that controls their singularities and verifies that further recursive faces stay within this description.
