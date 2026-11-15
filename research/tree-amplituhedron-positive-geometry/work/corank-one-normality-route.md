# Corank one graph and image regularity

Research date: 2026-11-15. Status: complete derivation of the graph theorem, the codimension-one image theorem, rationality through a birational descendant, canonical-form uniqueness for every normal image, and the complete-intersection criterion below; independent review pending. General image normality remains unresolved. A stronger abstract descent shortcut is disproved in [linear-incidence-normality.md](linear-incidence-normality.md).

## Result

Let $E=\mathbb C^n$, let $\Pi\subset\operatorname{Gr}(k,E)$ be a positroid variety, and let $K\subset E$ be a line with every coordinate nonzero. Write $W$ for the reduced image closure of the rational quotient map

$$
\Pi\dashrightarrow\operatorname{Gr}(k,E/K).
$$

The completed graph has a useful uniform description:

$$
\Gamma_K=\{(V,H):V\in\Pi,\ V\subset H\subset E,\ \dim H=k+1,\ K\subset H\}.
\tag{1}
$$

The following conclusions hold for every such $K$, including the alternating kernel of every positive corank-one external matrix.

* The **full incidence scheme** $\Gamma_K$ is irreducible and normal with rational singularities. It equals the graph closure; no extra incidence component must be discarded.
* The proper projection $q:\Gamma_K\to W$, $(V,H)\mapsto H/K$, has reduced projective-linear scheme-theoretic fibers.
* $W$ is normal with rational singularities on an open subset whose complement has codimension at least two. In particular, $W$ satisfies $R_1$ everywhere.
* Consequently, Serre's condition $S_2$ alone would prove that $W$ is normal. The additional concern about divisors missed by the ordinary affine projection domain is removed by the completed graph.
* There exists a positroid descendant $\Pi'\subset\Pi$ whose quotient map is birational onto the same complex image $W$. In particular, every corank-one positroid image is rational, strengthening the earlier stable-rationality statement.
* If $W$ is normal of positive dimension, then $H^0(W,\omega_W)=0$, regardless of the original generic fiber dimension. Thus canonical-form uniqueness does not require a further rational-singularity theorem for $W$.
* If $\Pi$ is scheme-theoretically a complete intersection of nonbasis Plücker hyperplanes, then $W$ is normal with rational singularities. This last hypothesis is substantial and is not asserted for general positroids.
* Under that complete-intersection hypothesis, every nonnegative relative twist of the completed graph has vanishing higher direct images. Its full relative section algebra is generated in degree one, and the resulting main affine kernel cone is normal with rational singularities.

