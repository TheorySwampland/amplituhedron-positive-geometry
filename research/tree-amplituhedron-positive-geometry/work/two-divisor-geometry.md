# Two divisor geometry

Every irreducible component of the intersection of two distinct physical Schubert divisors is normal, rational, and has rational singularities. This holds uniformly in \(k\), without genericity beyond the positive external matrix. The component classification, smooth incidence resolutions, and singular-locus calculation below give a complete argument using established positroid geometry.

The consequence for the exploration is uniqueness of a recursively prescribed form on every actual boundary variety of codimension two. Form existence, nonzero residues, and deeper recursion remain unresolved. Results recorded 2026-11-15; the deductions await independent review and carry no claim of novelty.

## Component classification

Work first over \(\mathbb C\). Let \(E\) have dimension \(N=k+4\), let \(L,M\subset E\) be distinct four-dimensional subspaces, and set

\[
G=\operatorname{Gr}(k,E),\qquad
D_L=\{Y:\dim(Y\cap L)\geq1\},\qquad
S=L\cap M,\quad H=L+M,\quad s=\dim S.
\]

Then \(\max(0,4-k)\leq s\leq3\) and \(\dim H=8-s\). Let \(X=D_L\cap D_M\), with its scheme intersection structure. For \(k\geq2\):

| Overlap | Irreducible component | Dimension |
| --- | --- | --- |
| \(s\leq2\) | \(X\) itself | \(4k-2\) |
| \(s=3\) | \(A=\{Y:\dim(Y\cap S)\geq1\}\) | \(4k-2\) |
| \(s=3\) | \(B=\{Y:\dim(Y\cap H)\geq2\}\) | \(4k-2\) |

The intersection is reduced in every case. For \(k=1\), necessarily \(s=3\), and \(X=\mathbb P(S)\cong\mathbb P^2\); the independent-witness component described below does not exist.

To derive the classification, separate points with independent witnesses \(\ell\subset Y\cap L\), \(m\subset Y\cap M\) from points whose only witnesses coincide in a line of \(S\). The independent-witness incidence space is a Grassmann bundle over the open subset \(\ell\ne m\) of \(\mathbb P(L)\times\mathbb P(M)\). It is irreducible of dimension

\[
3+3+(k-2)((N-2)-(k-2))=4k-2.
\]

Write \(B_0\) for its image closure. A point in \(X\) belongs to \(B_0\) exactly when \(\dim(Y\cap H)\geq2\). One implication is closedness of this rank condition. For the other, only coincident witnesses need consideration. Choose \(v\in Y\cap S\) and \(w\in Y\cap H\) independent. Write \(w=a-b\), with \(a\in L\), \(b\in M\). Then the planes spanned by \(v+ta\) and \(v+tb\) converge to \(\operatorname{span}(v,w)\). Complete these two-dimensional planes to nearby \(k\)-planes converging to \(Y\). This exhibits \(Y\) as a limit of independent-witness points.

If \(s\leq2\), the dimension inequality

\[
\dim(Y\cap H)\geq k+(8-s)-(k+4)=4-s\geq2
\]

is automatic. Thus \(X=B_0\) is irreducible. If \(s=3\), every point of \(X\) either meets \(S\) or has independent witnesses. Conversely every two-plane in the five-plane \(H\) meets each of its hyperplanes \(L,M\), giving \(X=A\cup B\). The two displayed loci are distinct irreducible Schubert varieties of the same dimension. Generic \(Y\in A\) has \(\dim(Y\cap H)=1\); generic \(Y\in B\) has \(Y\cap S=0\).

## Normality and rational singularity

Choose an ordered basis of \(E\) adapted to

\[
L=\langle e_1,\ldots,e_4\rangle,\qquad
M=\langle e_{5-s},\ldots,e_{8-s}\rangle.
\]

Such a basis exists for every pair \(L,M\). Both subspaces are coordinate intervals. In Plücker coordinates of \(Y\), each corresponding divisor is therefore the vanishing of a cyclic consecutive \(k\)-minor: use the complement of its four-element interval. Each divisor is a positroid variety for this one auxiliary cyclic coordinate system.

