# Disjoint block normality for separated descendants

Date: 2026-11-15. Status: new uniform derivation, independent review pending. The result below proves normality and rational singularities for the corank-one image of a source defined by arbitrary rank bounds on disjoint coordinate blocks. There is no restriction on the number of blocks, the rank, or the generic fiber dimension. It supplies a structural class of normal descendants of the [separated facet source](corank-one-separated-facet.md), including new rank-four examples. It does not establish that every descendant of that source belongs to this class.

## Theorem

Work over $\mathbb C$. Let $E=\mathbb C^n$, let $1\leq k<n$, and let $A_1,\ldots,A_s\subset[n]$ be pairwise disjoint coordinate blocks of sizes $a_i$. Choose bounds $0\leq r_i\leq\min(k,a_i)$ and set

$$
\Pi=\{V\in\operatorname{Gr}(k,E):
\operatorname{rank}(V|_{A_i})\leq r_i\text{ for every }i\}.
\tag{1}
$$

Assume $\Pi$ is nonempty, and give it its reduced structure. For every line $K\subset E$ whose coordinates are all nonzero, the reduced image closure

$$
X_K=\overline{\{(V+K)/K:
V\in\Pi,\ K\not\subset V\}}
\subset\operatorname{Gr}(k,E/K)
\tag{2}
$$

is irreducible, normal, and has rational singularities.

The conclusion applies to the entire closed image, including rank-degenerate blocks and the indeterminacy locus of the rational source projection. The blocks need not be intervals for this complex statement. In a positroid application, the source in (1) must be the actual chosen positroid closure, rather than merely a larger rank variety containing it.

The mechanism is a cohomological calculation on a common-line incidence. Its key inequality eliminates every nontrivial term in nonpositive homological degree of the geometric complex. Thus it proves the image coordinate ring is already normal, rather than only identifying a normal incidence space above it.

## Universal shadow

First, $\Pi$ is irreducible. On the space of $k\times n$ matrices, the constraints in (1) define a product of ordinary determinantal varieties and an unconstrained matrix factor. Restricting to total row rank $k$ gives a nonempty irreducible open subset. Its quotient by row change is $\Pi$.

Define

$$
\mathcal H=\{W\in\operatorname{Gr}(k+1,E):
\text{there exists }V\in\Pi\text{ with }V\subset W\}.
\tag{3}
$$

The flag incidence over $\Pi$ is a projective bundle with fiber $\mathbb P(E/V)$, so $\mathcal H$ is a closed irreducible variety.

Choose a frame of $W$. Restricting coordinate functions to $W$ gives block maps

$$
M_i:\mathbb C^{a_i}\longrightarrow F,
\qquad F\simeq W^*,\quad \dim F=k+1.
$$

A hyperplane $V\subset W$ is specified by its annihilator line $\ell\subset W^*$. Its block rank is

$$
\operatorname{rank}(V|_{A_i})
=\operatorname{rank}(M_i\bmod\ell).
\tag{4}
$$

Put $e_i=a_i-r_i$. Equation (4) is at most $r_i$ if and only if there is an $e_i$-plane $R_i\subset\mathbb C^{a_i}$ such that

$$
M_i(R_i)\subset\ell.
\tag{5}
$$

This equivalence is valid at every block rank: it just chooses an $e_i$-plane in the kernel of the quotient map. No assumption of a unique witness line or of maximal block ranks is used.

Consequently, the frame pullback of $\mathcal H$ is the full-total-row-rank open subset of the affine incidence image defined by (5), with an additional affine factor for unconstrained columns.

## Common-line incidence

Let

$$
B=\mathbb P(F)\times\prod_{i=1}^s
\operatorname{Gr}(e_i,\mathbb C^{a_i}),
\qquad
\mathcal M=\bigoplus_i
\operatorname{Hom}(\mathbb C^{a_i},F).
$$

On $\mathbb P(F)$ let $\mathcal L$ be the tautological line and let $Q=F/\mathcal L$, of rank $k$. On the $i$th Grassmannian let $R_i$ be the tautological bundle, of rank $e_i$. Write $A=\mathbb C[\mathcal M]$.

The incidence variety

$$
Z=\{((M_i),\ell,(R_i)): M_i(R_i)\subset\ell\}
\subset\mathcal M\times B
\tag{6}
$$

