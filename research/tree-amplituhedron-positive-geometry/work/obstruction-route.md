# Obstruction route

Date: 2026-11-15. Scope: the proposition in [the authoritative problem](../input/06-tree-amplituhedron-positive-geometry.md). Status: partial mathematical result with a complete elementary derivation; the general positive-geometry conjecture is unresolved. This exploration has not undergone independent review, and no novelty claim is made.

## Result

For every strictly positive external matrix \(Z\), an intersection of physical boundary divisors meets \(\mathcal A_{n,k,4}(Z)\) if and only if their four-element label sets admit a hitting set of size at most \(k\). Consequently, more than \(k\) pairwise disjoint physical supports have no simultaneous zero anywhere in the amplituhedron.

In particular, the higher-genus curve constructed from \(4k-1\) pairwise disjoint supports in Koefler–Pavlov–Sinn is disjoint from the positive region. This establishes the disjointness assertion suggested, but not proved, in their \(m=4\) section. It does not prove the amplituhedron is a positive geometry.

The underlying positivity and supported-vector equivalence are already [Even-Zohar–Lakrec–Tessler, *The amplituhedron BCFW triangulation*, Lemmas 4.11 and 4.13](https://link.springer.com/article/10.1007/s00222-025-01316-1), Inventiones mathematicae 239 (2025), 1009–1138. The hitting-set formulation and its application to the supplied higher-genus construction are deductions recorded here.

## Notation

Write \([n]=\{1,\ldots,n\}\), let \(Z\) be an \(n\times(k+4)\) matrix with all ordered maximal minors strictly positive, and choose a representative \(C\) of a point of \(\operatorname{Gr}_{\geq0}(k,n)\) whose ordered maximal minors are nonnegative. Set \(Y=\operatorname{rowspan}(CZ)\).

A physical support is a four-element subset \(I=\{i,i+1,j,j+1\}\), where the two cyclic adjacent pairs are disjoint. Define

\[
D_I=\{Y:\det[\,Y;Z_I\,]=0\},
\]

where the rows \(Z_I\) are placed in increasing numerical order. A different ordering changes only the equation's overall sign. These are the physical vanishing hypersurfaces in [Koefler–Pavlov–Sinn, Proposition “prop:m=4_alg_boundary”](../input/arxiv-2601.11142v2/source/main.tex), source lines 235–244. That proposition's identification of every such hypersurface with an algebraic-boundary component needs qualification at minimal \(n\); see [the explicit example in the basic reduction](base-reduction.md#facet-caution). The arguments here concern all physical supports and do not require each hypersurface to be an actual facet.

## Positive expansion

For every physical support \(I\), there is a fixed sign \(\sigma_I\) such that

\[
\sigma_I\det[\,CZ;Z_I\,]
=\sum_{\substack{T\subset[n]\setminus I\\|T|=k}}
\Delta_T(C)\Delta_{T\cup I}(Z).
\tag{1}
\]

Here both minors on the right use increasing index order. To see this, expand the first \(k\) rows of the stacked determinant multilinearly. Terms with repeated indices, including any index from \(I\), vanish. For a surviving increasing \(T\), Cauchy–Binet gives the factor \(\Delta_T(C)\) and the row-order sign from sorting the concatenation \((T,I)\).

If neither adjacent pair wraps from \(n\) to \(1\), every \(t\notin I\) lies before or after both members of each pair. Its inversion count against each pair is therefore even, so \(\sigma_I=1\). If one pair is \(\{n,1\}\), each \(t\notin I\) contributes exactly one inversion against this pair; the other pair still contributes an even number. Thus \(\sigma_I=(-1)^k\). This sign is independent of \(T\). These are exactly the two signs in the cited Lemma 4.13.

Every coefficient \(\Delta_{T\cup I}(Z)\) in (1) is positive, and every \(\Delta_T(C)\) is nonnegative. Therefore

\[
Y\in D_I
\quad\Longleftrightarrow\quad
\Delta_T(C)=0\text{ for every }T\subset[n]\setminus I,\ |T|=k.
\tag{2}
\]

Equivalently, every basis of the rank-\(k\) matroid represented by \(C\) meets \(I\). Equivalently again,

\[
\operatorname{rank}C_{[n]\setminus I}<k
\quad\Longleftrightarrow\quad
\operatorname{rowspan}(C)\cap\mathbb R^I\ne\{0\}.
\tag{3}
\]

No genericity beyond strict positivity of \(Z\) is used.

## Hitting-set criterion

Let \(\mathcal F\) be any finite collection of physical supports. Then

\[
\mathcal A_{n,k,4}(Z)\cap\bigcap_{I\in\mathcal F}D_I\ne\varnothing
\quad\Longleftrightarrow\quad
\exists T\subset[n],\ |T|=k,\ T\cap I\ne\varnothing\text{ for every }I\in\mathcal F.
\tag{4}
\]

For the forward implication, choose a positive preimage \(C\) of a point in the intersection and any \(T\) with \(\Delta_T(C)>0\). Such a \(T\) exists because \(C\) has rank \(k\). Equation (2) forces this same \(T\) to meet every \(I\in\mathcal F\).

For the reverse implication, choose the coordinate \(k\)-plane \(\mathbb R^T\). Its ordered Plücker coordinates are \(1\) at \(T\) and \(0\) elsewhere, so it belongs to \(\operatorname{Gr}_{\geq0}(k,n)\). Its image is \(Y_T=\operatorname{span}\{Z_t:t\in T\}\), which has dimension \(k\), since strict positivity of the maximal minors implies independence of every set of at most \(k+4\) rows. Because \(T\cap I\ne\varnothing\), the stacked determinant defining \(D_I\) has a repeated row. Thus \(Y_T\in D_I\) for every \(I\in\mathcal F\).

The cardinality can equivalently be bounded by \(k\): a hitting set of smaller size can be enlarged to a \(k\)-subset. Thus (4) says precisely that the transversal number \(\tau(\mathcal F)\) is at most \(k\).

This determines nonemptiness of the whole semialgebraic intersection, not its dimension, its irreducible component, or its status as an individual recursive boundary pair. In particular, the existence of a coordinate point does not show that every complex component is physically reached.

## Disjoint-support exclusion

If \(\mathcal F=\{I_1,\ldots,I_r\}\) has pairwise disjoint supports, every hitting set has cardinality at least \(r\). Hence

\[
r>k\quad\Longrightarrow\quad
\mathcal A_{n,k,4}(Z)\cap\bigcap_{a=1}^{r}D_{I_a}=\varnothing.
\tag{5}
\]

One can also obtain (5) directly from (3): the nonzero subspaces \(\operatorname{rowspan}(C)\cap\mathbb R^{I_a}\) have disjoint coordinate support, so their direct sum has dimension at least \(r\) inside a \(k\)-plane.

The bound is sharp as a nonemptiness statement. For \(r\leq k\), select one index from each support and complete these indices to a \(k\)-subset; (4) constructs a point in the intersection.

Koefler–Pavlov–Sinn choose \(4k-1\) pairwise disjoint physical supports when \(n\geq4(4k-1)\). Their generic complete intersection is a smooth irreducible curve \(E\) of genus

\[
g(E)=1+\frac{3k-5}{2}\deg\operatorname{Gr}(k,k+4).
\]

The curve and genus statements are imported from [their \(m=4\) section, Lemmas “lem:m=4_Kleimann” and “lem:m=4_genus_residual_curve”](../input/arxiv-2601.11142v2/source/main.tex), source lines 757–806. Since \(4k-1>k\) for every \(k\geq1\), equation (5) proves

\[
E(\mathbb R)\cap\mathcal A_{n,k,4}(Z)=\varnothing.
\tag{6}
\]

The source remark at lines 770–775 explicitly leaves this disjointness interpretation open for \(m=4\). Equation (6) settles it for their construction, without requiring their genericity assumptions for the disjointness step.

There is a terminology caveat. At source lines 274–275 the “residual arrangement” is literally defined using irreducible components of the singular locus of the total boundary. A higher intersection curve need not itself be such a maximal component. Accordingly, (6) proves that \(E\) is a residual higher intersection stratum in the sense relevant to the source's remark; it does not assert that \(E\) is an irreducible component of \(\operatorname{Sing}(\bigcup_I D_I)\). In particular, it cannot be a nonempty recursive boundary curve of the positive region.

## Consequence for an obstruction search

Positive genus of the whole pair \((\operatorname{Gr}(k,k+4),\bigcup_I D_I)\) is not an obstruction to the original axioms. The source already supplies a positive geometry of positive pair genus. The present argument identifies why the specific \(m=4\) curve used to generate positive genus is irrelevant as a physical one-dimensional boundary: it has no positive point at all.

The preimage description (2) gives a further route. The inverse image of a physical-divisor intersection is a union of entire positroid cells, selected by their matroid bases. Taking images and Zariski closures gives a finite union of rational images of positroid varieties. Consequently, every irreducible component of the Zariski closure of the physically reached intersection is unirational; in dimension one its normalization is rational. The detailed argument is recorded by the parallel \(m=2\)-transfer route. The subsequent [rank-two experiment](rank-two-experiment.md) proves that these components do not exhaust all recursively defined boundary components: a positive-Grassmannian component has an additional boundary invisible to the original physical-zero signature. Singular-locus strata and boundary behavior after component selection therefore require additional control.

A useful extension reaches the first recursive step. At a smooth point of \(D_I\) away from all other physical divisors, a sufficiently small ambient neighborhood is separated by \(D_I\) into two connected sides. Since the topological boundary of the amplituhedron lies in the physical divisors, membership in its interior is constant on each side. A facet-region boundary cannot begin in that neighborhood. Moreover, the Schubert singular locus of \(D_I\), given by \(\dim(Y\cap\operatorname{span}Z_I)\geq2\), has codimension four in the ambient Grassmannian, hence codimension three inside \(D_I\), and cannot itself supply a divisor of the facet. It follows that every first recursive boundary divisor of a physical facet lies in some \(D_I\cap D_J\). Its dimension is \(4k-2\), the same as every component of this intersection of distinct divisors, so it is an irreducible component of the Zariski closure of the physically reached intersection. The unirationality deduction therefore applies to these codimension-two recursive boundary varieties as well.

Deeper recursion is different: a singular or reducible physical-divisor intersection can have a singular locus or component-intersection locus of codimension one in the current variety. Its positive part need not be an irreducible component of a full physical-divisor intersection. The present argument does not control this case.

For an actual counterexample one would need a genuine recursive boundary pair that fails an axiom, for example a boundary curve with positive geometric genus, a nonempty boundary with forced zero canonical form, or an incompatible residue assignment after accounting for all branches. A high-genus component of a complex intersection without a relatively open positive part does not suffice.

Likewise, a pinched or nodal boundary is not automatically a counterexample. [Arkani-Hamed–Bai–Lam, the degenerate cubic example](../input/arxiv-1703.04541v2/source/positive.tex), source lines 899–909, shows how two normalization points over one node carry separate endpoint residues. Appendix A, lines 4496–4540, discusses normality and the possibility of non-normal examples. Any proposed obstruction must specify the branch conventions it uses.

Finally, because the target proposition is Zariski-generic, one exceptional positive \(Z\) cannot refute it. A failure on a nonempty Euclidean-open set of positive matrices would suffice to obstruct every nonempty real Zariski-open \(U_{n,k}\), since such a Euclidean-open set is Zariski dense. No such failure has been found here.

## Next direction

The most useful remaining obstruction test is componentwise: choose overlapping physical supports with \(\tau(\mathcal F)\leq k\), determine the maximal positroid image components selected by (2), and study their singular loci and normalized boundary recursion. The hitting-set criterion cheaply removes empty families before symbolic elimination. Its limitation is that it only detects existence of a positive point; it does not distinguish a coordinate witness from a full-dimensional positive part on a chosen complex component.