Their intersection is a union of positroid strata, so every reduced irreducible component is a positroid variety. The common compatible splitting gives reduced scheme intersection. Normality, Cohen–Macaulayness, and rational singularities then follow from [Knutson–Lam–Speyer, Positroid varieties: juggling and geometry, Theorems 5.10, 5.13 and 5.14](https://arxiv.org/html/1111.3660v1#S5). These are intrinsic complex-variety conclusions and do not require the auxiliary basis to preserve the original positive region.

There is also a direct scheme check once the classification is known. The two distinct irreducible Cartier divisors form a regular sequence in smooth \(G\). Consequently \(X\) is a pure codimension-two complete intersection. Its generic points are transverse intersections, as the differential calculation below shows. A generically reduced Cohen–Macaulay complete intersection is reduced. This agrees with the splitting argument.

The single auxiliary basis works for a pair. It does not in general make a whole family of physical four-planes simultaneous coordinate intervals. Thus this proof does not establish the same conclusion for arbitrary many-divisor intersections.

## Smooth resolution

The preceding classification has an explicit uniform resolution. Blow up

\[
P=\mathbb P(L)\times\mathbb P(M)
\]

along its diagonal copy of \(\mathbb P(S)\); take the center empty when \(s=0\). Denote the blowup by \(\widetilde P\). The rational span map \((\ell,m)\mapsto\ell+m\in\operatorname{Gr}(2,E)\) extends to \(\widetilde P\).

Here is a local verification. Near a common line, take the first coordinate of both witness vectors to be one. The entries of their exterior product generate the ideal consisting of the differences of the remaining \(S\)-coordinates and the coordinates in \(L/S\) and \(M/S\). This is exactly the ideal of the smooth diagonal center. The blowup removes that base ideal and hence extends the span map. Above a common line \(\ell\), its exceptional fiber parametrizes a second direction in \(H/\ell\).

Let \(\mathcal F\) be the resulting rank-two tautological subbundle of \(E\otimes\mathcal O_{\widetilde P}\). Then

\[
\widetilde B=
\operatorname{Gr}_{\widetilde P}(k-2,(E\otimes\mathcal O)/\mathcal F)
\longrightarrow G
\]

is smooth and projective, has dimension \(4k-2\), and has image \(B_0\). It is birational because a generic point has uniquely determined distinct lines \(Y\cap L\), \(Y\cap M\). The base blowup is rational, and the relative Grassmann bundle is rational over a dense open trivialization. Thus \(B_0\) is rational.

For \(s=3\), the extra component \(A\) has the usual smooth resolution choosing a line \(\ell\subset S\) and a \(k\)-plane \(Y\supset\ell\). It is a relative \(\operatorname{Gr}(k-1,N-1)\) over \(\mathbb P(S)\), of dimension \(2+4(k-1)=4k-2\). The component \(B\) also has the simpler resolution choosing \(U\in\operatorname{Gr}(2,H)\) and \(Y\supset U\). Both constructions are birational over the loci with minimal required intersection dimensions.

## Singular locus

The singular locus of the reduced complete intersection \(X\), as a set, is

\[
\begin{aligned}
\operatorname{Sing}X={}&
\bigl(\{\dim(Y\cap L)\geq2\}\cap D_M\bigr)\\
&{}\cup
\bigl(D_L\cap\{\dim(Y\cap M)\geq2\}\bigr)\\
&{}\cup
\{Y:\dim(Y\cap S)\geq1,\ \dim(Y\cap H)\geq5-s\}.
\end{aligned}
\tag{1}
\]

An impossible incidence condition denotes the empty set.

For the proof, recall that \(T_YG=\operatorname{Hom}(Y,E/Y)\). At a smooth point of \(D_L\), the intersection \(Y\cap L\) is a line \(\ell_L\), and \(Y+L\) is a hyperplane in \(E\). Up to a nonzero scalar, the differential of the local defining equation is

\[
\delta\longmapsto\lambda_L(\delta(v_L)),
\qquad
0\ne v_L\in\ell_L,\quad
0\ne\lambda_L\in(E/(Y+L))^*.
\]

It is a rank-one tensor \(v_L\otimes\lambda_L\). The same holds for \(M\). If either divisor is singular, the intersection Jacobian has rank at most one. Otherwise the two differentials are proportional exactly when their kernel witness lines agree and their hyperplanes \(Y+L,Y+M\) agree. These are respectively \(\dim(Y\cap S)\geq1\) and \(\dim(Y+H)=N-1\), the latter equivalent to \(\dim(Y\cap H)=5-s\). Replacing equality by the lower-bound condition in (1) introduces only points already covered by the first two pieces.

The last term is the additional tangency locus, so individual-divisor incidence rank alone does not describe all singularities of the pair.

## Component overlap at three shared dimensions

When \(s=3\), the tangency locus is exactly

\[
C=A\cap B
=\{Y:\dim(Y\cap S)\geq1,\ \dim(Y\cap H)\geq2\}.
\tag{2}
\]

It is an irreducible codimension-three Schubert variety for the partial flag \(S\subset H\). A smooth resolution chooses

\[
\ell\subset S,\qquad
\ell\subset U\subset H,\quad \dim U=2,\qquad U\subset Y.
\]

Its dimension is

\[
2+3+4(k-2)=4k-3.
\]

The choices are unique for generic \(Y\in C\), so the resolution is birational. Thus \(C\), as well as \(A,B\), is rational, normal, and has rational singularities. This handles the complex codimension-one overlap relevant to gluing the two codimension-two components.

The individual singular loci of \(A\) and \(B\) are higher rank conditions for \(S\) and \(H\): respectively \(\dim(Y\cap S)\geq2\) and \(\dim(Y\cap H)\geq3\), with empty cases understood. More detailed singular strata for the fixed flag remain Schubert rank conditions. Their relation to source positroid cells still requires attention for the five-plane \(H\).

## Consequence for physical boundary uniqueness

For physical supports \(I,J\), strict positivity gives

\[
s=\dim(L_I\cap L_J)=\max(|I\cap J|,\,4-k).
\]

Indeed every set of at most \(k+4\) external rows is independent, so the rank of the union is \(\min(8-|I\cap J|,k+4)\). Distinct four-label supports therefore give distinct four-planes and distinct divisors.

Every actual recursive boundary variety of complex codimension two is an irreducible component of some \(D_I\cap D_J\). To see this, use the established equality of the Euclidean boundary with the physical-bracket zero locus, [Even-Zohar–Lakrec–Tessler, Corollary 8.8](https://arxiv.org/html/2112.02703v6#S8). Near a real point lying on exactly one physical divisor and smooth on that divisor, a sufficiently small ball is divided into two connected chambers. There is no boundary of \(\mathcal A\) in either chamber. Since \(\mathcal A\) is regular closed, a boundary point must locally select exactly one chamber, making its entire nearby divisor patch part of the facet interior. Hence it is not a boundary of that facet. The singular locus of one physical divisor has ambient codimension four, so cannot contain a codimension-two boundary variety. Taking Zariski closures proves the claim.

Let \(V\) be any such irreducible codimension-two boundary variety and \(d=4k-2\). The preceding results give a rational smooth projective resolution and rational singularities. Consequently

\[
H^0(V_{\mathrm{reg}},\Omega^d)
=H^0(V,\omega_V)
=H^0(\widetilde V,\omega_{\widetilde V})
=0.
\]

Thus two rational \(d\)-forms with identical simple-pole boundary residues and no other divisorial poles must coincide. This supplies recursive uniqueness through codimension two, and additionally on the overlap \(C\) in (2). It does not construct the required forms or determine their recursive residues.

For the irreducible case \(s\leq2\), adjunction also gives the direct calculation

\[
\omega_X\simeq\mathcal O_X(-(k+2)),
\]

since \(X\) is the intersection of two Plücker hyperplanes in \(G\).

## Physical reach of the tangency locus

The incidence identity from [the singular boundary route](singular-boundary.md) gives a further exact equality on the positive region:

\[
Y\cap(L_I\cap L_J)
=(V\cap E_{I\cap J})Z,\qquad Y=VZ.
\tag{3}
\]

Both sides follow by intersecting the two identities \(Y\cap L_I=(V\cap E_I)Z\) and using injectivity of \(Z\) on \(V\). In particular, a forced complex overlap \(L_I\cap L_J\) contributes no positive common witness when \(I\cap J=\varnothing\).

The first two pieces of (1) are controlled by the earlier rank lemma and imply additional physical vanishings. For the tangency piece, (3) controls the \(S\)-condition. The subsequent [cyclic interval incidence lemma](interval-incidence.md) controls all ranks for \(H=L_I+L_J\) when its labels form a cyclic interval: in the five-label case, the target rank is the maximum of one and the source supported rank. The noninterval five-label case remains outside that proof.

If \(I\cup J\) contains a third physical four-support \(K\), then \(B\subset D_K\): any two-dimensional subspace of \(H\) meets the four-plane \(L_K\subset H\). This applies, for example, when the union is five consecutive cyclic labels. It does not cover every configuration. A union consisting of a separated adjacent pair and a three-label consecutive block can contain only the original two physical four-supports. For those configurations, whether the positive part of (2) must lie in some further physical divisor is an open subproblem in this exploration.

The uniform two-divisor result therefore removes a singularity and uniqueness issue at codimension two, while identifying a concrete flag-incidence question at the next recursive step.