is the total space of a vector subbundle of the trivial bundle $\mathcal M\times B$. In particular it is smooth and irreducible. Its projection $q:Z\to\mathcal M$ is proper, because $B$ is projective. Let $Y\subset\mathcal M$ be its reduced image.

The quotient bundle of the trivial bundle in (6) is $\bigoplus_i\operatorname{Hom}(R_i,Q)$. Its dual, which occurs in the Koszul complex, is therefore

$$
\xi=\bigoplus_i R_i\otimes Q^*.
\tag{7}
$$

This is also the incidence of the inward star quiver with central subrepresentation dimension one and leaf subrepresentation dimensions $e_i$. For more than three leaves, no Dynkin orbit-closure theorem is being invoked. The affine image need not be a single orbit closure.

The geometric technique gives a complex representing the proper derived pushforward, with homological terms

$$
F_d=\bigoplus_{j\geq0}
H^j(B,\bigwedge^{d+j}\xi)\otimes A(-d-j).
\tag{8}
$$

Here homological degree $d$ is cohomological degree $-d$. This is the vector-bundle Koszul construction in [Lőrincz–Weyman, Section 2, equation (2)](https://arxiv.org/html/1801.00193v1), originating in Weyman's geometric technique. We use the construction itself; the separate Dynkin hypothesis of their Theorem 3.6 is unnecessary below.

## Leaf cohomology inequality

Consider one leaf with $a=e+r$, and a partition $\lambda=(\lambda_1,\ldots,\lambda_e)$ appearing in $\bigwedge(R\otimes Q^*)$. Thus $\lambda$ has at most $e$ rows and at most $k$ columns. Put $l=\ell(\lambda)$, the number of nonzero rows.

The Bott weight for $S_\lambda R$ on $\operatorname{Gr}(e,e+r)$ can be written

$$
(\underbrace{0,\ldots,0}_{r},\lambda_1,\ldots,\lambda_e).
$$

After adding the decreasing staircase, the first block consists of the consecutive integers $e,\ldots,e+r-1$. The entry from row $i$ of $\lambda$ is $\lambda_i+e-i$. Hence nonzero cohomology requires, for every $i$, either

$$
\lambda_i\geq r+i
\qquad\text{or}\qquad
\lambda_i\leq i-1.
\tag{9}
$$

An intermediate value repeats one of the consecutive entries and makes the entire cohomology vanish. The rows of the first kind form an initial segment of length $p$; each crosses all $r$ entries in the first block. Therefore the only possible nonzero cohomology degree is

$$
j=rp.
\tag{10}
$$

If $\lambda\ne0$, then $p\geq1$. Since $\lambda_p\geq r+p$, the first $p$ rows contain at least $p(r+p)$ boxes. Each of the remaining $l-p$ nonzero rows contains at least one. It follows that

$$
|\lambda|-j
\geq p(r+p)+(l-p)-rp
=p^2+l-p
\geq l.
\tag{11}
$$

The same inequality holds for $\lambda=0$, with $j=l=0$. It also covers $r=0$, when the Grassmannian is a point and the cohomology degree is zero. An $e=0$ factor contributes only the zero partition.

The proof uses the precise Bott weight convention for tautological bundles; replacing $R$ by $R^*$ would give a different calculation.

## Central cohomology inequality

Cauchy's formula decomposes an exterior summand of (7) into

$$
\left(\boxtimes_i S_{\lambda_i}R_i\right)
\otimes\bigotimes_i S_{\lambda_i'}Q^*,
\qquad
t=\sum_i|\lambda_i|.
\tag{12}
$$

Decompose the central tensor product into Littlewood–Richardson summands $S_\mu Q^*$. If $l_i=\ell(\lambda_i)$, the first-row inequality for this product is

$$
\mu_1\leq\sum_i(\lambda_i')_1
=\sum_i l_i.
\tag{13}
$$

For $S_\mu Q^*$ on $\mathbb P(F)$, append zeros so that $\mu$ has $k$ parts. Its Bott weight is

$$
(-\mu_k,\ldots,-\mu_1,0).
$$

After adding the staircase, the entry corresponding to $\mu_i$ is $i-\mu_i$, and the final entry is zero. Thus the bundle is acyclic if $\mu_i=i$ for any $i$. Otherwise its cohomology is in degree

$$
h=\#\{i:\mu_i>i\}.
\tag{14}
$$

For $\mu\ne0$ and nonzero cohomology, $h\geq1$ and $\mu_h\geq h+1$. In particular,

$$
h\leq\mu_1-1\leq\sum_i l_i-1.
\tag{15}
$$

If at least one $\lambda_i$ is nonzero, every central summand $\mu$ has positive total size, so this is the relevant case.

## Coordinate ring and rational singularity

Suppose a nontrivial summand in (12) has nonzero cohomology. The total cohomology degree on $B$ is $j=h+\sum_i j_i$, by the product decomposition and the Bott calculation. Combining (11) and (15), its homological degree in (8) satisfies

$$
\begin{aligned}
d
&=t-j
=\sum_i(|\lambda_i|-j_i)-h\\
&\geq\sum_i l_i-h
\geq1.
\end{aligned}
\tag{16}
$$

The trivial summand contributes $H^0(B,\mathcal O_B)=\mathbb C$ in degree zero, and no higher cohomology. Consequently

$$
F_d=0\quad(d<0),\qquad F_0=A.
\tag{17}
$$

There are two separate consequences. First, the derived pushforward represented by (8) has no positive cohomological degrees, because its complex is supported in nonpositive cohomological degrees. It also has no negative cohomology, since it is the derived pushforward of the sheaf $\mathcal O_Z$. Hence

$$
R^i q_*\mathcal O_Z=0\quad(i>0).
\tag{18}
$$

Second, $F_0=A$ says that the natural map

$$
A\longrightarrow\Gamma(Z,\mathcal O_Z)
\tag{19}
$$

is surjective. Its kernel is exactly the prime ideal of the reduced image $Y$. Therefore $q_*\mathcal O_Z=\mathcal O_Y$, and

$$
\mathcal O_Y\xrightarrow{\sim}Rq_*\mathcal O_Z.
\tag{20}
$$

Normality is already explicit: $\Gamma(Z,\mathcal O_Z)$ is integrally closed, since $Z$ is smooth and integral, and (19) identifies it with the coordinate ring of $Y$. For rational singularities, apply [Kovács, *A characterization of rational singularities*, Theorem 1](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs__A_characterization_of_rtl_singularities.pdf) to the proper map $q:Z\to Y$ and the derived isomorphism (20). Its source is smooth, and the natural map has a left inverse. This theorem does not require $q$ to be birational.

This also explains why no dense quiver orbit, generic uniqueness of the incidence witness, or fiberwise base-change assertion is needed. The vanishing in (18) comes from the global Koszul calculation, rather than from the cohomology of individual fibers.

## Frame and kernel descent

Add the unconstrained column factor and restrict the affine incidence image $Y$ to total row rank $k+1$. Both operations preserve normality and rational singularities. This is the frame bundle of $\mathcal H$ from (3), locally a product with $\operatorname{GL}_{k+1}$. These properties descend through that local product, proving them for $\mathcal H$.

Let $\mathcal S$ be the tautological bundle on $\mathcal H$, and form the projective bundle

$$
\mathcal J=\mathbb P(\mathcal S)
=\{(K,W):K\subset W,\ W\in\mathcal H\}.
$$

It is irreducible, normal, and has rational singularities. Write $\mathcal J^\circ$ for the open set where $K$ has full coordinate support. The diagonal coordinate torus preserves (1) and (3). With $K_0=\mathbb C(1,\ldots,1)$, normalizing the last coordinate of $K$ to one gives an algebraic product

$$
\mathcal J^\circ\simeq
(\mathbb C^*)^{n-1}\times\mathcal H_{K_0},
\qquad
\mathcal H_K=\{W\in\mathcal H:K\subset W\}.
\tag{21}
$$

Explicitly, for $K=\mathbb C(k_1,\ldots,k_{n-1},1)$ apply $\operatorname{diag}(k_1,\ldots,k_{n-1},1)^{-1}$ to $W$. Equation (21) implies irreducibility, normality, and rational singularities of every full-support fiber $\mathcal H_K$.

Finally identify $\{W:K\subset W\}$ with $\operatorname{Gr}(k,E/K)$. For any $V\in\Pi$ avoiding $K$, the point $V+K$ belongs to $\mathcal H_K$, proving one inclusion in (2). Conversely, for every $W\in\mathcal H$ choose a witness $V\subset W$. The lines of $W$ avoiding $V$ form a dense open set of $\mathbb P(W)$. Thus points of $\mathcal J^\circ$ with some witness avoiding $K$ are dense. This condition is torus invariant, so under (21) it is a product with a dense subset of the fixed fiber. Its closure in each $\mathcal H_K$ is therefore the whole fiber. This proves $X_K=\mathcal H_K$ and completes the theorem.

The fixed-kernel argument is an explicit product descent, not a claim that arbitrary linear sections of a normal variety are normal.

## Two-block equation

For two disjoint constrained blocks with maps $M_G,M_H$ and bounds $r,s$, the affine shadow admits a particularly short set-theoretic description:

$$
\operatorname{rank}M_G\leq r+1,\qquad
\operatorname{rank}M_H\leq s+1,\qquad
\operatorname{rank}[M_G\ M_H]\leq r+s+1.
\tag{22}
$$

Indeed, if both block ranks attain $r+1,s+1$, the last inequality says their image spaces have a common line, which is the required $\ell$. If only one block attains its upper value, choose $\ell$ in that block image; the other block already satisfies its quotient rank bound. If neither attains its upper value, every line works. The three inequalities are necessary by lifting quotient spans through a line.

This description includes all rank degenerations. The theorem proves normality of its reduced variety. No additional assertion that the displayed minors generate its scheme ideal is needed here.

## Rank-four application

For $(k,n)=(4,9)$ and gap sizes $(2,3)$, use

$$
G=\{3,4\},\qquad H=\{7,8,9\},\qquad
\Pi_{G,H}=\{\operatorname{rank}C_G\leq1,
\operatorname{rank}C_H\leq2\}.
\tag{23}
$$

Its source dimension is $20-3-2=15$, and its full separated-facet projection is birational by [the source theorem](corank-one-separated-facet.md). The present result proves normality for every further source obtainable by imposing only disjoint block rank bounds. In particular it applies to the nonempty sources

$$
\operatorname{rank}C_{12}\leq r_{12},\quad
\operatorname{rank}C_{34}\leq r_{34},\quad
\operatorname{rank}C_{56}\leq r_{56},\quad
\operatorname{rank}C_{789}\leq r_{789},
\tag{24}
$$

with $r_{12},r_{56}\leq2$, $r_{34}\leq1$, $r_{789}\leq2$, and total allowed rank at least four. This includes loops, deeper rank drops, and the four constrained-block source with ranks $(1,1,1,2)$. The latter is outside the three-leaf Dynkin shortcut; its source dimension is nine. The proof also allows refinements into smaller disjoint blocks whenever the resulting source is exactly of the form (1).

For positive external data, the kernel has full coordinate support. Thus these are normal complex images for every positive external matrix, with no genericity restriction on that matrix.

The result is uniform in $k,n$. In particular the entire two-block family with arbitrary gap-rank bounds is covered, not just the defect-one allocation of the corank-one separated facet. The statement for arbitrary $n$ still assumes a one-dimensional external kernel; it does not change a higher-corank amplituhedron map into a corank-one map.

## Closed product corollary

There is a recursively closed class to which the theorem gives full positive geometry. Partition $[k+5]$ into cyclically consecutive blocks $A_1,\ldots,A_s$, choose $1\leq r_i\leq a_i$ with $\sum_i r_i=k$, and assume every proper factor satisfies

$$
r_i=1\quad\text{or}\quad r_i=a_i-1.
\tag{25}
$$

The source (1) is then the direct-sum positroid

$$
\Pi=\prod_i\operatorname{Gr}(r_i,A_i).
\tag{26}
$$

Indeed, the sum of the block ranks is at most $k$ and the whole matrix has rank $k$, forcing all block ranks to attain their bounds and their column spans to form a direct sum. In row-space coordinates this is precisely (26). Its nontrivial positive factors are projective simplices: $\operatorname{Gr}_{\geq0}(1,a_i)$ or $\operatorname{Gr}_{\geq0}(a_i-1,a_i)$. A full-rank factor $r_i=a_i$ is a point of fixed coloops.

Assume at least two factors are proper, so that $r_i<a_i$ for at least two indices. The corank-one map of (26) is birational. To see this, fix a generic source matrix $C$ and use the affine fiber parameter $u\in\mathbb C^k$, so another lift has columns $C_j+\kappa_j u$, where $(\kappa_j)$ spans the external kernel. On a proper block $A_i$, the vector $(\kappa_j)_{j\in A_i}$ generically does not belong to the row span of $C_{A_i}$. The block rank bound consequently forces $u$ into the column span of $C_{A_i}$. Two distinct proper-block spans intersect only at zero, so $u=0$.

Every source boundary face still has a disjoint-block presentation. In a rank-one factor, a simplex face makes some columns loops and leaves a rank-one condition on its remaining support. In a corank-one factor $\operatorname{Gr}(a_i-1,a_i)$, vanishing coordinates of its defining kernel line become fixed coloops; on the remaining support $S$, the factor is $\operatorname{Gr}(|S|-1,S)$. Fixed coloops require no extra equation: the total rank bound on their complement forces them into the row space. Combining the factors therefore expresses each closed face using rank bounds on disjoint supports, together with disjoint loop blocks.

All complex image closures in the source-face recursion are normal by the theorem. The [uniform birational source-to-image induction](twist-fiber-rigidity.md) now proves that the entire compact image of (26) is a positive geometry for every positive external matrix. Its canonical form is the birational pushforward of the product source form; the induction accounts for contracted source faces and the unit residues on actual image boundaries. This is a closed-pair assertion, rather than only a statement on the dense product cell.

For the balanced rank-four facet, the choice

$$
(A_1,A_2,A_3,A_4)=(12,34,56,789),
\qquad(r_1,r_2,r_3,r_4)=(1,1,1,1)
\tag{27}
$$

gives a five-dimensional descendant of (23). Its source is $\mathbb P^1\times\mathbb P^1\times\mathbb P^1\times\mathbb P^2$, and its entire closed image is a positive geometry by this corollary.

## Positive geometry scope and remaining gap

For a birational positroid source, the [uniform corank-one reduction](twist-fiber-rigidity.md) already supplies the actual frontier, the source canonical-form transfer, and the recursive boundary mechanism once all required descendant images are normal. The theorem above removes that normality requirement for every required descendant which has a disjoint-block presentation (1). If an entire required recursion stays in this class, that reduction proves the closed image pair is a positive geometry.

There is no assertion that the whole rank-four separated-facet recursion stays in this class. A source facet can impose an additional interval rank involving a gap and neighboring physical columns, while retaining the original gap condition. For example, the nested condition

$$
\operatorname{rank}C_{56789}\leq3
\tag{28}
$$

together with (23) is not the disjoint product used in this proof. The separate [two-chain theorem](separated-quiver-extension.md#two-chain-theorem) proves normality and rational singularities for sources prescribed by two disjoint nested chains of coordinate-rank bounds, with nondecreasing kernel defects. Compatible kernel flags identify the universal shadow with an open injection slice of a one-step type A quiver image. Thus the slice argument includes all rank degenerations and retains every full-support kernel.

In the rank-four example, that theorem covers (28), its further condition $\operatorname{rank}C_{156789}\leq3$, and the doubly nested source obtained by adding both $\operatorname{rank}C_{1234}\leq2$ and $\operatorname{rank}C_{56789}\leq3$ to (23). Their source and image dimensions are respectively fourteen, thirteen, and twelve. The [same note](separated-quiver-extension.md) also identifies the complete shadow of the crossing first descendant $\operatorname{rank}C_{34567}\leq3$ by two Plücker equations; its target's normality was already known, while the exact source-to-shadow identification is the added result.

These extensions do not classify all recursively required source constraints. General crossing interval systems still need a compatible incidence or another normality mechanism, and the disjoint or two-chain presentation cannot be assumed merely because the parent has two separated gaps.

The achieved result is therefore a uniform normality theorem for the disjoint class, with a concrete higher-rank application and a precise structural boundary. Full positive geometry of the balanced $(4,9)$ facet remains open in this note.
