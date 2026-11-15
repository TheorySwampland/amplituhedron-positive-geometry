# Singular boundary route

The physical Schubert incidence rank is preserved by the amplituhedron map on every nonnegative source plane. Consequently, singular strata of individual physical divisors also lift to entire positroid cells, and their positive image components are unirational. This does not yet prove normality or rational singularities of arbitrary recursive boundary varieties.

Status: complete derivations of the incidence lemma and its consequences below, using the standard sign-variation theorem; exploratory reduction for the remaining singularity question. The general positive-geometry proposition remains unresolved. Recorded 2026-11-15; results await a separately commissioned independent review.

## Incidence rank lemma

Let $Z\in\mathbb R^{n\times(k+4)}$ have all ordered maximal minors positive. Write $V=\operatorname{rowspan}(C)\in\operatorname{Gr}_{\geq0}(k,n)$, $Y=VZ$, and let $I=\{i,i+1,j,j+1\}$ be four distinct cyclic labels. Let $E_I\subset\mathbb R^n$ be the coordinate subspace supported on $I$, and $L_I=\operatorname{span}\{Z_a:a\in I\}\subset\mathbb R^{k+4}$. Then

\[
\dim(Y\cap L_I)=\dim(V\cap E_I)=k-\operatorname{rank}(C_{I^c}).
\tag{1}
\]

This holds for every positive $Z$, not only for generic $Z$, and for every representative $C$ of $V$.

To prove it, project to $Q=\mathbb R^{k+4}/L_I$, which has dimension $k$. The images of the rows $Z_a$, $a\in I^c$ in increasing order, form an $(n-4)\times k$ matrix $M$. For any $k$-subset $T\subset I^c$, its maximal minor is, up to one common nonzero scalar,

\[
\det M_T=\det\begin{pmatrix}Z_T\\ Z_I\end{pmatrix}.
\]

With $I$ in increasing order, the ordering sign of this determinant is independent of $T$. A nonwrapping adjacent pair contributes an even number of inversions. If one pair wraps around $n,1$, its contribution has parity $k$. After a single choice of orientation for $Q$, all ordered maximal minors of $M$ are therefore positive.

Use the standard variation facts, with zeros omitted when counting sign changes:

* Every $v\in V$ has $\operatorname{var}(v)\leq k-1$.
* Every nonzero $u\in\ker(M^{\mathsf T})\subset\mathbb R^{n-4}$, equivalently a nonzero row vector satisfying $uM=0$, has $\operatorname{var}(u)\geq k$.

