# Seven point rank two positive geometry

The current derivation proves the specified positive-geometry assertion for $(k,n)=(2,7)$ and every positive external matrix, including the full recursive boundary axioms. **Independent review is pending.** This is a partial resolution of [the research problem](../input/06-tree-amplituhedron-positive-geometry.md), which quantifies over every $k$ and $n$. No novelty or priority claim is made.

## Statement

Let $Z\in\mathbb R^{7\times6}$ have every ordered maximal minor positive. Set

\[
X=\operatorname{Gr}_{\mathbb C}(2,6),\qquad
\mathcal A=\{\operatorname{rowspan}(CZ):
\operatorname{rowspan}(C)\in\operatorname{Gr}_{\geq0}(2,7)\}.
\]

Then $(X,\mathcal A)$, with either choice of global interior orientation, is a positive geometry in the Arkani-Hamed–Bai–Lam sense. Its canonical rational eight-form is nonzero and unique for that orientation, has exactly the fourteen physical Schubert divisors as its simple poles, and has the recursively prescribed boundary forms and oriented zero-dimensional residues $\pm1$.

For this parameter pair the conclusion holds for all positive $Z$, so the required nonempty real Zariski-open set can be taken to be the full-rank locus in $\operatorname{Mat}_{7\times6}$.

## Canonical form

Positive row scaling and a target linear change identify every positive $7\times6$ matrix with

\[
Z_0=\begin{pmatrix}I_6\\-1&1&-1&1&-1&1\end{pmatrix}.
\]

Use the target chart

\[
Y=\begin{pmatrix}1&0&a&b&c&d\\0&1&e&f&g&h\end{pmatrix},
\qquad
\mu=da\wedge db\wedge dc\wedge dd\wedge de\wedge df\wedge dg\wedge dh.
\]

The seven affine fiber functions are

\[
\begin{aligned}
L_1&=1-s-t,&L_2&=-a+(e+1)s+at,\\
L_3&=af-be-(e+f)s-(a+b)t,&
L_4&=bg-cf+(f+g)s+(b+c)t,\\
L_5&=ch-dg-(g+h)s-(c+d)t,&
L_6&=hs+dt,\qquad L_7=t.
\end{aligned}
\]

Let $\ell_i$ be the coefficient row of $L_i$ in the order $(1,s,t)$. Let $D_{ij}$ be the determinant of their two nonconstant coefficient rows, and put

\[
R_{ij}
=\frac{D_{ij}^{\,4}}
{\prod_{r\ne i,j}\det(\ell_i,\ell_j,\ell_r)}.
\]

For the common orientation fixed by the positive source coordinates, the form is

\[
\boxed{\quad
\Omega=(R_{67}+R_{47}+R_{45}+R_{27}+R_{25}+R_{23})\,\mu .
\quad}
\]

Transport by the above target isomorphism gives the form for any positive $Z$. Reversing the region's orientation reverses the entire expression.

## Proof

The detailed proof is distributed among the linked derivations below. The logical dependencies are as follows.

1. **Real-pair prerequisites and normalization.** Positivity makes the projection well defined on the compact nonnegative Grassmannian. Its image is closed and semialgebraic. The projection is a submersion on its transverse domain, so the image of the positive source is open, and density of the positive source implies that $\mathcal A$ is the closure of its interior. A loop-containing source top cell maps isomorphically to an open subset of $X(\mathbb R)$, giving full dimension eight. The physical bracket complementary to the chosen pivot is strictly positive on the interior, so this affine chart supplies a global interior orientation. [The corank-one normalization](../work/corank-one-route.md) proves the equivalence of all positive external data.

2. **All top-level poles.** The six rational terms have twenty-one distinct affine denominator factors. Thirteen are physical, and eight cancel in pairs by exact polynomial identities. A fiber residue identity proves cyclic invariance of the full eight-form, including its Jacobian. This transports the pole calculation across the chart-complement divisor, giving exactly the fourteen physical simple poles globally. Both cyclic types of residue are nonzero. The equations, cancellation proof, cyclic identity, and reproducible exact computation are in [the rank-two form derivation](../work/rank-two-form.md).

