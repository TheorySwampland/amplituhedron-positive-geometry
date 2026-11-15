# Larger separated phase and closed contact

Date: 2026-11-15. Status: complete full-phase classification and closed-contact theorem below, including the uniform-rank extension; independent review pending. In rank three the pairwise and triple contacts are identified exactly. These results do not establish positive geometry of each larger phase or its strict recursive gluing.

## Rank-three phase

Let $Z$ be positive of size $n\times7$. After a cyclic rotation write

$$
I=\{1,2,p,p+1\},\quad G=\{3,\ldots,p-1\},\quad
H=\{p+2,\ldots,n\},\quad g=|G|,\ h=|H|,
$$

with both gaps nonempty. Put $L=L_I$ and $D_I=\{Y\in\operatorname{Gr}(3,7):Y\cap L\ne0\}$. The [parity allocation lemma](corank-one-separated-facet.md#why-the-two-exterior-ranks-add) applies for arbitrary n. At every generic physical-facet source point it gives

$$
(r_G,r_H)=(2,0),(1,1),\text{ or }(0,2).
$$

Define the three closed source regions by the corresponding rank bounds and let their compact images be $P_G,P_M,P_H$:

$$
\begin{aligned}
\Pi_G&=\{C_H=0,\ r(C_G)\leq2\},\\
\Pi_M&=\{r(C_G)\leq1,\ r(C_H)\leq1\},\\
\Pi_H&=\{C_G=0,\ r(C_H)\leq2\}.
\end{aligned}
\tag{1}
$$

These are positroid varieties, with the original positive order and its cyclic convention. Their full-dimensional image criteria and generic fiber dimensions are:

| Phase | Full eleven-dimensional image exactly when | Generic source dimension | Generic fiber dimension when full |
| --- | --- | ---: | ---: |
| $P_G$ | $g\geq3$ | $2g+5$ | $2g-6$ |
| $P_M$ | $g,h\geq2$ | $n+3$ | $n-8$ |
| $P_H$ | $h\geq3$ | $2h+5$ | $2h-6$ |

The [dense phase note](rank-three-phase-variation.md) gives the source calculation and exact dual sign chambers. The full-image sufficiency also follows immediately by retaining three G rows and four anchors for $P_G$, three H rows for $P_H$, or two rows in each gap and four anchors for $P_M$. These are, respectively, the invertible seven-row physical facet or the established eight-row balanced phase. Their images already have dimension eleven.

If $g\leq2$, the outer G source is supported on at most six rows and has image dimension at most nine. If $g=1$ in the mixed source, the rank-one H block forces a supported two-plane on the five rows $I\cup G$, so its image lies in the ten-dimensional Schubert variety $\{Y:\dim(Y\cap L_{I\cup G})\geq2\}$. The reflected statements handle H. These show necessity of the thresholds.

The actual regularized physical facet is the union of its full phases from (1). A vanishing supported coordinate puts the incidence line in a three-row anchor span and has image dimension at most ten; incidence dimension at least two lies in a still smaller stratum. Thus neither can add another eleven-dimensional phase. Lower-dimensional images from an inadmissible allocation are not appended to the regularized facet merely because they satisfy its physical equation.

For n=9, gaps $(2,3)$ give two full phases, mixed and outer H; gaps $(1,4)$ give only outer H. The first three-phase case is n=10 with gaps $(3,3)$. At all larger sizes there are at most these same three allocations.

## Uniform closed-contact theorem

The following result holds in every rank. Let $Z$ be positive of size $n\times(k+4)$ and retain the same separated support I and gaps. For $r+s=k-1$ define

$$
\Pi_{r,s}=\{r(C_G)\leq r,\ r(C_H)\leq s\},\qquad
P_{r,s}=\Phi_Z((\Pi_{r,s})_{\geq0}).
$$

An allocation is full precisely when

$$
g\geq r+1,\qquad h\geq s+1.
\tag{2}
$$

The uniform proof of (2), and the generic fiber dimension $r(g-r-1)+s(h-s-1)$, are recorded in [separated-phase-sign.md](separated-phase-sign.md). Sufficiency embeds the corank-one middle source on $k+5$ selected rows. If, for example, $g=r$, every image has an $(r+1)$-plane in the fixed $(r+4)$-space $L_{I\cup G}$, a Schubert condition of codimension $r+1>1$; it cannot be a full physical facet.

**Theorem.** For two distinct full allocations,

$$
P_{r,s}\cap P_{r',s'}
\subseteq
\{Y:\dim(Y\cap L_I)\geq2\}
=\operatorname{Sing}D_I.
\tag{3}
$$

The right side has dimension $4k-4$, hence codimension three in the physical divisor of dimension $4k-1$. The assertion concerns the *closed* phase regions, including vanishing supported coordinates and zero external bracket entries. It holds for every positive Z.

### Variation input

For a real sequence v, let $\overline{\operatorname{var}}(v)$ be the largest number of sign changes after replacing its zero entries by nonzero signs. For an identically zero block of length m, use the explicit convention $\overline{\operatorname{var}}(0)=m-1$.

The required variation results are the positive-space bound and its nonnegative orthogonal dual: a nonzero vector in a totally positive k-plane has upper variation at most $k-1$; a nonzero vector orthogonal to a totally nonnegative r-plane has upper variation at least r. These are [Karp, Theorem 1.1(ii) and Corollary 1.12(i)](https://arxiv.org/pdf/1503.05622), restating the classical variation theorem and its dual. The zero-block convention is handled separately below, rather than substituted into the theorem's nonzero-vector hypothesis.

### Proof

Quotient the external space by $L_I$, obtaining a k-dimensional space Q. The ordered gap vectors $q_j=Z_j\bmod L_I$, in the order G followed by H, have every ordered k-minor positive. Indeed, augmenting them by the four anchor rows gives an ordered $(k+4)$-minor of Z; moving a G row past the second adjacent anchor pair entails two exchanges, so all such signs are the same.

Suppose a point in two closed phases had $\dim(Y\cap L_I)=1$. Its quotient $\bar Y\subset Q$ is a hyperplane. Choose a nonzero covector $\eta$ annihilating it and write

$$
w=(\eta(q_j))_{j\in G\cup H}=(w_G,w_H).
$$

This is a nonzero vector in a totally positive k-plane, so

$$
\overline{\operatorname{var}}(w)\leq k-1.
\tag{4}
$$

Take a closed positive source lift in $\Pi_{r,s}$. Its outside block projects to $\bar Y$, of rank $k-1$. Since its two gap ranks are bounded by r and s and sum to $k-1$, both attain their bounds and their column spans are independent. Their restricted row spaces are totally nonnegative of ranks r and s. One can see this directly by extending a gap basis with a fixed basis from the other gap and one anchor column: all resulting source maximal minors have a common ordering sign, so the gap Plücker coordinates have a common nonnegative sign.

The source rows project into $\bar Y$, whence

$$
C_Gw_G+C_Hw_H=0.
$$

Independence of the two gap column spans implies $C_Gw_G=0=C_Hw_H$ separately. The dual variation theorem gives

$$
\overline{\operatorname{var}}(w_G)\geq r,\qquad
\overline{\operatorname{var}}(w_H)\geq s
\tag{5}
$$

whenever the corresponding block is nonzero. If one block of w is identically zero, (5) still holds by (2): its length is at least the corresponding rank plus one, and our convention gives upper variation equal to length minus one. A rank-zero gap causes no difficulty.

Applying (5) to the second phase gives lower bounds $r',s'$. Take $r<r'$, so $s>s'$. Zero replacements can be made independently in G and H, and concatenating them never removes an internal sign change. Consequently

$$
\overline{\operatorname{var}}(w)
\geq\overline{\operatorname{var}}(w_G)+\overline{\operatorname{var}}(w_H)
\geq r'+s>k-1,
$$

contradicting (4). This proves (3).

No source-to-sign-flip converse is used. The dense restricted-bracket interpretation agrees with the factorization discussion in [Arkani-Hamed–Thomas–Trnka, Section 6](https://arxiv.org/abs/1704.05069), but the argument above supplies the needed closure statement directly, including all zeros.

## Exact rank-three intersection

Return to k=3 and suppose the indicated phases are full. Define

$$
R_G=\Phi_Z\bigl(\{C_H=0,\ r(C_G)\leq1\}_{\geq0}\bigr),
\qquad
R_H=\Phi_Z\bigl(\{C_G=0,\ r(C_H)\leq1\}_{\geq0}\bigr),
$$

and let $P_I$ be the image of $\operatorname{Gr}_{\geq0}(3,I)\cong\operatorname{Gr}_{\geq0}(3,4)$. Then

$$
\boxed{
P_G\cap P_M=R_G,\qquad
P_H\cap P_M=R_H,\qquad
P_G\cap P_H=P_I.
}
\tag{6}
$$

In particular $P_G\cap P_M\cap P_H=P_I$. Each $R_G$ or $R_H$ has dimension eight when its outer phase is full, whereas $\dim P_I=3$. Thus the codimension-three contact bound is sharp for adjacent allocations.

For the first equality, (3) forces $\dim(Y\cap L_I)\geq2$, so the outside quotient image has rank at most one. In an outer-G positive lift, the gap row space is totally nonnegative and the quotient configuration is positive of rank three. Projection preserves its rank: a nonzero vector in that nonnegative row space has at most one sign change, while a nonzero vector annihilating the positive rank-three configuration has at least three. Therefore $r(C_G)\leq1$. Such a source also belongs to the mixed phase, and this proves equality with $R_G$. The reflected argument gives $R_H$.

For the outer-outer intersection, a quotient image of rank one would be a common projective line represented by a nonzero nonnegative combination of G vectors and a nonzero nonnegative combination of H vectors. A relation between these representatives has at most one sign change, or none if the projective scalar is negative. This contradicts the same positive rank-three kernel bound. The quotient image is therefore zero. Rank preservation makes all exterior columns zero, leaving exactly the unique positive source on I and proving $P_G\cap P_H=P_I$.

The upper dimension bound for $R_G$ is eight by (3). Selecting three G rows and the four anchors gives seven independent external rows and an eight-dimensional source positroid with the selected G block of rank at most one. Its image is contained in $R_G$, proving the matching lower bound. This also makes clear that $R_G$ is generally larger than the four-row core $P_I$.

## Real union and remaining gluing issue

The full phase images are regular closed. A dominant algebraic map from their source positroid variety has maximal differential rank on a dense open subset of its positive cell; its image is open in the smooth real part of $D_I$. Compactness and density show that the closed source image is the closure of that open image.

Equation (3) prevents any new interior from being created by their union. Near a point with $j=\dim(Y\cap L_I)\geq2$, the real Schubert divisor has a local product model with the square determinantal cone $\det M=0$ in $j\times j$ matrices. Its dense rank-$(j-1)$ stratum is locally connected. If a neighborhood were covered by several phase closures, its connected smooth part would be partitioned into finitely many disjoint closed phase pieces, since contacts lie in the singular locus. Only one piece could occur; its closure would already contain the whole neighborhood. Thus the union's interior is exactly the union of the individual phase interiors, and no shared singular contact is promoted to an interior seam.

This is useful real-region control, but it is not a positive-geometry gluing theorem. Different phases may have the same complex recursive boundary closures with different real regions. Codimension-three contact alone does not control their iterated residues or prevent a null union: [the opposite-cube obstruction](codimension-three-gluing-obstruction.md) gives an abstract counterexample to that implication. It is not an amplituhedron counterexample.

Two separate obligations remain beyond the established small-row cases. First, each individual larger phase needs its entire recursive positive geometry; an outer phase is a larger consecutive-four facet on $g+4$ or $h+4$ selected rows, and the mixed phase is a parallel-gap image with generic fiber dimension $n-8$. Second, every shared recursive boundary must be classified and shown to glue with nonzero unit residues. The all-positive closed-contact theorem and the exact rank-three intersection lattice (6) settle neither obligation by themselves.

## Obstruction to an eight-row cover

A direct proposed shortcut for the mixed phase fails already at n=9. It is not generally covered by the known balanced eight-row pieces obtained by retaining the four anchors and at most two labels from each gap. The exact [counterexample and complete positive fiber](rank-three-eight-row-cover-obstruction.md), with [reproduction code](rank-three-eight-row-cover.py), uses $I=1256$, $G=34$, $H=789$, positive Vandermonde rows $Z_i=(1,i,\ldots,i^6)$, and source columns $(1,t_i,t_i^2)^{\mathsf T}$ with

$$
t=(1,2,3,3,4,5,6,6,6).
$$

For its target Y, the G ratio is forced. Normalize the H weights as

$$
\bigl(16(1-s),16s,5+6s\bigr).
$$

The complete positive source fiber is exactly $41/90\leq s\leq49/90$. Both endpoints retain all nine original source columns and arise from vanishing cyclic core minors. The two possible sparse H supports require $s=0$ or $s=1$; their unique six-column cores have maximal minors of both signs. They therefore do not give positive lifts.

This demonstrates the precise obstruction: the anchor-column positivity inequalities cut the feasible fiber strictly inside the gap-weight segment, before a gap coefficient can vanish. It disproves this selected eight-row cover only. The embedded eight-row source used to prove *fullness* of a larger phase remains valid, and no failure of positive geometry is asserted. A replacement decomposition must allow core-minor sections or another construction preserving those inequalities.
