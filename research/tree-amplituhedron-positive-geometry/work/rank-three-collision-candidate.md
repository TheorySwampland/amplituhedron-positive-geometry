# Adjacent collision of the rank three parity candidate

Date: 2026-11-15. Status: complete rational-candidate valuation and unit limit, with an exact finite certificate; independent review pending. The calculation proves that the ten-term parity candidate for $(k,n,m)=(3,8,4)$ has the normalized adjacent-row collision limit of the minimal positive Grassmannian. Its identification with the already established amplituhedron canonical form is a separate input. No such identification is inferred from a tiling statement alone.

**Completion update:** the independent [physical-residue proof](rank-three-form.md) now identifies this candidate with the canonical form of the all-positive $(3,8)$ amplituhedron. Consequently the unit collision limit below holds for the actual canonical form. The candidate-only derivation is retained unchanged to separate its valuation argument from that identification; independent review remains pending.

## Candidate and collision

Use the normalized external matrix

$$
Z_0=\begin{pmatrix}I_7\\1&-1&1&-1&1&-1&1\end{pmatrix},
\qquad
a=(-1,1,-1,1,-1,1,-1,1).
$$

On the target chart $Y=[I_3\mid A]$, let

$$
C(Y,u)=[Y\mid0]+u a,
\qquad u\in\mathbb C^3,
$$

and let $L_i$ be its cyclic three-minors, in cyclic column order. Write $\ell_i$ for the row of affine coefficients of $L_i$, with constant first. For an increasing triple J, put

$$
N_J=(\ell_j)_{j\in J,\ \text{nonconstant columns}},\qquad
R_J=\frac{(\det N_J)^4}{\prod_{i\notin J}\det(\ell_{j_1},\ell_{j_2},\ell_{j_3},\ell_i)}.
\tag{1}
$$

