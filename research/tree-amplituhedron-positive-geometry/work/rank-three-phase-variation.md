# Rank-three phase variation

Date: 2026-11-15. Status: complete full-phase threshold and strict dual-hyperplane image classification for arbitrary n; independent review pending. This note classifies the hyperplanes attained by a phase, not every target plane in a fixed hyperplane fiber. Positive geometry of the individual larger-n phases is not asserted.

## Source phase and fullness

Let $Z$ be a positive $n\times7$ matrix and write

$$
I=\{1,2,p,p+1\},\quad
G=\{3,\ldots,p-1\},\quad
H=\{p+2,\ldots,n\},
\qquad g=|G|,\quad h=|H|.
$$

Assume both gaps are nonempty. The [parity allocation lemma](corank-one-separated-facet.md#why-the-two-exterior-ranks-add), which does not require corank one, says that at a nondegenerate supported-line point the two exterior ranks sum to two. The three source phase closures are therefore

$$
\begin{aligned}
\Pi_G&=\{C_H=0,\ r(C_G)\leq2\},\\
\Pi_M&=\{r(C_G)\leq1,\ r(C_H)\leq1\},\\
\Pi_H&=\{C_G=0,\ r(C_H)\leq2\}.
\end{aligned}
\tag{1}
$$

The defining rank conditions are cyclic interval conditions; the top cells in these varieties are nonnegative positroid cells. On their generic rank-two exterior locus their allocations are respectively $(2,0),(1,1),(0,2)$.

**Fullness theorem.** Their positive images have dimension eleven, the physical-facet dimension, exactly under the following conditions:

| Phase | Condition for full dimension | Generic source dimension | Generic fiber dimension when full |
| --- | --- | ---: | ---: |
| $\Pi_G$ | $g\geq3$ | $2g+5$ | $2g-6$ |
| $\Pi_M$ | $g,h\geq2$ | $n+3$ | $n-8$ |
| $\Pi_H$ | $h\geq3$ | $2h+5$ | $2h-6$ |

For the G phase, select any three labels in G and retain the four labels in I. These seven external rows form an invertible matrix. The source cyclic divisor with the three selected G columns of rank at most two is eleven-dimensional and maps isomorphically to the corresponding Schubert divisor. Its closed positive image is contained in the full G phase, proving fullness for every positive Z. If $g\leq2$, the selected configuration has at most six rows, so its whole Grassmannian has dimension at most nine. The H case is reflected.

For the mixed phase, select two labels from each gap. The resulting eight-row balanced source phase has eleven-dimensional image by the established rank-three eight-point argument; it embeds in $\Pi_M$ by inserting loops. Thus $g,h\geq2$ suffices. If, for example, $g=1$, the condition $r(C_H)\leq1$ gives a supported source two-plane on the five labels $I\cup G$. Its image lies in

$$
\{Y:\dim(Y\cap L_{I\cup G})\geq2\},
$$

a ten-dimensional Schubert variety. Hence that mixed phase is not full, regardless of the size of H. The source dimensions in the table follow from the disjoint-block determinantal codimensions. Dominance onto the eleven-dimensional divisor gives the generic fiber dimensions by the dimension theorem.

At nine points there can be two full phases but never three. The first three-phase case occurs at ten points with gap lengths $(3,3)$.

## Dual quotient and a sign bound

Put $L=L_I$ and $Q=\mathbb R^7/L$, of dimension three. For labels outside I let $q_j$ be the image of $Z_j$ in Q, in the order G followed by H. Choose the quotient orientation by the four ordered I rows. Moving a G row past the second supported pair creates two transpositions, so every ordered three-minor of the q configuration is positive.

For a target on the rank-one incidence locus $\dim(Y\cap L)=1$, the six-plane $Y+L$ is a hyperplane. Its annihilator gives a unique dual point

$$
[\eta]\in\mathbb P(Q^*),\qquad
w_j=\eta(q_j).
\tag{2}
$$

Restrict first to the open set where every $w_j$ is nonzero, and write $\operatorname{var}(w)$ for the number of sign changes in the ordered sequence. Then

$$
\operatorname{var}(w_G,w_H)\leq2.
\tag{3}
$$

An elementary proof uses four selected q rows. Their unique relation has alternating coefficient signs, because all ordered three-minors are positive. If w had three sign changes, choose four alternating entries; evaluating their relation by $\eta$ would give a sum of nonzero terms of one sign, a contradiction.

On a dense point of a source phase, its rank-r gap configuration can be represented by a strictly positive rank-r matrix $B_J$, and

$$
B_Jw_J=0.
\tag{4}
$$

For r=1, its positive coefficients force w to take both signs. For r=2, a zero-free kernel vector has at least two sign changes. One elementary argument for the latter is to place the positive rank-two columns in increasing slope order. If w had at most one sign change, its positive and negative weighted sums would lie in the strictly separated cones of a prefix and suffix of that column order, and could not be equal. A word with no sign change cannot annihilate a positive rank-two configuration either.

Consequently each dense phase satisfies $\operatorname{var}(w_J)\geq r_J$. The same necessary inequality holds at every point of its closed positive image for which all w entries remain nonzero: approximate by dense positive source points, where the nonzero target signs are stable.

## Exact strict dual image

**Theorem.** On the locus where all entries of w are nonzero, the dual hyperplanes attained by each full phase are exactly the following sign-pattern sets:

$$
\begin{array}{c|cc}
&\operatorname{var}(w_G)&\operatorname{var}(w_H)\\ \hline
\Pi_G&2&0\\
\Pi_M&1&1\\
\Pi_H&0&2.
\end{array}
\tag{5}
$$

In every row, there is no sign change at the G/H join. There is also no sign change between the last and first entries in the cyclic quotient order. After an overall sign choice, the full word has the form $+\cdots+,-\cdots-,+\cdots+$, with the two changes distributed between the gaps as in (5).

Necessity follows from (3)–(4). We give constructions proving sufficiency; these establish existence of a phase point over every displayed dual hyperplane, rather than merely the existence of some allowed covector chamber.

### Outer phase construction

Suppose w on G has two changes, say the signs $+,-,+$. Choose any strictly increasing nonnegative slopes $t_i$. There exist positive numbers $\lambda_i$ such that

$$
\sum_{i\in G}\lambda_iw_i=0,
\qquad
\sum_{i\in G}\lambda_it_iw_i=0.
\tag{6}
$$

To see this, choose positive weights separately within the three sign runs. Their weighted mean slopes are $\mu_1<\mu_2<\mu_3$. Give the first and third runs total masses x and y with $y/x=(\mu_2-\mu_1)/(\mu_3-\mu_2)$, and give the middle run mass $x+y$. Divide these positive masses by $|w_i|$ to obtain the $\lambda_i$. Then the matrix with columns $\lambda_i(1,t_i)^\mathsf T$ is strictly positive of rank two and annihilates w.

Embed the G columns as $C_i=\lambda_i(0,1,t_i)^\mathsf T$ in a rank-three matrix and make H loops. Let $T_0=\max t_i$, choose $K>T_0+1$ and $M>4K+4T_0$, and take the four I columns in their order to be

$$
(1,0,0),\quad(1,1,-K),\quad(1,4,M),\quad(1,3,M-K).
\tag{7}
$$

Every allowed ordered three-minor is positive: two G columns give the positive slope difference; the two same-side I columns give $K+t_i$ or $K-t_i$; the cross-side pairs and the four I triples are positive by the chosen bound on M. The only vanishing three-minors are those forced by three G labels or an H loop. Thus this lies in the dense G source cell.

Equations (6) and $\eta|_L=0$ imply that its target lies in the hyperplane $\ker\eta$. The positive rank-two configuration on G retains rank two after projection to Q, so the target has $Y\cap L$ a line and $Y+L=\ker\eta$. This proves attainability in the first row of (5). Cyclically exchanging the two supported pairs gives the H case.

### Mixed phase construction

Suppose w has one change in each gap. Choose strictly positive weights $\lambda_i$ on G and $\mu_j$ on H with

$$
\sum_{i\in G}\lambda_iw_i=0,
\qquad
\sum_{j\in H}\mu_jw_j=0.
$$

The corresponding positive combinations $g=\sum\lambda_iZ_i$ and $h=\sum\mu_jZ_j$ lie in $\ker\eta$. Their quotient directions in Q are independent. Indeed, after a common positive affine normalization the q rows are the vertices of a strictly convex polygon; the convex hulls of the two separated vertex blocks G and H are disjoint, so their positive cones cannot give the same projective direction.

The six rows $(Z_1,Z_2,g,Z_p,Z_{p+1},h)$ are therefore independent. Choose any strictly positive $3\times6$ core matrix in this order and split its g and h columns using the positive weights above. This gives a dense point of $\Pi_M$. Its target lies in $\ker\eta$, and the two independent exterior directions ensure rank-one incidence with L. Hence the middle row of (5) is attained as well.

The affine normalization used here follows directly from positivity: the covector $v\mapsto\det(q_{\rm first},v,q_{\rm last})$ is positive on all interior rows, and a sufficiently small perturbation makes it positive on the two endpoints too. Normalizing by it makes all ordered triangle orientations positive, hence gives the stated strict convex polygon.

## Consequence and limitation

The three strict dual images in (5) are disjoint. In particular, the interiors of distinct full phase regions cannot overlap: an open overlap would contain a rank-one-incidence point avoiding the finitely many covector hyperplanes $w_j=0$, contradicting (5). Each full phase is regular closed, since its compact positive source image is the closure of the full-rank image of its dense smooth positive cell.

For fixed n the number of strict dual sign chambers in the G phase is $\binom{g-1}{2}$, in the mixed phase $(g-1)(h-1)$, and in the H phase $\binom{h-1}{2}$. To realize any chosen two switch positions, cut the normalized convex polygon by a line meeting the two corresponding boundary edges. This gives every required sign word. The total is $\binom{n-6}{2}$. These are chambers of the *dual-hyperplane image*, not a count of connected components of a full phase.

This theorem does not say that a target Y belongs to a phase whenever its dual hyperplane has the corresponding sign word. Its three-plane fiber must still satisfy the phase's positive-image conditions. Nor does the argument by itself prove a closed-contact description at $w_j=0$ or at $\dim(Y\cap L)\geq2$. The stronger closed-contact argument is developed separately in [the larger-n phase note](rank-three-larger-n-phase.md). Finally, the positive geometry of the larger mixed phases and the strict recursive gluing remain separate tasks; the fullness and dual classification do not supply their boundary canonical forms.