3. **Seven separated-pair facets.** The actual facet on $D_{1245}$ is the image of the closed positroid region with $C_3=0$ and $\Delta_{67}=0$. Deleting external row 3 is an ambient algebraic isomorphism, so this entire real pair, with every recursive boundary, is a positive geometry. Rank-two positivity identifies its region with the actual regularized facet, rather than the larger raw intersection with the ambient divisor. The only contributing term is $R_{23}$, whose residue is precisely the transported positroid canonical form. Cyclic invariance gives all seven separated-pair facets. See [the separated-pair proof](../work/rank-two-form.md#separated-pair-facet).

4. **Seven consecutive facets, including their closure.** For $1\leq q\leq4$, define

   \[
   X_q=\{Y:Y\cap\operatorname{span}(Z_1,\ldots,Z_q)\ne0\},
   \qquad S_q=\mathcal A\cap X_q(\mathbb R).
   \]

   [The consecutive-facet closure proof](../work/consecutive-facet-closure.md) establishes that each $(X_q,S_q)$ is a positive geometry. Its source inverse image is a single positroid closure, so the compactification contains exactly the limits of the dense positive cell. On a small incidence resolution, the dense region is a positive $(q-1)$-simplex family of cyclic four-polytopes on six rays.

   The proof classifies every first boundary: the nine horizontal polytope facets and the $q$ vertical base facets. Endpoint base faces are smaller $S_{q-1}$; interior base faces and most horizontal faces are ambient-isomorphic positroid regions. The remaining horizontal faces are two-block or three-block product images, whose full positive-geometry statements are proved using an explicit valuation pole argument and known positroid boundary forms. The incidence exceptional locus and simultaneous base degenerations produce no further divisors.

   The form is the simplex base form wedged with the relative polytope form. Explicit external minors exclude noncoordinate vertical poles. At coordinate degenerations its limits and residues are the smaller polytope or simplex forms, with unit normalization derived from the source positroid form. Normality and rational singularities of the Schubert ambient varieties give uniqueness. This completes the recursive induction from the ordinary polytope $S_1$ through the full consecutive facet $S_4$.

5. **Matching the top residue to the closed facet form.** The determinant identities in [the consecutive residue calculation](../work/rank-two-form.md#consecutive-four-facet) give

   \[
   \operatorname{Res}_{D_{1234}}\Omega
   =\Omega_{\Delta^3}\wedge\Omega_{C(6,4)}
   \]

   on the dense incidence chart, with the induced orientation. This is the rational form proved canonical for the entire compactified pair in step 4. Equality on a dense chart is equality of rational forms. Cyclic invariance gives the other six consecutive facets.

6. **The recursive axioms on $X$.** The known physical-boundary description and steps 3–4 account for every actual first boundary pair. Each is a positive geometry, and step 5 or step 3 identifies its canonical form with the residue of $\Omega$. Step 2 excludes every other pole. The form is nonzero because one of these residues is nonzero. Finally,

   \[
   K_X=-6H,\qquad H^0(X,K_X)=0.
   \]

   Two simple-pole rational eight-forms with these same residues differ by a global regular top form, hence coincide. These are exactly the positive-geometry axioms; recursion on the already established boundary pairs gives all oriented point residues $\pm1$.

The argument does not infer recursive positivity merely from a BCFW tiling or a dense fiber description. The closed facet pairs and their boundary residues are separately established.

## Evidence and limit

The algebraic computation is retained in [rank-two-form.py](../work/rank-two-form.py). Its recorded identities cover every top-level denominator factor, cyclic invariance, and both classes of first facet. The geometric induction supplies the deeper recursive statements; these are not claimed to have been verified by a finite numerical sample or by the earlier cell catalog.

The general proposition is still unresolved for the remaining parameter range. The proof uses special features of rank two and seven external labels: corank-one normalization, six-ray fiber polytopes, and loop-column faces on which projection is an ambient isomorphism. The [two-phase facet decomposition](../work/rank-two-facet-decomposition.md) identifies a next case at eight points, but neither it nor the local image-chart theorem proves the necessary gluing statement for general $n$ or higher $k$.
