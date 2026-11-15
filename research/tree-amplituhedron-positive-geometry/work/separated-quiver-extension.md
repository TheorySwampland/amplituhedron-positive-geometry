# Nested constraint extension for a separated source

Research date: 2026-11-15. Status: complete complex-image derivation, independent review pending. Two disjoint chains of nested coordinate-rank constraints have normal corank-one image closures with rational singularities. The proof uses a type A one-step quiver and an explicit open injection slice. It extends the disjoint-block argument to genuinely nested constraints.

For the $(k,n)=(4,9)$ separated source with $\operatorname{rank}C_{34}\leq1$ and $\operatorname{rank}C_{789}\leq2$, this proves new thirteen- and twelve-dimensional descendant image models. A separate overlapping first-boundary calculation identifies its entire universal shadow with two Plücker equations, including all block-rank degenerations. These results do not establish the full recursive positive geometry of the rank-four separated facet.

## Two chain theorem

Let $E=\mathbb C^n$ and fix two chains of coordinate subsets

$$
I_1\subset\cdots\subset I_p,\qquad
J_1\subset\cdots\subset J_q,
\qquad I_p\cap J_q=\varnothing.
$$

Write $a_i=|I_i|$, $b_j=|J_j|$. Prescribe rank bounds $r_i,s_j\leq k$ such that

$$
0\leq r_i-r_{i-1}\leq a_i-a_{i-1},\qquad
0\leq s_j-s_{j-1}\leq b_j-b_{j-1},
$$

where the index-zero quantities are zero. Thus the kernel defects

$$
e_i=a_i-r_i,\qquad f_j=b_j-s_j
$$

are nondecreasing along their respective chains. Assume the following rank locus has a nonempty full-row-rank matrix locus:

$$
\Pi=\{V\in\operatorname{Gr}(k,E):
\operatorname{rank}(V|_{I_i})\leq r_i,\quad
\operatorname{rank}(V|_{J_j})\leq s_j\}.
\tag{1}
$$

**Theorem.** For every kernel line $K\subset E$ with all coordinate entries nonzero, the reduced closure of the image of (1) in $\operatorname{Gr}(k,E/K)$ is normal and has rational singularities.

The assertion concerns the whole rank locus (1). In the applications below it is a positroid variety. No assertion that an arbitrary separately selected component has the same image is needed.

## Universal shadow and compatible kernel flag

The source rank locus is irreducible. For one chain, choose an image flag of dimensions $r_i$ in $\mathbb C^k$ and require the columns in $I_i$ to lie in its $i$th member. This is a vector-bundle incidence over a flag variety and maps properly onto the entire matrix rank locus, including rank-degenerate points. The two largest coordinate blocks are disjoint, so their matrix rank loci form a product, with a free factor for the remaining columns. Taking the full-rank open subset and then the row-frame quotient proves irreducibility of (1).

Define its universal shadow

$$
\mathcal H=\{W\in\operatorname{Gr}(k+1,E):
\text{some }V\in\Pi\text{ satisfies }V\subset W\}.
$$

Choose a frame for $W$, and put $U=W^*\cong\mathbb C^{k+1}$. The coordinate restrictions give maps

$$
M_I:E_{I_p}\to U,\qquad M_J:E_{J_q}\to U.
$$

A source hyperplane $V\subset W$ corresponds to a line $\lambda\subset U$. The rank constraints on the first chain are equivalent to

$$
\dim\ker\bigl(E_{I_i}\xrightarrow{M_I}U/\lambda\bigr)\geq e_i.
\tag{2}
$$

Since these kernels are nested and the $e_i$ are nondecreasing, (2) is equivalent to existence of a compatible flag

$$
R_1\subset\cdots\subset R_p,\qquad
R_i\subset E_{I_i},\quad\dim R_i=e_i,\quad M_I(R_p)\subset\lambda.
\tag{3}
$$

Indeed, extend $R_{i-1}$ inside the next kernel to dimension $e_i$. This proves equivalence at every rank-degenerate point, rather than only where all constrained blocks attain their generic rank. The same statement holds for the second chain with subspaces $S_j$ of dimensions $f_j$.

## Type A representation and the fixed inclusion slice

Use the quiver

$$
E_{I_1}\longrightarrow\cdots\longrightarrow E_{I_p}
\longrightarrow U
\longleftarrow E_{J_q}\longleftarrow\cdots\longleftarrow E_{J_1}.
\tag{4}
$$

Its underlying graph is $A_{p+q+1}$. The ambient dimension vector is

