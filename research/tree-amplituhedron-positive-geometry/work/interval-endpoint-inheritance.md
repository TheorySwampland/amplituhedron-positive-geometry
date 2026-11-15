# Endpoint inheritance for the rank three interval proof

Date: 2026-11-15. Status: current derivation, independent review pending. This note removes a separate positive-geometry obligation for the mixed shorter-interval horizontal families once the fourteen horizontal pairs at interval length four have been proved. It does not assume the consecutive-facet theorem while proving one of its boundaries.

## Horizontal family

Use the closed interval regions $S_{[1,q]}$ and their rational candidates $\omega_q$ from [rank-three-interval.md](rank-three-interval.md), for $1\leq q\leq4$. On the rank-one incidence chart, their base is the positive $(q-1)$-simplex of supported lines

$$
\ell=\sum_{i=1}^{q}u_iZ_i,
$$

and their lower fiber is $\mathcal A_{7,2,4}(Q(u))$. Each of the fourteen lower facet labels determines a horizontal closed region: take its family over $u_i>0$ and close the full-dimensional image. Denote this pair by $H_j^{(q)}$. It has dimension $q+6$.

These are the actual horizontal first-boundary pairs of $S_{[1,q]}$, independently of any assertion that the parent is a positive geometry. For $q=4$, their list consists of H₁–H₄ and their cyclic counterparts, the three U regions, and four loop images. The known interval analysis supplies the closed family and the absence of additional first divisors.

## Exact endpoint limit

At $u_1=0$ with $u_2,\ldots,u_q>0$, the quotient ray

$$
R_2=\sum_{i=2}^q u_iZ_i\equiv-u_1Z_1\pmod\ell
$$

is replaced by $R_2/u_1=-Z_1$. The remaining rays retain the strictly positive endpoint configuration. Moving the retained $-Z_1$ through the usual rank-two cyclic twist identifies this with the lower configuration for $S_{[2,q]}$. This gives a bijection between the fourteen facet labels before and after the endpoint limit. The other endpoint is analogous.

The statement concerns the **entire closed lower facet**, not only its dense cell. Each rank-two seven-point facet has a fixed compact nonnegative positroid source model. Positive row rescalings of the external data preserve that source model as a set. After the displayed rescaling, the external map extends continuously to the endpoint and stays defined on the entire source, because the endpoint external matrix remains strictly positive. Compactness proves both inclusions in the limiting closed facet: subsequential source limits give no extra points, and constant source points give every point of the endpoint facet.

Locally near a positive endpoint base point, one can also trivialize the complex lower-facet family. A positive $7\times6$ matrix has all maximal minors nonzero and can be normalized rationally by row rescalings and a target linear transformation. Applying this normalization in the endpoint neighborhood identifies the fixed lower facet source and target with one constant model. In particular, at a generic smooth point of the facet interior, the endpoint parameter is an ordinary transverse parameter of order one.

## Inherited boundary pair

**Lemma.** For $2\leq q\leq4$, the endpoint counterpart $H_j^{(q-1)}$ is an actual first-boundary pair of $H_j^{(q)}$, with the corresponding facet relabeling and cyclic rotation. Additional lower-dimensional limiting pieces are not included in this pair.

**Proof.** The endpoint family over $u_2,\ldots,u_q>0$ has dimension

$$
(q-2)+7=q+5,
$$

one less than $H_j^{(q)}$. The preceding local product description makes it a genuine one-sided boundary there.

Let F be its irreducible complex closure. At a generic point of F, the intersection $Y\cap L_{[1,q]}$ is a unique line. Indeed, the higher-incidence locus has dimension $2q$, which is strictly less than $q+5$ for $q\leq4$. Thus the base coordinates u are recovered rationally at the generic point of F. Since $F\subset S_{[2,q]}$, every such point has $u_1=0$.

F dominates the endpoint base. Therefore none of $u_2,\ldots,u_q$ vanishes identically on F, and their zero loci are proper lower-dimensional subsets of F. Any relatively open positive part of F in the parent boundary consequently has $u_1=0$ and all the other u-coordinates positive. The exact endpoint limit above identifies it with the corresponding lower horizontal family. Taking its closure gives precisely $H_j^{(q-1)}$, as required by the boundary regularization convention.

There may be other components of the endpoint intersection over corners where several u-coordinates vanish. They do not dominate the endpoint base and are not this irreducible F. Nor can a separate positive phase with $u_1>0$ lie generically on F, because its unique recovered line would contradict $F\subset S_{[2,q]}$. This proves the lemma.

The argument uses the geometry of the closed horizontal family. It does not use positive geometry of $S_{[1,q]}$ or $S_{[2,q]}$.

## Residue normalization

Suppose $H_j^{(q)}$ is a positive geometry and its canonical form is the horizontal residue of $\omega_q$. At a generic endpoint-facet corner, the endpoint and horizontal parameters are transverse by the local trivialization above. The already proved vertical limit is

$$
\operatorname{Res}_{u_1=0}\omega_q=\omega_{q-1}
$$

after the fixed cyclic relabeling and induced orientation. Anticommutation of the two residue operations therefore identifies the endpoint residue of the canonical form of $H_j^{(q)}$ with the horizontal residue of $\omega_{q-1}$, up to exactly the boundary-of-boundary orientation sign.

Reversing the orientation of a positive geometry changes its canonical form by minus one and introduces no numerical factor. Hence $H_j^{(q-1)}$, with the orientation required as a horizontal boundary of $S_{[2,q]}$, is a positive geometry whose canonical form is precisely the prescribed horizontal residue of $\omega_{q-1}$.