These are the fiber residues of the source form proved in [corank-one-route.md](corank-one-route.md#relative-form-and-vertex-residue). The fan triangulation of the cyclic four-polytope at vertex 1 has simplices $\{1,i,i+1,j,j+1\}$, and their complementary triples are

$$
\mathcal T=(678,478,458,456,278,258,256,238,236,234).
\tag{2}
$$

Let $\omega^{\mathrm{cand}}_0=\sum_{J\in\mathcal T}R_J\mu$, with the standard parity residue orientations and one common orientation chosen so the loop-8 term is the positive-Grassmannian form. The increasing-triple convention in (1) has the same relative sign for all triples in (2). The new coefficient-row implementation is [rank-three-form.py](rank-three-form.py).

Consider a transverse collision of rows 7 and 8:

$$
Z_\varepsilon=
\begin{pmatrix}
I_7\\
\alpha_1&-\alpha_2&\alpha_3&-\alpha_4&\alpha_5&-\alpha_6&\alpha_7
\end{pmatrix},
\quad
\alpha_i=\varepsilon c_i+O(\varepsilon^2)\ (i\leq6),\quad
\alpha_7=1+O(\varepsilon),
\tag{3}
$$

where every $c_i>0$. These are strictly positive external data for small positive $\varepsilon$. The two maximal minors obtained by omitting one colliding row stay nonzero; the other six vanish transversely. Any generic adjacent collision with the remaining seven rows independent has this normalization after a regular target basis change, positive row rescaling, and cyclic relabeling.

## Diagonal reduction and Jacobian

Set $G_\varepsilon=\operatorname{diag}(\alpha_1,\ldots,\alpha_7)$. Positive source row rescalings give $Z_\varepsilon=D_\varepsilon Z_0G_\varepsilon$. Since each source positroid form and its residue sections are preserved under positive diagonal coordinate changes, the candidate for (3) is the pullback

$$
\omega^{\mathrm{cand}}_\varepsilon(Y)
=\omega^{\mathrm{cand}}_0(YG_\varepsilon^{-1}).
\tag{4}
$$

This equivariance concerns the specified residue candidate and does not require the amplituhedron-form identification.

After renormalizing the first three columns to $I_3$, the coordinates of A become

$$
A'_{ij}=\frac{\alpha_i}{\alpha_{3+j}}A_{ij},\qquad
1\leq i\leq3,\quad1\leq j\leq4.
$$

The first three A-columns remain generically finite and the fourth is of order $\varepsilon$. Their twelve-dimensional coordinate Jacobian is

$$
J_\varepsilon=
\frac{(\alpha_1\alpha_2\alpha_3)^4}
{(\alpha_4\alpha_5\alpha_6\alpha_7)^3}
=\varepsilon^3 j_0+O(\varepsilon^4),\qquad j_0\ne0.
\tag{5}
$$

The finite limiting diagonal ratios are invertible coordinate changes. It is therefore enough to compute coefficient orders in the substitution

$$
Y=(e_1,e_2,e_3,A_1,A_2,A_3,\varepsilon v),
\tag{6}
$$

with the entries of $A_1,A_2,A_3,v$ algebraically independent.

## Row factor and generic determinant

The last two source columns in (6) are $\varepsilon v-u$ and u. Consequently:

* $\ell_1,\ldots,\ell_4$ are independent of $\varepsilon$.
* The constant part of $\ell_5$ is $\varepsilon\det(A_2,A_3,v)$, while its nonconstant part has a generically nonzero limit.
* $\ell_6$ and $\ell_7$ have zero constant part and factor exactly one $\varepsilon$. Their divided rows are independent of $\varepsilon$.
* $\ell_8$ has zero constant part and is independent of $\varepsilon$.

Put $\widehat\ell_6=\ell_6/\varepsilon$, $\widehat\ell_7=\ell_7/\varepsilon$, and leave the other rows unchanged. The resulting matrix has entries polynomial of degree at most one in $\varepsilon$, with only row 5 varying.

For each J in (2), the normal determinant of the divided rows has a nonzero generic limit. For every four-subset K used in a denominator of (1), its divided affine determinant also has a nonzero generic limit, with exactly one exception:

$$
K=5678.
\tag{7}
$$

At $\varepsilon=0$, all four rows in (7) have zero constant part. Only row 5 can acquire a constant part, so its determinant is exactly linear in $\varepsilon$; its leading coefficient is nonzero.

These nonvanishing statements are certified without a large rational-function expansion. After the symbolic row divisions above, specialize

$$
(A_1,A_2,A_3,v)=
\begin{pmatrix}
2&7&19&31\\
3&11&23&37\\
5&13&29&41
\end{pmatrix}.
\tag{8}
$$

All ten leading normal determinants and all thirty-four ordinary leading affine determinants are nonzero exact integers; the leading coefficient for (7) is nonzero as well. Their full values are retained in [rank-three-collision-candidate.json](rank-three-collision-candidate.json). One such exact evaluation proves that each leading coefficient is a nonzero polynomial. Combined with the universal row-factor lower bounds, this proves its order at the generic point of the collision divisor. It is not a numerical claim that finitely many samples establish every specialization.

## Order of every term

Let $s_J=|J\cap\{6,7\}|$. Then

$$
\operatorname{ord}_\varepsilon\det N_J=s_J.
$$

For a denominator factor indexed by $i\notin J$, its row factors contribute $s_J+\mathbf1_{\{6,7\}}(i)$. Its only possible extra order is the one in (7). Since there are five denominator factors, the ordinary contribution to the order of (1) is

$$
4s_J-5s_J-(2-s_J)=-2.
$$

Only J=678 in (2) can acquire the exceptional factor 5678. Therefore

| Triple J | Coefficient order | Order after the Jacobian (5) |
| --- | ---: | ---: |
| 678 | $-3$ | $0$ |
| 478, 458, 456, 278, 258, 256, 238, 236, 234 | $-2$ | $1$ |

Every nonloop-8 term vanishes to first order after pullback. There is no pole in the external collision parameter.

The pattern has an all-rank explanation at the level of row factors: for $n=k+5$, the k-1 cyclic minors on windows containing both colliding columns factor $\varepsilon$, while the target coordinate Jacobian has order k. The exceptional affine determinant consists of the k+1 final cyclic rows. The required generic nonvanishing is certified here for k=3 only; no unproved all-rank determinant assertion is used.

## Unit surviving form

The residue at J=678 is the loop-8 source section. Its three cyclic equations are independent at a generic source point with column 8 zero. One obtains the loop stratum by the positroid boundary chain

$$
\Delta_{678}=0,\qquad
\operatorname{rank}C_{78}\leq1,\qquad C_8=0.
$$

The source canonical form has unit residue along this chain, with the induced orientation. Deleting source label 8 leaves an invertible seven-row external map. Hence

$$
R_{678}\mu=\Omega_{\operatorname{Gr}_{\geq0}(3,7)}
\tag{9}
$$

under the chosen common orientation. Positive diagonal action preserves this pair and its canonical form. Its pullback in (4) is therefore exactly the same minimal form for every positive $\varepsilon$, not merely a constant multiple in the limit.

Combining (5), the order table, and (9) proves

$$
\boxed{\lim_{\varepsilon\to0}\omega^{\mathrm{cand}}_\varepsilon
=\Omega_{\operatorname{Gr}_{\geq0}(3,7)}.}
\tag{10}
$$

Once the ten-term parity candidate is identified with the current $(3,8)$ canonical form, (10) supplies the exact unit internal collision limit required by the next consecutive $(4,9)$ family. The calculation itself establishes (10) for the candidate and does not identify every lower-dimensional limiting real region.

## Computation record

The new script [rank-three-collision-candidate.py](rank-three-collision-candidate.py) imports the coefficient matrix from the independently retained rank-three candidate implementation. Run from this unit with

    uv run --with sympy==1.14.0 work/rank-three-collision-candidate.py

It symbolically verifies the row factors, checks the forty-five required leading determinants at the exact point (8), and records all ten residue orders. The calculation passed once. No old rank-two collision computation was rerun.
