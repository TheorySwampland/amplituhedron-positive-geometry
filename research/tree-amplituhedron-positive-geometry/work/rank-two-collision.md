# Adjacent collision limit of the seven point form

The canonical eight-form of $\mathcal A_{7,2,4}$ has a finite transverse limit when two adjacent external rows coalesce and the remaining six rows stay independent. Its limit is the canonical form of the corresponding nonnegative $\operatorname{Gr}(2,6)$. This supplies the form limit required at an internal base face of the rank-three consecutive-facet family.

Status: exact rational-form derivation, 2026-11-15; independent review pending. The statement concerns the generic point of the collision divisor. It does not identify every lower-dimensional limit of the real region.

## Transverse collision

After a twisted cyclic relabeling and a target basis change regular at the limit, suppose the first six rows are the identity and

\[
Q_\varepsilon=
\begin{pmatrix}
I_6\\
-\alpha_1&\alpha_2&-\alpha_3&\alpha_4&-\alpha_5&\alpha_6
\end{pmatrix},
\]

where

\[
\alpha_i=\varepsilon c_i+O(\varepsilon^2)\quad(1\leq i\leq5),
\qquad c_i>0,\qquad
\alpha_6=1+O(\varepsilon).
\tag{1}
\]

All ordered six-minors are positive for $\varepsilon>0$, and the last row tends to row 6. Condition (1) is the transverse case: the five maximal minors containing both colliding rows vanish to order one, while the two minors obtained by omitting one of the pair remain nonzero.

The generic internal base collision in the rank-three tail configuration has precisely this property. Two adjacent tail rows differ by $u_iZ_i$; every maximal minor containing both has first-order coefficient a positive sum of ordered seven-minors of the original external matrix. At the generic point of $u_i=0$, all other supported coefficients are positive, so those coefficients are nonzero.

## Reduction to a fixed external matrix

Put

\[
Z_0=\begin{pmatrix}I_6\\-1&1&-1&1&-1&1\end{pmatrix},
\qquad G_\varepsilon=\operatorname{diag}(\alpha_1,\ldots,\alpha_6).
\]

Then $Q_\varepsilon=D_\varepsilon Z_0G_\varepsilon$, where $D_\varepsilon$ rescales the first six rows by $\alpha_i^{-1}$ and leaves row 7 unchanged. These row scalings are positive. Therefore

\[
\mathcal A(Q_\varepsilon)=\mathcal A(Z_0)G_\varepsilon,
\qquad
\Omega_{Q_\varepsilon}(Y)=\Omega_{Z_0}(YG_\varepsilon^{-1}).
\tag{2}
\]

Equation (2) follows from the all-positive seven-point theorem and transport under an ambient isomorphism; it is not an assumption about a singular pushforward at $\varepsilon=0$.

On the pivot chart

\[
Y=\begin{pmatrix}1&0&a&b&c&d\\0&1&e&f&g&h\end{pmatrix},
\]

renormalizing the first two columns of $YG_\varepsilon^{-1}$ gives

\[
(a',b',c',d')=
\left(\frac{\alpha_1}{\alpha_3}a,
\frac{\alpha_1}{\alpha_4}b,
\frac{\alpha_1}{\alpha_5}c,
\frac{\alpha_1}{\alpha_6}d\right)
\]

and the analogous second row with $\alpha_2$ in the numerator. Its eight-dimensional Jacobian is

\[
J_\varepsilon=
\frac{\alpha_1^4\alpha_2^4}
{\alpha_3^2\alpha_4^2\alpha_5^2\alpha_6^2}
=O(\varepsilon^2),
\tag{3}
\]

with nonzero leading coefficient. The six primed coordinates other than $d',h'$ stay generically finite; $d',h'$ vanish to first order.

## Orders of the six terms

Use the six terms in [the explicit rank-two form](rank-two-form.md). Exact polynomial valuation in the substitution $d=\varepsilon D$, $h=\varepsilon H$ gives:

| Term | Order of its rational coefficient |
| --- | ---: |
| $R_{67}$ | $-2$ |
| $R_{47}$ | $-1$ |
| $R_{45}$ | $-1$ |
| $R_{27}$ | $-1$ |
| $R_{25}$ | $-1$ |
| $R_{23}$ | $-1$ |

Here $a,b,c,e,f,g,D,H$ are independent generic variables. The computation factors each term exactly and compares the lowest nonzero powers of $\varepsilon$ in its numerator and denominator. It uses no floating-point sample. The [retained script](rank-two-collision.py) reproduces these orders using the existing determinant definition of the terms.

The loop-7 term

\[
R_{67}\,\mu=
-\frac{\mu}{a\,h\,(af-be)(bg-cf)(ch-dg)}
\]

is the canonical form of $\operatorname{Gr}_{\geq0}(2,6)$ on the first six external rows. Positive diagonal action preserves that region and this canonical form. Hence its pullback in (2) is exactly the same form, for every $\varepsilon>0$.

Each other term has order $-1$ before the coordinate Jacobian. Combining with (3) gives order at least $+1$. The remaining finite diagonal coordinate ratios do not change these generic valuations. Therefore

\[
\boxed{\ \lim_{\varepsilon\to0}\Omega_{Q_\varepsilon}
=\Omega_{\operatorname{Gr}_{\geq0}(2,6)}.\ }
\tag{4}
\]

There is no pole in the base collision parameter. The normalization in (4) is one, not an unspecified scalar.

## Limit of the region

At the singular external matrix, merging the adjacent source columns preserves nonnegative minors and realizes the ordinary nonnegative $\operatorname{Gr}(2,6)$ image. There can nevertheless be additional lower-dimensional limits from source planes supported on the colliding pair, where the limiting projection loses rank. Such limits contain the common external ray and lie in a four-dimensional locus of $\operatorname{Gr}(2,6)$.

These limits do not supply another eight-dimensional component and do not alter the rational limit (4). Their role in deeper boundary pairs is a separate geometric question. In particular, the finite form limit does not justify discarding them from a compactification without inspecting its parent boundary region.