This gives unit normalization for the whole closed pair by restriction to its dense smooth incidence chart. No separate mixed-family canonical numerator is required.

## Descend the horizontal theorem, then ascend the interval theorem

Assume that all fourteen $q=4$ horizontal pairs have independently been proved positive geometries with canonical forms equal to the horizontal residues of $\omega_4$.

Apply the inheritance lemma successively. First every $q=3$ horizontal pair is an actual boundary pair of a known $q=4$ horizontal geometry. Then every $q=2$ horizontal pair is a boundary of a known $q=3$ horizontal geometry. The same applies to $q=1$. Their canonical forms have the required normalization by the residue argument. This proves the full recursive geometry of all mixed and wrapping horizontal pairs encountered in the smaller-q induction without assuming that any $S_q$ has yet been proved positive.

Now ascend in q. The pair $S_{\{i\}}$ is the established rank-two seven-point amplituhedron. For each larger q, all horizontal pairs are already known from the descending argument. Endpoint vertical pairs have smaller q and are known by induction; interior vertical pairs are the known seven-row loop images. The interval note proves that $\omega_q$ has exactly these simple poles with the stated vertical limits and no additional divisorial poles. The normal rational Schubert ambient gives uniqueness, and a nonzero endpoint residue gives nonvanishing. Thus the interval theorem follows successively up to q=4.

There is no circular use of the parent theorem: the first induction runs entirely inside the independently established horizontal geometries, and the second proves the interval parents.

## Remaining input

H₁, U, and the loop horizontal pairs are now established. The remaining independent q=4 input is the full closed H₂, H₃, H₄ theorem. The following source comparison supplies their unit horizontal normalization once their closed positive-geometry theorem is available. The endpoint inheritance then covers the mixed shorter-interval families as actual recursive boundaries rather than as a guessed list of endpoint-block types.

## Unit comparison for the q=4 height residue

Let $\Sigma_q$ be the source positroid of the q-interval region, with exterior rank at most two. Its dense source coordinates are the positive supported line u and the reduced $W\in\operatorname{Gr}_{>0}(2,7)$ from the interval note. In the gauge $u_1=1$, its canonical source form is

$$
\Omega_{\Sigma_q}=\Omega_{\Delta^{q-1}}(u)\wedge\Omega_{\operatorname{Gr}_{\geq0}(2,7)}(W).
\tag{1}
$$

Here is the unit-coordinate justification. Start with a coloop in column 1 and the seven lower columns W. Scale lower column a by $u_a$ for $2\leq a\leq q$, and successively add $(u_a/u_{a-1})$ times column $a-1$ to column a. This gives exactly the cumulative-difference matrix of the interval source chart. Each positive adjacent bridge contributes its unit logarithmic parameter. The logarithmic change from these ratios to $u_2,\ldots,u_q$ is triangular with determinant one. The positive column scalings preserve the lower canonical form; their base differentials disappear after wedging the full u-form. This is the same source bridge calculation already used for the minimal-row vertical limit in the interval note.

For a lower consecutive-four facet, its rank-two source positroid has codimension two and the established source form

$$
\Omega_{\Delta^3}(v)\wedge\Omega_{\Delta^5}(w),
$$

where v is its supported-line coordinate and w comprises its six height/exterior coefficients. This is the unit source formula from [rank-two-interval-theorem.md](rank-two-interval-theorem.md). Taking the corresponding positroid residues in the lower factor of (1), with the bridges retained, gives the rank-three height-source form

$$
\Omega_{\Sigma_H}
=\Omega_{\Delta^3}(u)\wedge\Omega_{\Delta^3}(v)
\wedge\Omega_{\Delta^5}(w),
\tag{2}
$$

for q=4, with the source-induced orientation. On the dense locus in question all three bridges still add one dimension; the supported line is recovered, so no bridge parameter has collapsed in taking these residues.

The distinguished two-plane T is determined by u and v, and conversely recovers them rationally on this dense locus. For fixed T, both the reduced lower-facet coefficients and the endpoint-height coefficients identify the same six-dimensional positive source cone modulo T. The change of coefficient rays therefore permutes its extreme rays and rescales them positively. It preserves the relative simplex canonical form; base differentials again disappear after wedging the complete base form.

The independent calculations in [endpoint-height-unit.md](endpoint-height-unit.md) give

$$
\Omega_{\Sigma_H}=\Omega_{B_H}\wedge\Omega_{\Delta^5}
\tag{3}
$$

with coefficient one in each H₂, H₃, H₄ height chart. Formula (2) and formula (3) thus describe the same source canonical form with compatible orientations, rather than two forms whose ratio is an undetermined constant.

Triangulate the projected six-ray four-polytope into its three four-simplices. Each term is the birational transport of a single unit coefficient-facet residue of this common source form. Summing those terms gives, on one hand, the horizontal residue of $\omega_4$ computed through the known rank-two facet form, and, on the other hand, the height-family form used in the closed H theorem. The two rational forms are equal. This proves the required unit identification for the entire boundary variety by equality on its dense chart, after its full positive geometry has been established independently.

For the lower separated facets, the seven-point source facet map is already birational. Taking its unit source residue in (1) gives directly the transported rank-three source form, without an additional polytope triangulation. Thus the established U canonical forms and the invertible loop-image forms have the same unit horizontal normalization. Together with the height comparison, this treats all fourteen q=4 horizontal labels.