The source inputs are torus invariance, normality and rational singularities of positroid varieties, and their scheme-theoretic definition by nonbasis Plücker coordinates. These are supplied by Knutson–Lam–Speyer, [*Positroid Varieties: Juggling and Geometry*, Theorems 5.13 and 5.15](https://arxiv.org/abs/1111.3660). The graph and image deductions below are separate arguments.

## Universal incidence and torus trivialization

Allow the kernel line to vary, and form

$$
\mathscr G=\{(V,H,K):V\in\Pi,\ V\subset H,\ \dim H=k+1,\ K\subset H,\ \dim K=1\}.
\tag{2}
$$

First choose $H/V$, a line in the rank-$n-k$ universal quotient bundle restricted to $\Pi$. Then choose a line $K$ in the resulting rank-$k+1$ bundle $H$. Thus $\mathscr G\to\Pi$ is a tower of two projective bundles, with fibers $\mathbb P^{n-k-1}$ and $\mathbb P^k$. It is irreducible, normal, and has rational singularities. These properties are local for the Zariski topology, and the bundle charts are products with smooth affine spaces. Rational-singularity preservation and descent for such products follow by taking the product of a resolution with the affine space and using faithful flatness on its higher direct images.

Let $T\subset\mathbb P(E)$ be the open coordinate torus of lines with no zero coordinate. Fix $K_0=[1:\cdots:1]$. On the chart with first coordinate one, write $K=[1:a_2:\cdots:a_n]$ and define

$$
D(K)=\operatorname{diag}(1,a_2,\ldots,a_n).
$$

The diagonal torus preserves $\Pi$ scheme-theoretically. Hence

$$
T\times\Gamma_{K_0}\longrightarrow\mathscr G|_T,
\qquad
(K,(V,H))\longmapsto(D(K)V,D(K)H,K)
\tag{3}
$$

is an isomorphism, with inverse obtained by applying $D(K)^{-1}$. The left factor $T$ is smooth. Normality and rational singularities of $\mathscr G|_T$ therefore descend to $\Gamma_{K_0}$, and (3) gives the same conclusion for every $K\in T$.

The dimension calculation is

$$
\dim\mathscr G=\dim\Pi+n-1,
\qquad \dim T=n-1,
\qquad \dim\Gamma_K=\dim\Pi.
$$

Irreducibility follows from (3) as well. The locus of $V\in\Pi$ not containing $K$ is nonempty: otherwise torus invariance would force every $V\in\Pi$ to contain every diagonal translate of $K$, whose span is all of $E$. Over that open locus the unique $H$ is $V+K$. Thus $\Gamma_K\to\Pi$ is an isomorphism there. Since the full scheme (1) is irreducible and reduced, it is exactly the completed graph of the quotient map.

This argument avoids assuming that a blowup of a normal source is normal. It proves the required property for this particular graph using the torus action.

## Projective fiber and global rank bound

Fix $Y\in\operatorname{Gr}(k,E/K)$ and put $H_Y$ equal to its inverse image in $E$. The fiber in (1) is

$$
\Pi\cap\operatorname{Gr}(k,H_Y),
\qquad \operatorname{Gr}(k,H_Y)\cong\mathbb P^k.
$$

The latter Grassmannian is linearly embedded in the Plücker projective space. Because the ideal of $\Pi$ inside $\operatorname{Gr}(k,E)$ is generated by nonbasis Plücker coordinates, its restriction is an ideal of homogeneous linear forms on this $\mathbb P^k$. Therefore every nonempty scheme-theoretic fiber is a reduced projective linear space.

Locally on the target Grassmannian, the incidence is described by

$$
M(Y)u=0,\qquad [u]\in\mathbb P^k.
\tag{4}
$$

Let $r$ be the rank of $M$ over $\mathbb C(W)$ and set $d=k-r$. On an open set where a nonzero $r\times r$ minor is invertible, Gaussian elimination over the image domain turns (4) into $r$ pivot equations with $d+1$ free homogeneous variables. All residual coefficient equations vanish in the domain because they vanish over its function field. Thus $q$ is a Zariski-locally trivial $\mathbb P^d$-bundle over the maximal-rank open subset $W^{\mathrm{max}}$.

An affine chart in that bundle is a product with $\mathbb A^d$. Normality and rational singularities of $\Gamma_K$ imply those of $W^{\mathrm{max}}$ by the same product descent used above.

If an irreducible rank-drop stratum $B\subset W$ has coefficient rank $r-\delta$, its fibers have dimension $d+\delta$. Properness of $q$ means that every point of $W$ is reached. Its inverse image over $B$ is a proper subset of the irreducible $\Gamma_K$, so

$$
\dim B+d+\delta\leq\dim\Gamma_K-1
=\dim W+d-1.
$$

Hence

$$
\operatorname{codim}_W B\geq\delta+1.
\tag{5}
$$

Every codimension-one point of $W$ consequently lies in $W^{\mathrm{max}}$. Since a normal variety is regular in codimension one, $W$ satisfies $R_1$. By [Serre's criterion](https://stacks.math.columbia.edu/tag/031O), proving $S_2$ is now the only remaining condition for normality.

This improves the affine rank-bound argument in [global-obstruction.md](global-obstruction.md): (5) applies to the entire complex projective image, including points whose graph preimages lie over the indeterminacy locus of the original quotient map.

## Uniqueness on a normal birational image

Suppose now that $q:\Gamma_K\to W$ is birational, that $W$ is normal, and that $D=\dim W>0$. Then

$$
H^D(W,\mathcal O_W)=0,
\qquad H^0(W,\omega_W)=0.
\tag{10}
$$

Here $\omega_W$ is the dualizing canonical sheaf. On a normal variety it is the reflexive extension of top differential forms from the smooth locus. This gives the uniqueness required when a rational top form with prescribed simple poles and residues has been constructed. It does not assert that all higher direct images of $\mathcal O_{\Gamma_K}$ vanish.

The key improvement over the usual fiber-dimension bound is

$$
\operatorname{Supp}R^i q_*\mathcal O_{\Gamma_K}
\subset\{y:\dim q^{-1}(y)\geq i+1\}
\qquad(i\geq1).
\tag{11}
$$

To prove it without a flat-base-change assumption, work over the local ring $A=\mathcal O_{W,y}$ with maximal ideal $\mathfrak m$, and set $\mathcal I=\mathfrak m\mathcal O_{\Gamma_K}$. Its zero scheme is the actual scheme-theoretic fiber $F\cong\mathbb P^e$. For every $j\geq0$, the layer

$$
\mathcal G_j=\mathcal I^j/\mathcal I^{j+1}
$$

is a quotient of a finite direct sum of $\mathcal O_F$: use generators of $\mathfrak m^j/\mathfrak m^{j+1}$ to obtain the surjection. If $e>0$, a presentation

$$
0\longrightarrow\mathcal K_j\longrightarrow\mathcal O_F^{N_j}
\longrightarrow\mathcal G_j\longrightarrow0
$$

gives $H^e(F,\mathcal G_j)=0$, since $H^e(\mathbb P^e,\mathcal O)=0$ and coherent cohomology in degree $e+1$ vanishes on $F$. Cohomology in degrees greater than $e$ vanishes as well. For $e=0$, every positive cohomology group vanishes.

The exact sequences between successive infinitesimal neighborhoods therefore imply

$$
H^i(\Gamma_K\times_W\operatorname{Spec}A,
\mathcal O/\mathcal I^j)=0
\quad\text{for }i\geq\max(e,1),\ j\geq1.
$$

The [theorem on formal functions](https://stacks.math.columbia.edu/tag/02OC) identifies the inverse limit with the completion of $(R^i q_*\mathcal O_{\Gamma_K})_y$. Faithful flatness of completion then proves the stalk vanishes for these $i$, which is (11). Only the top cohomology of each layer is used; lower cohomology of the layers is not assumed to vanish.

Because the generic fiber is a point, (5) says that the locus with fiber dimension at least $e>0$ has codimension at least $e+1$. Combining this with (11) gives

$$
\operatorname{codim}_W\operatorname{Supp}R^i q_*\mathcal O_{\Gamma_K}
\geq i+2
\qquad(i\geq1).
\tag{12}
$$

Normality and proper birationality give $q_*\mathcal O_{\Gamma_K}=\mathcal O_W$. Consider the Leray spectral sequence

$$
E_2^{p,i}=H^p(W,R^i q_*\mathcal O_{\Gamma_K})
\Longrightarrow H^{p+i}(\Gamma_K,\mathcal O_{\Gamma_K}).
$$

The only possible incoming differential to $E_r^{D,0}$ has source with initial term

$$
H^{D-i-1}(W,R^i q_*\mathcal O_{\Gamma_K}),\qquad i=r-1\geq1.
$$

Its cohomological degree exceeds the support dimension $D-i-2$ from (12), so it vanishes. There is no outgoing differential from the bottom row. Thus the edge map

$$
H^D(W,\mathcal O_W)\hookrightarrow H^D(\Gamma_K,\mathcal O_{\Gamma_K})
\tag{13}
$$

is injective. The right side is zero: $\Gamma_K$ has rational singularities and is birational to the rational positroid variety $\Pi$, so a smooth projective resolution has vanishing positive-degree structure-sheaf cohomology.

Finally, top-degree duality gives

$$
H^0(W,\omega_W)\cong H^D(W,\mathcal O_W)^*.
$$

This specific duality does **not** require $W$ to be Cohen–Macaulay. It is [Stacks Project, Lemma 48.27.1(6)](https://stacks.math.columbia.edu/tag/0FVU), applied with $\mathcal F=\mathcal O_W$; equivalently, it is the lowest-degree part of duality for the dualizing complex. The canonical sheaf is $S_2$ by the same lemma and agrees with top forms on the smooth locus, so normality identifies it with the usual reflexive canonical sheaf. This proves (10).

For comparison, if every graph fiber has dimension at most one, the formal-functions argument actually gives $R^i q_*\mathcal O_{\Gamma_K}=0$ for all $i>0$. A normal birational image in that narrower situation has rational singularities. Fibers of dimension two or more are not eliminated by the general argument; (12) is sufficient for uniqueness even when their lower formal cohomology remains unknown.

## A birational descendant for every image

For every $\Pi$ and every all-coordinate-nonzero $K$, there is a positroid variety $\Pi'\subset\Pi$ such that

$$
\Pi'\dashrightarrow W
\quad\text{is birational.}
\tag{14}
$$

First take $K$ to be the alternating kernel of a real positive $n\times(n-1)$ external matrix. The quotient map is defined on the entire nonnegative Grassmannian: a nonzero alternating kernel vector has more sign changes than a vector in a nonnegative $k$-plane can have when $k<n$.

For a point $Y$ in the positive image of $\Pi$, the full nonnegative source fiber is a compact convex polytope in the affine lift coordinates of [global-obstruction.md](global-obstruction.md). The Plücker embedding of its projective ambient fiber $\operatorname{Gr}(k,H_Y)\cong\mathbb P^k$, where $H_Y$ is the inverse image of $Y$ in $E$, is linear. The subset belonging to $\Pi$ is cut out by its nonbasis Plücker equations. Each such Plücker function is nonnegative on the full fiber, so their common zero set is a face of that polytope. In particular, every vertex of this nonempty face is a vertex of the full fiber.

Choose such a vertex $V_*$. The coefficient normals of all active Plücker inequalities span the entire $k$-dimensional affine lift space. Otherwise a nonzero direction orthogonal to them would allow sufficiently small moves in both directions while preserving every active equality and every strict inequality, contradicting extremality.

Let $\Pi_*$ be the minimal positroid variety containing $V_*$. It is a descendant of $\Pi$, and its nonbasis equations are exactly those active Plücker equations. Their coefficient matrix consequently has rank $k$ at $V_*$. The affine Gaussian-elimination argument therefore identifies a neighborhood of $V_*$ in $\Pi_*$ with a neighborhood of $Y$ in its image closure $W_*$; this is an algebraic local isomorphism, not only an injective positive parametrization. In particular, $\Pi_*\dashrightarrow W_*$ is birational and $\dim\Pi_*=\dim W_*$.

There are only finitely many positroid descendants. The positive images of the descendants obtained this way cover the whole positive image of $\Pi$. That image is Zariski dense in $W$, because the source positive cell is Zariski dense in $\Pi$ and the quotient map is defined there. Thus the finitely many closed varieties $W_*$ cover $W$. Irreducibility of $W$ implies that at least one $W_*$ equals $W$, proving (14) for the positive alternating kernel.

For an arbitrary complex $K$ with all coordinates nonzero, a diagonal change of coordinates takes the alternating kernel line to $K$ while preserving $\Pi$ and every positroid descendant scheme-theoretically. It induces an isomorphism of the two quotient vector spaces and their Grassmannian image varieties. Hence (14) holds for every such $K$.

Positroid varieties are rational, so (14) proves that $W$ is rational. If $W$ is also normal and has positive dimension, apply the preceding uniqueness theorem to the completed graph of $\Pi'$ to obtain

$$
H^0(W,\omega_W)=0
\tag{15}
$$

without any restriction on the generic fiber dimension of the original source $\Pi$. This also reduces the general image-normality question to birational positroid projections. It does not say that a single chosen descendant covers the entire original positive region, that its image boundaries agree with the regularized boundaries of that region, or that the region is a positive geometry. Only its complex image closure must be all of $W$.

## Complete intersection criterion

Assume in addition that $\Pi$ has codimension $c$ in $\operatorname{Gr}(k,E)$ and is cut out scheme-theoretically by $c$ nonbasis Plücker coordinates. Consider the full smooth incidence bundle

$$
G_K=\{(V,H):\dim V=k,\ \dim H=k+1,\ V\subset H,\ K\subset H\}
\xrightarrow{q_0} X=\operatorname{Gr}(k,E/K).
$$

It is a $\mathbb P^k$-bundle. The $c$ equations of $\Pi$ pull back to equations of $\Gamma_K$ in $G_K$. The graph theorem gives $\dim\Gamma_K=\dim\Pi$, so these equations have codimension $c$ in the smooth ambient $G_K$ and form a regular sequence.

Let $p_0:G_K\to\operatorname{Gr}(k,E)$ be the other projection, and put $L=p_0^*\mathcal O_{\operatorname{Gr}}(1)$. If $\mathcal H$ is the rank-$k+1$ bundle whose fiber is $H$, then $G_K$ parametrizes its hyperplanes. The determinant sequence gives

$$
L\cong\mathcal O_{q_0}(1)\otimes q_0^*(\det\mathcal H^*).
\tag{6}
$$

The regular-sequence Koszul resolution of $\mathcal O_{\Gamma_K}$ therefore has its degree $-j$ term equal to $\bigwedge^j\mathcal O^{c}\otimes L^{-j}$. On a $\mathbb P^k$-bundle,

$$
R^a q_{0*}\mathcal O_{q_0}(-j)=0
\quad(1\leq j\leq k,\ \text{all }a),
$$

and for $j\geq k+1$ the only possible nonzero direct image is in degree $a=k$. These are the usual projective-space cohomology identities; see [Stacks Project, Section 30.8](https://stacks.math.columbia.edu/tag/01XS).

After derived pushforward, every term other than $\mathcal O_X$ occurs in total degree $k-j\leq-1$. Thus the resulting complex has no term in positive degree and has exactly $\mathcal O_X$ in degree zero. It follows that

$$
R^i q_*\mathcal O_{\Gamma_K}=0\quad(i>0),
\qquad
\mathcal O_X\twoheadrightarrow q_*\mathcal O_{\Gamma_K}.
\tag{7}
$$

The target of the surjection is a sheaf of reduced domains on the image, because $\Gamma_K$ is integral. Its kernel is the reduced scheme-theoretic image ideal. Hence (7) identifies

$$
q_*\mathcal O_{\Gamma_K}=\mathcal O_W.
\tag{8}
$$

Normality descends from $\Gamma_K$ through (8). If $c\leq k$, every system of $c$ homogeneous linear equations on $\mathbb P^k$ has a solution, so $W=X$ and is already smooth. If $c>k$, the image is the maximal-minor rank locus of a $c\times(k+1)$ matrix. The classical maximal-minor height bound gives codimension at most $c-k$; see the discussion of the classical bound in Eisenbud–Huneke–Ulrich, [*Heights of Ideals of Minors*](https://arxiv.org/abs/math/0209184). On the other hand, $\dim W\leq\dim\Gamma_K=\dim X+k-c$ gives the reverse codimension bound. Thus $W$ has codimension $c-k$ and the generic fiber is a point. The linear-fiber description makes $q$ birational. Composing $q$ with a resolution of the rational-singular $\Gamma_K$, equations (7)–(8) give a rational resolution of $W$. Therefore $W$ has rational singularities in both cases.

The pushed Koszul complex is also the usual determinantal resolution in the $c>k$ case. The argument above establishes degree-zero descent directly, rather than assuming it from the shape of the fibers.

## Complete intersection cone

Retain the complete-intersection hypothesis and the notation $q_0:G_K\to X$ from the preceding section. Put

$$
T=\mathcal O_{q_0}(1)|_{\Gamma_K},
\qquad
\mathcal E=q_{0*}\mathcal O_{q_0}(1),
\qquad
\mathcal A=\bigoplus_{t\geq0}q_*T^t.
$$

The convention for the projective bundle is fixed by $\mathcal E$, so $q_{0*}\mathcal O_{q_0}(t)=\operatorname{Sym}^t\mathcal E$ for $t\geq0$. The algebra $\mathcal A$ is viewed over $X$, supported over $W$, with $\mathcal A_0=\mathcal O_W$.

For every $t\geq0$,

$$
R^i q_*T^t=0\quad(i>0),
\qquad
\operatorname{Sym}^t\mathcal E\twoheadrightarrow q_*T^t.
\tag{16}
$$

Indeed, twist the regular-sequence Koszul complex by $\mathcal O_{q_0}(t)$. Its term of degree $-j$ is a base-bundle twist of $\mathcal O_{q_0}(t-j)$. There are three cases:

* If $j\leq t$, only degree-zero fiber cohomology occurs, in total degree $-j\leq0$.
* If $t<j\leq t+k$, all fiber cohomology vanishes.
* If $j\geq t+k+1$, only fiber-cohomology degree $k$ can occur, in total degree $k-j\leq-t-1$.

Thus the derived pushforward is concentrated in nonpositive degrees and has only $\operatorname{Sym}^t\mathcal E$ in degree zero. This proves (16), since a derived direct image of an ordinary sheaf has no negative cohomology. Compatibility with multiplication makes the natural graded algebra map

$$
\operatorname{Sym}_X\mathcal E\twoheadrightarrow\mathcal A
\tag{17}
$$

surjective; in particular, $\mathcal A$ is generated in degree one over $\mathcal O_W$.

There is also an exact description of its kernel. Let $J_{\mathrm{lin}}$ be the homogeneous ideal of the raw affine incidence equations, linear in the relative fiber coordinates, and let $I_W\subset\mathcal O_X$ be the image ideal in degree zero. Then

$$
\mathcal A\cong
\operatorname{Sym}_X\mathcal E/(J_{\mathrm{lin}}+I_W).
\tag{18}
$$

For clarity, the extra degree-zero ideal is essential when the image is a proper subvariety of $X$. To see (18), fix $t\geq1$ and remove the degree-zero term from the twisted Koszul complex. In its derived pushforward, the $j=1$ term is the only term that can contribute in degree $-1$: for $j\geq2$, every contribution from the preceding three-case analysis lies in degree at most $-2$. Consequently the kernel of the map in (16) is exactly the degree-$t$ part of $J_{\mathrm{lin}}$. In degree zero its kernel is $I_W$ by (8). Hence $I_W$ annihilates every positive-degree quotient modulo $J_{\mathrm{lin}}$, and the full kernel in (17) is as stated in (18).

The relative affine scheme

$$
\mathcal C=\operatorname{Spec}_W\mathcal A
\tag{19}
$$

is the closure of the nonzero kernel vectors lying over the projective incidence $\Gamma_K$. It is the **main affine kernel cone**. It is normal and has rational singularities.

Here is a proof that keeps the cone separate from any unsaturated affine incidence scheme. The relative Proj of $\mathcal A$ is $\Gamma_K$, and its tautological line bundle is $T$. The total space

$$
\widetilde{\mathcal C}=\operatorname{Tot}_{\Gamma_K}(T^{-1})
$$

has a natural proper birational contraction $\rho:\widetilde{\mathcal C}\to\mathcal C$. Properness follows from the incidence realization as a closed subscheme of $\mathcal C\times_W\Gamma_K$; away from the zero section, a nonzero cone vector recovers its projective point and the map is an isomorphism. The source is normal with rational singularities because it is a line bundle over $\Gamma_K$.

On an affine open $U\subset W$, the ring $\mathcal A(U)$ is exactly the ring of global regular functions on the normal integral variety $\widetilde{\mathcal C}_U$. It is integrally closed: any element of its fraction field integral over that ring is integral over each local normal ring of $\widetilde{\mathcal C}_U$, hence is regular everywhere. This proves normality of $\mathcal C$ directly.

Let $p:\widetilde{\mathcal C}\to\Gamma_K$ be the line-bundle projection and $h:\mathcal C\to W$ the affine structure morphism. Since $p$ is affine,

$$
p_*\mathcal O_{\widetilde{\mathcal C}}=\bigoplus_{t\geq0}T^t.
$$

Equation (16), and commutation of coherent-sheaf cohomology with these direct sums on a finite affine cover, give

$$
R^i(qp)_*\mathcal O_{\widetilde{\mathcal C}}=0\quad(i>0),
\qquad
(qp)_*\mathcal O_{\widetilde{\mathcal C}}=\mathcal A.
$$

Because $h$ is affine, its pushforward on quasi-coherent sheaves is exact and faithful. Applying it to the factorization $qp=h\rho$ yields

$$
\rho_*\mathcal O_{\widetilde{\mathcal C}}=\mathcal O_{\mathcal C},
\qquad R^i\rho_*\mathcal O_{\widetilde{\mathcal C}}=0\quad(i>0).
$$

Composing $\rho$ with a rational resolution of $\widetilde{\mathcal C}$ proves that $\mathcal C$ has rational singularities.

The scope is the cone in (19), equivalently the quotient (18). The raw equations $J_{\mathrm{lin}}$ alone also allow the zero vector over points outside $W$ and can have an additional zero-section component or irrelevant torsion. Their unsaturated zero locus is not being declared normal or irreducible. This distinction matters when the cone is used in a further image construction.

## A rank three example

The criterion applies to the positroid in $\operatorname{Gr}(3,8)$ whose only nonbases are

$$
123,\quad345,\quad567,\quad178.
\tag{9}
$$

A positive realization is a convex quadrilateral with one additional point in the interior of each edge, cyclically labeled so that the four extra points are $2,4,6,8$. Its only collinear triples are precisely (9). The projective configuration has four edge-position parameters after quotienting by $\operatorname{PGL}_3$; restoring the eight nonzero column weights modulo common scale adds seven parameters. Hence the positroid has dimension eleven and codimension four. Its nonbasis ideal has exactly the four displayed Plücker generators, so it is a complete intersection.

For every all-coordinate-nonzero kernel line, its image in $\operatorname{Gr}(3,7)$ is therefore an eleven-dimensional normal variety with rational singularities, and the source projection is birational. No positive-geometry statement for its closed image is inferred from this complex result. It is a concrete example of a birational positroid image to which the new criterion applies without a separate image-normality calculation.

## Scope of the obstruction

The graph theorem and $R_1$ conclusion do not establish $S_2$ for arbitrary positroid images. The complete-intersection hypothesis cannot be inferred from the fact that the positroid ideal is generated by nonbasis Plücker coordinates: there may be more generators than codimension, with nontrivial higher syzygies.

Nor can the missing argument be replaced by “the graph is normal and its full incidence ideal is prime and linear.” The [projected Veronese counterexample](linear-incidence-normality.md) has all those properties and a nonnormal image; its first infinitesimal section map fails by one dimension. A successful general proof must control the additional syzygies, establish $S_2$, or prove the explicit formal descent conditions in [projected-image-normality.md](projected-image-normality.md).

These results concern the complex image varieties. They do not identify recursively regularized positive boundary regions or prove their canonical residues, which remain separate obligations in the amplituhedron problem.