$$
\alpha=(a_1,\ldots,a_p,k+1,b_q,\ldots,b_1),
$$

and the subrepresentation dimension vector is

$$
\beta=(e_1,\ldots,e_p,1,f_q,\ldots,f_1).
$$

For arbitrary quiver maps, the one-step incidence image is irreducible. Since a Dynkin quiver has finitely many representation orbits, that image is one orbit closure. It is normal with rational singularities by [Lőrincz–Weyman, *Free resolutions of orbit closures of Dynkin quivers*, Definition 1.1 and Theorem 3.6](https://arxiv.org/html/1801.00193v1). Their definition allows a nonbirational incidence projection.

Restrict all arrows internal to the two chains to be injective. This is an open subset of the representation space. The product of general linear groups at the chain vertices acts transitively on such tuples of injections, and admits algebraic local sections: on matrix-minor charts, choose a frame for each injection image and an ordered complement successively along the chain. Consequently the restricted incidence image is Zariski locally the product of the injection-parameter space with the slice on which all these arrows are the fixed coordinate inclusions.

This slice has normality and rational singularities by smooth product descent. By (2)–(3), it is exactly the affine universal shadow for the prescribed coordinate chains. The argument is an open homogeneous-slice argument; it does not infer normality of an arbitrary closed linear section of a normal orbit closure.

Unused coordinate columns give a free affine factor. Restrict the total coordinate matrix to row rank $k+1$ and divide by its frame change group. Grassmannian frame charts are Zariski locally trivial, so normality and rational singularities descend to $\mathcal H$.

Finally form $\mathbb P(\mathcal S_{\mathcal H})$, parametrizing $(K,W)$ with $K\subset W$. Its open part where $K$ has full coordinate support is a product of the coordinate torus with any fixed-kernel fiber, because diagonal matrices preserve every rank condition in (1). The fiber is the quotient-image closure: the transverse witnesses $K\not\subset V$ are dense, and the torus trivialization transports this density to every full-support kernel. This is exactly the fixed-kernel argument of [rank-three-four-block.md](rank-three-four-block.md#fixed-external-kernel), with $k+1$ in place of four. Normality and rational singularities therefore descend to the desired image, proving the theorem.

## New rank four descendant

Start with

$$
\Pi_0=\{V\in\operatorname{Gr}(4,9):
\operatorname{rank}C_{34}\leq1,\quad
\operatorname{rank}C_{789}\leq2\}.
$$

The following three descendant sources have two-chain presentations. Their projection is birational because the generic line spanned by columns $34$ meets the generic plane spanned by columns $789$ trivially, leaving no corank-one fiber direction.

| Additional source condition | Bounded affine permutation | Source and image dimension | Quiver |
| --- | --- | --- | --- |
| $\operatorname{rank}C_{56789}\leq3$ | $[6,7,4,10,8,11,9,12,14]$ | 14 | $A_4$ |
| $\operatorname{rank}C_{156789}\leq3$ | $[6,7,4,11,8,10,9,12,14]$ | 13 | $A_4$ |
| $\operatorname{rank}C_{1234}\leq2$, $\operatorname{rank}C_{56789}\leq3$ | $[3,7,4,10,8,11,9,14,15]$ | 12 | $A_5$ |

The first row is the nested first boundary also treated by the separated-facet route. The other two are deeper nested applications beyond a pair of ambient divisor conditions.

For the twelve-dimensional source, the quiver and subdimension vector are explicitly

$$
\mathbb C^2\longrightarrow\mathbb C^4\longrightarrow\mathbb C^5
\longleftarrow\mathbb C^5\longleftarrow\mathbb C^3,
\qquad\beta=(1,2,1,2,1).
$$

The largest coordinate blocks are $1234$ and $56789$. Thus the theorem supplies normality and rational singularities of the entire twelve-dimensional image for every positive $9\times8$ external matrix, including its complex rank-degenerate locus.

For traceability, an exact finite basis computation gave respectively 96, 87, and 86 bases. The bases were all four-subsets satisfying the displayed rank-count inequalities. Their cyclic greedy minima reconstructed exactly the same basis sets through the Grassmann-necklace Gale inequalities; this certifies that these matroids are positroids. The resulting affine permutations have lengths $6,7,8$, giving dimensions $20-6,20-7,20-8$. This was a new computation for these three sources, not a rerun of the rank-three catalog.

## An overlapping first boundary

Consider instead

$$
\Pi_\times=\{V\in\Pi_0:\operatorname{rank}C_{34567}\leq3\}.
\tag{5}
$$

The added interval overlaps $789$ in label 7 and contains $34$. Its generic rank condition is equivalent to $\Delta_{4567}=0$ after using the nonzero parallel pair $34$. An exact basis/Gale calculation gives 97 bases, affine permutation

$$
[6,8,4,7,10,11,9,12,14],
$$

and source dimension fourteen. It is consequently a codimension-one positroid descendant of $\Pi_0$, with birational projection.

Let $W\in\operatorname{Gr}(5,9)$ and abbreviate the coordinate-map images by

$$
A=\operatorname{im}M_{34},\qquad
B=\operatorname{im}M_{789},\qquad
C=\operatorname{im}M_{34567},
$$

as subspaces of $W^*$, so $A\subset C$. The entire reduced universal shadow of (5) is exactly

$$
\boxed{\Delta_{34789}(W)=0,\qquad\Delta_{34567}(W)=0.}
\tag{6}
$$

Necessity follows because a witness line $\lambda$ makes the quotient dimensions of $A,B,C$ at most $1,2,3$, respectively. Thus $\dim(A+B)\leq4$ and $\dim C\leq4$.

For sufficiency, set $a=\dim A\leq2$ and $b=\dim B\leq3$. Equations (6) say $\dim(A+B)\leq4$ and $\dim C\leq4$.

* If $a=2$ and $b=3$, choose $0\ne\lambda\subset A\cap B$. Such a line exists by the first equation, and lies in $C$ because $A\subset C$.
* If $a=2$ and $b\leq2$, choose any line $\lambda\subset A$. It again lies in $C$.
* If $a\leq1$ and $b=3$, the only required block reduction is that of $B$. If $\dim C\leq3$, take any line in $B$. If $\dim C=4$, use $\dim(B\cap C)\geq3+4-5=2$ to choose $\lambda\subset B\cap C$.
* If $a\leq1$ and $b\leq2$, both gap bounds already hold. When $\dim C=4$, choose a line in $C$; otherwise choose any line in $W^*$.

In every case, quotienting by the chosen line gives all three source rank bounds. This proves (6) even when one or both gap blocks drop rank.

## Geometry of the two shadow minors

The supports in (6) overlap in the three labels $347$. On the open locus where those three columns have rank three, quotienting by their span reduces (6) to two independent $2\times2$ determinant equations, one on columns $89$ and one on columns $56$. Their zero locus is irreducible. The complement, where the shared three-column block has rank at most two, has codimension three in the full $5\times9$ frame space. It cannot contain another irreducible component of an ideal generated by two equations. Therefore the entire two-minor intersection is irreducible.

In the auxiliary coordinate order

$$
(8,9,3,4,7,5,6,1,2),
$$

both five-column supports are consecutive. Their two zero divisors are positroid divisors in this common auxiliary order. The compatible splitting makes their intersection reduced and its irreducible components positroid varieties. The irreducibility just proved therefore identifies the whole shadow as one normal positroid variety with rational singularities. Equivalently, this is the established [two-divisor geometry](two-divisor-geometry.md) applied in the universal Grassmannian.

After fixing a full-support kernel, the image of (5) is

$$
D_{1256}\cap D_{1289}\subset\operatorname{Gr}(4,8).
$$

Indeed the complements of the two shadow minor supports are respectively $1256$ and $1289$. Its normality was already covered by the uniform two-divisor theorem; the new information here is the exact overlapping source and the rank-degenerate shadow identification, not a new claim about arbitrary pairs of divisors.

## Limit of the chain argument

A naive coordinate-inclusion quiver for the overlapping source has the diamond

$$
E_7\longrightarrow E_{34567}\longrightarrow W^*,\qquad
E_7\longrightarrow E_{789}\longrightarrow W^*,
$$

with equality of the two composite maps, together with $E_{34}\to E_{34567}$. Its underlying graph contains a cycle, and the equality of composites is an additional quiver relation. Hence the unrestricted Dynkin one-step theorem does not apply to that presentation. Formula (6) resolves this particular case by eliminating the common witness line directly.

For two disjoint nested chains, no such cycle or relation occurs, so theorem (1) applies at arbitrary chain length. For three or more chains with nontrivial nesting, the underlying tree can cease to be Dynkin even though the disjoint-block case is covered by the separate general shadow theorem. Extending the cohomological argument to such nested trees, or finding similarly exact shadow equations for further overlaps, remains a concrete next problem.