These are the nonnegative-plane variation characterization and its positive-plane orthogonal-complement version; see [Karp, Sign variation, the Grassmannian, and total positivity](https://arxiv.org/abs/1503.05622v3). When $n-4=k$, the kernel is zero and the second assertion is vacuous.

If $v\in V$ and $vZ\in L_I$, then $v_{I^c}M=0$. Deleting coordinates cannot increase sign variation, so $v_{I^c}=0$. Thus

\[
\{v\in V:vZ\in L_I\}=V\cap E_I.
\]

The map $v\mapsto vZ$ is injective on $V$: a nonzero vector in the kernel of a positive rank-$(k+4)$ matrix has at least $k+4$ sign changes, whereas vectors in $V$ have at most $k-1$. Taking dimensions proves (1). The final equality in (1) is the rank-nullity theorem for restriction to $I^c$.

The same proof works when $I$ is just one cyclic adjacent pair, with a rank-$(k+2)$ quotient matrix. More generally it works in even $m$ for a union of disjoint cyclic adjacent pairs of total size at most $m$, but only $m=4$ is needed here.

## Positroid description of singular rank conditions

Let $\mathcal B(V)=\{T:|T|=k,\ \Delta_T(V)\ne0\}$ be the matroid basis set. Standard matroid rank gives

\[
k-\operatorname{rank}(C_{I^c})
=\min_{T\in\mathcal B(V)}|T\cap I|.
\tag{2}
\]

Indeed, the maximal cardinality of an independent subset of $I^c$ is its matrix rank, and such an independent subset extends to a basis of all columns. Combining (1) and (2), for $1\leq r\leq\min(k,4)$,

\[
\dim(Y\cap L_I)\geq r
\quad\Longleftrightarrow\quad
|T\cap I|\geq r\quad\text{for every }T\in\mathcal B(V).
\tag{3}
\]

The right side depends only on the positroid cell of $V$. Therefore the inverse image in the nonnegative Grassmannian of any finite combination of these rank conditions is a union of entire positroid cells. Equality conditions also have this property.

There is also an exact simultaneous-feasibility criterion. For physical supports \(I_a\) and lower bounds \(r_a\),

\[
\mathcal A\cap\bigcap_a\{Y:\dim(Y\cap L_{I_a})\geq r_a\}\ne\varnothing
\quad\Longleftrightarrow\quad
\exists T\in\binom{[n]}k\ \text{with }|T\cap I_a|\geq r_a\text{ for every }a.
\tag{4}
\]

For the forward implication, choose any nonzero basis of a preimage plane and apply (3) for every \(a\). Conversely, the coordinate \(k\)-plane supported on such a \(T\) is nonnegative and has exactly that basis; its image satisfies every rank condition by (3). This generalizes the hitting-set test to simultaneous singular-rank conditions, without genericity assumptions.

For the physical divisor

\[
D_I=\{Y\in\operatorname{Gr}(k,k+4):\dim(Y\cap L_I)\geq1\},
\]

the singular locus is $\{Y:\dim(Y\cap L_I)\geq2\}$. Thus (3) treats its singular locus, not merely its vanishing bracket. This improves the rank-one criterion in [the obstruction route](obstruction-route.md).

The closure of the positive image of such a rank locus is a finite union of closures of rational images of positroid varieties. Since positroid varieties are rational, each irreducible component of this closure is unirational. The justification is exactly the finite-union argument in [the transfer route](m2-transfer.md): every nonnegative positroid cell is Zariski dense in its complex positroid variety, and the amplituhedron map is rational and defined on the cell. This conclusion concerns the closure of the positive locus; it does not assert unirationality of every complex component of the unrestricted incidence intersection.

## Additional physical vanishing on the singular locus

If $\dim(Y\cap L_I)\geq r$, and $J$ is another physical four-label support satisfying $ |I\setminus J|<r$, then

\[
Y\in D_J.
\tag{5}
\]

For every nonzero basis $T$, equation (3) implies $ |T\cap I|\geq r$. At most $ |I\setminus J|$ of these labels can lie outside $J$, so $T\cap J\ne\varnothing$. The rank-one case of (3), applied to $J$, proves (5).

In particular,

\[
\operatorname{Sing}(D_I)\cap\mathcal A
\ \subseteq\!
\bigcap_{\substack{J\text{ physical}\\|I\cap J|\geq3}}
D_J.
\tag{6}
\]

For $k\geq2$, hence $n\geq6$, there is a physical support $J\ne I$ sharing three labels with $I$. If the two edges of $I$ are separated, extend one edge by one step outward while retaining the other; if $I$ is four consecutive cyclic labels, shift that four-label block by one position. Thus a singular point of one physical divisor in the amplituhedron cannot be isolated from all other physical vanishing conditions.

The word “physical” here means the bracket support type. At small or extreme $(n,k)$, not every such hypersurface is a genuine codimension-one component of the amplituhedron boundary. Accordingly, (6) alone does not show that every singular point is an intersection of distinct actual facets, nor that the complete recursive boundary stratification is generated by divisor intersections and these incidence ranks.

## Projection theorem limitation

Normality and rational singularities of positroid source varieties do not automatically descend under the amplituhedron map. The relevant established results have stronger map hypotheses:

* [Knutson, Lam and Speyer, Projections of Richardson varieties](https://arxiv.org/html/1008.3939v2), Theorem 4.5, Corollary 4.7 and Theorem 4.8, concern the homogeneous projection $G/B\to G/P$. They prove cohomological triviality and then normality and rational resolutions for projected Richardson varieties. The amplituhedron quotient changes the ambient vector-space dimension and is initially rational, so it is not that morphism.
* [Lam, Amplituhedron cells and Stanley symmetric functions](https://arxiv.org/html/1408.5531v2), Example 4.5, gives a degree-two projection at $(n,k,m)=(8,2,4)$. Consequently the generic quotient map on arbitrary positroid varieties cannot uniformly have connected fibers or be cohomologically trivial. This example does not disprove normality of its image. Proposition 4.13 says that degree does not increase on dimension-preserving positroid boundaries; this is potentially useful inside the closure of a degree-one BCFW cell.
* [Billey and Coskun, Singularities of Generalized Richardson Varieties](https://sites.math.washington.edu/~billey/papers/Billey.Coskun.pdf), Theorem 3.3 and Remark 3.4, pages 1476–1478, provide a more general contraction criterion. Besides a normal source with rational singularities, it requires vanishing of higher cohomology and surjectivity of restriction on sections for sufficiently high powers of a pulled-back ample bundle. These are additional obligations, not consequences of unirationality.

A useful model for trying the last criterion is the graph closure

\[
\Gamma_{\Pi,K}=
\overline{\{(V,W):V\in\Pi,\ V\cap K=0,\ W=V+K\}}
\subset\operatorname{Fl}(k,k+\dim K;n),
\qquad K=\ker Z.
\]

Projecting to $W\supset K$ models the image in $\operatorname{Gr}(k,\mathbb C^n/K)$. Proving that this graph has the required singularities and the needed direct-image/cohomological properties is substantive unfinished work.

## Remaining target

For a normal projective unirational boundary variety with rational singularities, a resolution identifies its global canonical sections with those upstairs, and those sections vanish. This would give the required uniqueness at that boundary. The incidence lemma supplies unirationality for a larger class of relevant positive loci, but does not supply normality, extension across singularities, or the existence and normalization of recursive residues.

The next constructive target is a recursive boundary class closed under taking actual Euclidean boundaries, whose varieties admit suitable graph or incidence resolutions with rational singularities. The rank-preservation lemma makes individual physical Schubert singularities accessible to this program; intersections can have further singularities that need a separate argument.
