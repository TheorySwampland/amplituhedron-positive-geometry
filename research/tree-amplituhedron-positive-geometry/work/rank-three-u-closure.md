# Rank-three U closure and positive interior

Date: 2026-11-15. Status: complete topological closure and first-boundary theorem for birational $(3,8)$ positroid images, and normality of all seven nonloop nine-dimensional first boundary closures of the representative U family; independent review pending. Full positive geometry is reduced to normality of the remaining lower image closures. Those lower cases are not all proved here.

## Representative and outcome

Let

$$
U=D_{1256}\cap D_{1234}\subset\operatorname{Gr}(3,7),
$$

and let its source positroid be

$$
\Pi_U=\{\operatorname{rank}C_{34}\leq1,
\operatorname{rank}C_{78}\leq1,
\operatorname{rank}C_{5678}\leq2\}
\subset\operatorname{Gr}(3,8).
$$

Its dimension is ten; the amplituhedron projection is birational onto the normal ten-dimensional variety U. The actual closed region is the compact image $Q_U=\Phi_Z((\Pi_U)_{\geq0})$. The preceding [balanced-facet geometry](rank-three-boundary-geometry.md) identifies this region as a first boundary of the balanced facet and of the consecutive $1234$ facet.

The new theorem below proves that the interior of $Q_U$ is exactly the image of the open positroid cell. Its complete codimension-one boundary pairs are precisely the dimension-preserving source-facet images. The same statement holds recursively for every birational positroid descendant in $(3,8)$. A boundary image cannot silently become an interior slit, and no additional first boundary must be appended from a lower source stratum.

Together with the [positroid pole-center theorem](positroid-pole-center.md) and the [normal-image uniqueness theorem](corank-one-normality-route.md#uniqueness-on-a-normal-birational-image), this gives a precise conditional result: **normality of every dimension-preserving descendant image closure is sufficient for full positive geometry of $Q_U$**. Since all these image closures already satisfy $R_1$, the remaining algebraic obligation is $S_2$.

## Topological input

Three established inputs are used, in addition to the internal algebraic results already derived.

* [Galashin–Karp–Lam, *Regularity theorem for totally nonnegative flag varieties*, Theorem 1.1](https://www.math.ucla.edu/~galashin/papers/boundary.pdf) says that each closed positroid cell is a closed ball, with its positive cell as the ball interior.
* [Iversen, *Cohomology of Sheaves*, IV.1, Theorem 1.2](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/iversensheaves.pdf) is the proper, locally compact Vietoris–Begle theorem for ordinary cohomology: an acyclic-fiber proper surjection induces cohomology isomorphisms. This applies both to the compact map and to its restriction after removing one target point and its fiber. No flatness or fiber-bundle assumption is needed.
* [Ohmoto–Shiota, *$C^1$-triangulations of semialgebraic sets*, Theorem 2.2](https://arxiv.org/html/1505.03970v2#S2.SS1) provides a semialgebraic triangulation compatible with a prescribed finite family of subsets. We use compatibility with a point and the algebraic singular locus.

All cohomology in the argument uses $\mathbb F_2$ coefficients. The spaces are locally compact and semialgebraic, hence locally contractible; constant-sheaf cohomology agrees with singular cohomology here.

## Compact convex fiber

Let $n=k+5$, let $\Pi$ be any positroid variety, and restrict the positive amplituhedron map to $B=\Pi_{\geq0}$. Every nonempty fiber of

$$
f:B\longrightarrow Q=f(B)
$$

is a compact convex polytope in a suitable affine chart, and in particular is contractible.

For a fixed target k-plane Y, put $H=Z^{-1}(Y)$, of dimension $k+1$. The projective completion of the full fiber is

$$
\operatorname{Gr}(k,H)\cong\mathbb P^k.
$$

Its Plücker embedding is linear. The source positroid is defined by its nonbasis Plücker coordinates, and nonnegativity imposes linear weak inequalities on the remaining coordinates. Their sum is strictly positive at every nonzero nonnegative point. Normalizing that sum to one produces a compact convex polytope in this projective space.

The hyperplane of source planes containing $\ker Z$ is disjoint from the nonnegative Grassmannian, because the amplituhedron map is defined everywhere there. Hence the positive fiber lies in the ordinary affine fiber chart as well. Its projective polytope is connected and cannot cross the deleted hyperplane; in the affine chart it is still convex. Adding the nonbasis equations for $\Pi$ amounts to taking an affine linear section. This also explains why all positive lifts use a common orientation in that chart.

This argument concerns the *closed* fiber, including every positroid degeneration, rather than only the fiber inside one open cell.

## Local top cohomology from $R_1$

**Lemma.** Let W be an irreducible complex algebraic variety of dimension $d\geq1$, defined over $\mathbb R$ and satisfying $R_1$. Suppose $p\in W(\mathbb R)$ is in the closure of its smooth real d-dimensional locus. Then

$$
H^d(W(\mathbb R),W(\mathbb R)\setminus\{p\};\mathbb F_2)\ne0.
\tag{1}
$$

For d=1, $R_1$ makes W smooth and this is ordinary local cohomology of a real curve. For $d\geq2$, triangulate a neighborhood compatibly with p and $\operatorname{Sing}W(\mathbb R)$. The singular locus has real dimension at most $d-2$. Make p a vertex and let L be its finite simplicial link.

The link has dimension $d-1$ and has at least one top-dimensional simplex because p is a limit of real smooth d-points. Its singular subcomplex has dimension at most $d-3$. Every $(d-2)$-simplex of L incident to a top simplex consequently corresponds, after coning with p, to a $(d-1)$-simplex whose interior lies in the smooth real manifold. Exactly two d-simplices meet there. Therefore the sum, modulo two, of all $(d-1)$-simplices of L is a nonzero cycle. It cannot be a boundary, since L has no d-simplices.

Thus $H_{d-1}(L;\mathbb F_2)\ne0$, and universal coefficients give the same nonvanishing in cohomology. The star-link description of local cohomology proves (1). Lower-dimensional real components elsewhere do not affect this argument: the required top link is supplied by the specified closure condition. Normality is not used; $R_1$ suffices.

## Exact positive interior

**Theorem.** Suppose a corank-one positroid projection is birational onto its reduced image closure W, the positive open cell S maps injectively to a smooth open subset $O\subset W(\mathbb R)$, and W satisfies $R_1$. Then

$$
\operatorname{int}_{W(\mathbb R)}Q=f(S),\qquad
\partial Q=f(B\setminus S),\qquad
Q=\overline{f(S)}.
\tag{2}
$$

**Proof.** Write $d=\dim\Pi=\dim W$. The closed positive cell B is a closed d-ball and S is its interior. A fiber meeting S is a singleton: in an affine positive-fiber chart, a second point would give a nontrivial segment; a small part of that segment would remain in S and contradict injectivity there. Thus, for $p\in Q\setminus O$, the entire compact fiber $F=f^{-1}(p)$ lies in the boundary sphere of B.

The map f and its restriction

$$
B\setminus F\longrightarrow Q\setminus\{p\}
$$

are proper surjections with contractible fibers. The complement $B\setminus F$ is contractible: after identifying B with the ordinary closed ball, radial contraction to its center immediately moves every noncentral point into the open ball, avoiding F throughout. Vietoris–Begle therefore gives natural isomorphisms

$$
H^*(Q)\simeq H^*(B),\qquad
H^*(Q\setminus\{p\})\simeq H^*(B\setminus F).
$$

The maps commute with restriction. Their long exact relative sequences show

$$
H^*(Q,Q\setminus\{p\})
\simeq H^*(B,B\setminus F)=0.
\tag{3}
$$

If p were an interior point of Q in $W(\mathbb R)$, excision would identify the left side in degree d with the local group (1). The closure condition in that lemma holds: compactness and continuity give $Q=\overline{f(S)}$, and $f(S)$ consists of smooth real d-points. This contradicts (3). Hence no point outside O can be interior. The reverse inclusion is the assumed openness of O. The two other assertions in (2) follow from compactness, regular closure, and the absence of a fiber shared by S and its source boundary. This proves the theorem.

The argument controls singular target points as well as smooth ones. In particular it does not assume that the image is a manifold up to its boundary, nor that its cell images already form a frontier stratification.

There is also a useful cohomological consequence. Every fiber over $\partial Q$ lies entirely in $\partial B$, so $\partial B\to\partial Q$ is again a proper surjection with contractible fibers. Vietoris–Begle gives $H^*(\partial Q;\mathbb F_2)\cong H^*(S^{d-1};\mathbb F_2)$, and the natural long exact sequences give $H^*(Q,\partial Q;\mathbb F_2)\cong H^*(B^d,S^{d-1};\mathbb F_2)$. The same argument works with integer coefficients. This proves a cohomology statement, not a ball homeomorphism or a local manifold assertion.

## Application to every birational $(3,8)$ cell

The hypotheses in (2) hold for every birational positroid projection in $(3,8)$:

* The [rank-three fiber rigidity theorem](rank-three-fiber.md) proves that the cell-fiber dimension is constant on each positive cell. If the projection is birational it is therefore zero everywhere on that cell. The affine fiber system gives injectivity, and its maximal-rank product chart identifies the image with a smooth real open subset of its image closure.
* The [completed-graph argument](corank-one-normality-route.md) proves $R_1$ for every corank-one positroid image, including points not reached by the ordinary complex projection domain.
* The compact convex fiber and closed-ball inputs above apply to every positroid subvariety.

Consequently (2) is an unconditional topological result for these birational cells, including $\Pi_U$ and every dimension-preserving descendant. Their interiors are smooth, orientable and contractible, their regions are compact and regular closed, and no boundary image can fill an extra interior point.

### Interior-only extension to every rank-three cell

The interior conclusion extends to every positroid $\Pi\subset\operatorname{Gr}(3,8)$, including maps with positive-dimensional generic fibers:

$$
\operatorname{int}_{W(\mathbb R)}f(\Pi_{\geq0})
=f(\Pi_{>0}),\qquad
f(\Pi_{\geq0})=\overline{f(\Pi_{>0})}.
\tag{4}
$$

Indeed the rank-three fiber theorem and its scheme product lemma make $O=f(\Pi_{>0})$ a smooth open subset of $W(\mathbb R)$ even in this case. The image W still satisfies $R_1$. For $p\in Q\setminus O$, its entire compact convex fiber F lies in the source ball boundary by the definition of O. Therefore the complement of F in the source ball is contractible, and the same two Vietoris–Begle isomorphisms give $H^*(Q,Q\setminus\{p\};\mathbb F_2)=0$ in every degree. If p were interior, the local nonvanishing lemma in the *target* dimension $\dim W$ would contradict this. Equality of source and target dimensions was not needed. The zero-dimensional target case is immediate.

This extension deliberately asserts only the interior and regular closure. When the generic fiber has positive dimension, source boundary points can map into O. Thus $\partial Q=f(\partial B)$, the boundary-sphere cohomology consequence, and the dimension-preserving facet recursion above are not extended by this argument.

## Actual first boundary and recursive form

Let f be one of these birational projections from a d-dimensional positroid variety $\Pi$ to W. Equation (2) expresses its Euclidean boundary as the finite union of images of proper source positroid cells. A complex boundary component of dimension $d-1$ must therefore be the image closure of a source positroid *facet* whose dimension is preserved. Source strata of codimension at least two, or collapsed source facets, cannot produce such a component.

Conversely, every dimension-preserving source facet gives an actual boundary divisor. Its open positive cell maps to a smooth real $(d-1)$-dimensional open subset of its image closure, and all those points belong to $\partial Q$ by (2).

Two different source facets cannot give the same target prime divisor. At its generic point W is regular by $R_1$. The local source and target rings are discrete valuation rings with the same function field, and the source ring dominates the target ring because the map is defined generically on every positroid. The rings are equal. Their common divisorial valuation has a unique center on the normal projective source, so its source facet is unique.

Finally, the regularized real boundary pair is exactly the compact image of that source facet's closed positive region. This image is the closure of its open cell image. Images of the other source facets meet its complex closure only in lower dimension and cannot add a full-dimensional part to its relative interior. Thus there is no parent-specific appendage to add at this step.

Applying the same theorem to that source facet gives the next step of the recursion. The resulting boundary recursion follows chains of noncollapsed source facets. Coincidences reached through different higher-codimension parents are still treated parent by parent; a global disjoint target cell decomposition is not asserted.

Assume now that the required image closures are normal. The pole-center projection theorem identifies the rational source form with a target form whose poles are exactly these noncollapsed facet images, all simple, and whose residues are the corresponding source facet forms with coefficient one. The geometric theorem just proved identifies precisely the same real boundary pairs. Iterating gives the prescribed source residues all the way to oriented points, with values $\pm1$.

## Conditional positive-geometry theorem

**Theorem.** Let $\Pi\subset\operatorname{Gr}(3,8)$ project birationally under positive external data. Suppose the image closure of $\Pi$, and that of every dimension-preserving positroid descendant needed along chains of noncollapsed facets, is normal. Then its entire closed positive image pair is a positive geometry. Its canonical form is the birational pushforward of the positroid canonical form.

**Proof.** Induct on the source dimension. A zero-dimensional image is an oriented point. For positive dimension, the interior and complete first-boundary pairs are given by (2) and the preceding section. Every first-boundary image is normal by hypothesis and positive by induction. The pole-center theorem supplies the rational top form with exactly their simple poles and canonical residues; it is nonzero because it is identified with a nonzero source form under a function-field isomorphism. The normal-image uniqueness result in the graph note gives $H^0(W,\omega_W)=0$, so the prescribed form is unique. This is the full recursive definition.

The uniqueness input does not require rational singularities of the image: the graph note proves it separately for every normal birational corank-one image by formal top-cohomology vanishing and Leray. Thus no extra Hodge or rational-singularity hypothesis is concealed in this reduction.

Since all image closures already satisfy $R_1$, their remaining normality condition is precisely $S_2$. This is a finite algebraic condition for the U descendant family. The conclusion is conditional until it is established; normality of the ten-dimensional U ambient alone is insufficient.

## Concrete U boundary target

Compress the marked pairs to the core order $(1,2,A=34,5,6,B=78)$. The representative $\Pi_U$ has core equation $\Delta^{\rm core}_{456}=0$. Its first source facets consist of four split-pair endpoints, whose images are known seven-row positroid geometries, and seven loop-free core facets. The latter give the following nine-dimensional image targets:

| Core condition in addition to $\Delta_{456}=0$ | Original source condition |
| --- | --- |
| $r(3456)\leq2$ | $r(345678)\leq2$ |
| $r(45)\leq1$ | $r(56)\leq1$ |
| $r(1456)\leq2$ | $r(15678)\leq2$ |
| $r(56)\leq1$ | $r(678)\leq1$ |
| $\Delta_{123}=0$ | $r(1234)\leq2$ |
| $\Delta_{234}=0$ | $r(2345)\leq2$ |
| $\Delta_{126}=0$ | $r(1278)\leq2$ |

The [core catalog](rank-three-core-catalog.md) supplies their exact basis masks and proves all seven preserve dimension. The new interior theorem therefore identifies their compact image regions as the actual first boundary pairs of U, without assuming a frontier stratification.

All seven complex image closures are normal. The following proof establishes the four complete-intersection or linkage cases explicitly, and records the three direct Schubert or positroid models. The regions remain the specified compact source images: their algebraic descriptions alone do not assert that they occupy every real incidence component.

## Nine-dimensional normality theorem

Write $L_J=\operatorname{span}\{Z_j:j\in J\}$ and $D_J=\{Y:Y\cap L_J\ne0\}$ for $|J|=4$. All seven-row minors of Z are nonzero, as follows from positivity. Let $X=\operatorname{Gr}(3,7)$, of dimension twelve. The exact source IDs below are those of the [core catalog](rank-three-core-catalog.md#nine-dimensional-representative).

| Source ID | Reduced image closure | Normality mechanism |
| ---: | --- | --- |
| 19053 | $X_{12}=\{Y:Y\cap L_{12}\ne0\}$ | Schubert variety |
| 18409 | $\{Y:\dim(Y\cap L_{12345})\geq2,\ \dim(Y\cap L_{125})\geq1\}$ | Flag Schubert variety |
| 18419 | $\{Y:Y\cap L_{234}\ne0\}\cap D_{1256}$ | Positroid variety in a common adapted basis |
| 11341 | $D_{1256}\cap D_{1234}\cap D_{5678}$ | Irreducible reduced complete intersection |
| 21000 | $D_{1256}\cap D_{1234}\cap D_{1678}$ | Irreducible reduced complete intersection |
| 18681 | Component of $D_{1256}\cap D_{1234}\cap D_{1278}$ other than $X_{12}$ | Linked to the Cohen–Macaulay Schubert component $X_{12}$ |
| 18403 | Component of $D_{1256}\cap D_{1234}\cap D_{3456}$ other than $\operatorname{Gr}(3,L_{123456})$ | Linked to the smooth Grassmannian component |

**Theorem.** Every image in this table is normal and Cohen–Macaulay for positive Z. No additional genericity condition on Z is imposed.

The algebraic inputs are the already proved $R_1$ property of every corank-one positroid image, Cohen–Macaulayness of Schubert and positroid varieties, and preservation of Cohen–Macaulayness by complete-intersection linkage in a Gorenstein local ring. The last statement is Peskine–Szpiro, *Liaison des variétés algébriques I*, Proposition 1.3; an explicit formulation appears at the start of Section 4 of [Avramov–Buchweitz–Şega](https://arxiv.org/pdf/math/0208172). We apply it locally in the smooth Grassmannian, so no projective arithmetical Cohen–Macaulay hypothesis is required.

### Triple-incidence dimension lemma

Suppose three four-planes $L_1,L_2,L_3\subset\mathbb C^7$ span $\mathbb C^7$, their pairwise intersections have dimension at most two, and their common intersection has dimension $r\leq2$. Consider the three-divisor intersection

$$
T=D_{L_1}\cap D_{L_2}\cap D_{L_3}\subset X.
$$

There is one candidate nine-dimensional component obtained from three independent lines $\ell_i\subset L_i$ by $Y=\ell_1+\ell_2+\ell_3$. It is irreducible, since its parametrizing open set is contained in $\mathbb P(L_1)\times\mathbb P(L_2)\times\mathbb P(L_3)$. On the open set where $Y\cap L_i=\ell_i$, the lines are recovered regularly from Y; the incidence presentation is smooth of dimension nine, including its scheme structure. This open set is nonempty for each triple used below.

All other incidence configurations have dimension at most eight, except possibly the common-line family when $r=2$. Here is a direct bound. If two chosen lines coincide while the third is different, the common line varies in a projective space of dimension at most one, the third line in a projective three-space, and a three-plane containing their span in a projective four-space: the total is at most eight. If all three coincide, their family has dimension

$$
(r-1)+\dim\operatorname{Gr}(2,6)=r+7.
$$

It remains to consider three distinct lines spanning a two-plane P. Set $\alpha=\dim(L_1\cap L_3)$ and $\beta=\dim(L_2\cap L_3)$. In $\mathbb C^7/L_3$, the images of $L_1,L_2$ have dimensions $4-\alpha,4-\beta$, span the three-dimensional quotient, and intersect in dimension $c=5-\alpha-\beta$. When their two chosen projected lines are nonzero, equality of their projective directions has parameter count

$$
(c-1)+\alpha+\beta=4.
$$

When one projected line is zero, the count is at most $(\alpha-1)+3\leq4$, or the corresponding bound with $\beta$. Thus the family of possible P has dimension at most four. Extending P to Y adds four, so this locus again has dimension at most eight.

Consequently T has pure set-theoretic dimension nine. If $r\leq1$, it has only the independent-line component. If $r=2$, its only possible additional component is

$$
X_{L_1\cap L_2\cap L_3}=\{Y:Y\cap(L_1\cap L_2\cap L_3)\ne0\},
$$

also of dimension nine. As T is cut out by three Cartier divisors in the smooth twelve-fold X, these equations form a local regular sequence. Hence T is Cohen–Macaulay and has no embedded components. Generic reducedness on each nine-dimensional component will therefore imply that T is reduced.

### Irreducible complete-intersection case

For ID 11341, the three four-planes are $L_{1256},L_{1234},L_{5678}$. Their total span is seven-dimensional, their pairwise intersection dimensions are $2,2,1$, and their common intersection is zero. For ID 21000, the planes are $L_{1256},L_{1234},L_{1678}$; the pairwise dimensions are again $2,2,1$, and the common intersection is the line $L_1$. These statements follow from independence of every seven external rows.

The dimension lemma makes each triple intersection irreducible of dimension nine. Its independent-line open set is smooth, so each is also generically reduced and hence reduced. The source image in each case has dimension nine by the exact catalog and is contained in the corresponding intersection; it therefore equals that intersection. Each image is Cohen–Macaulay. Its already proved $R_1$ property now gives normality by Serre's criterion.

### Residual component linked to $X_{12}$

For ID 18681, all three planes $L_{1256},L_{1234},L_{1278}$ have common two-plane $L=L_{12}$. Their pairwise intersections equal L and their total span is seven-dimensional. The dimension lemma gives exactly two nine-dimensional components: the independent-line component W and the Schubert variety $X_L$.

We verify generic reducedness on $X_L$, the only new issue. At a general $Y\in X_L$, the line $\ell=Y\cap L$ is unique. The normal space of $X_L$ is naturally $\operatorname{Hom}(\ell,\mathbb C^7/(Y+L))$, of dimension three. The three divisor differentials are the annihilators of the projected two-planes $L_{34},L_{56},L_{78}$ in this normal quotient. It suffices to exhibit a quotient in which those three annihilators are independent.

In $\mathbb C^7/L$, the six external vectors in blocks $34,56,78$ form a uniform rank-five configuration. Split their unique relation into one nonzero vector in each block and choose block bases $(a_1,a_2),(b_1,b_2),(c_1,c_2)$ with $c_1=-a_1-b_1$. The five vectors $a_1,a_2,b_1,b_2,c_2$ form a basis. Define a quotient onto $\mathbb C^3$ by

$$
a_1\mapsto e_1,\quad a_2\mapsto e_2,\quad
b_1\mapsto e_2,\quad b_2\mapsto e_3,\quad
c_2\mapsto e_1+e_3.
$$

The three projected block planes have annihilators proportional to $e_3^*$, $e_1^*$ and $(-1,1,1)$, respectively. They are independent. The quotient kernel is a two-plane and can be lifted, together with any line $\ell\subset L$, to a Y of the required type. Thus T is generically transverse and reduced on $X_L$. It is also generically reduced on W by the independent-line parametrization, so the complete intersection T is reduced with exactly these two components.

The source image for 18681 is W rather than $X_L$. At a generic positive source point, the three column lines of blocks $34,56,78$ are independent; equivalently the six columns outside $12$ have rank three. Let $a$ be the alternating kernel vector of Z. If a source row combination $vC$ mapped into $L_{12}$, uniqueness of the circuit in the quotient by $L_{12}$ would give $vC_j=t a_j$ for $j=3,\ldots,8$. But $C_4=sC_3$ with $s>0$, whereas $a_4/a_3<0$, forcing $t=0$. The rank-three outside columns then force $v=0$. Thus the target does not meet $L_{12}$. Since the source image has dimension nine, it is the other component W.

Locally write the radical complete-intersection ideal as $I_T=I_W\cap I_{X_L}$. The two primes are distinct and have equal height, so $I_T:I_{X_L}=I_W$ and $I_T:I_W=I_{X_L}$. They are linked by the regular sequence of the three divisor equations. Since $X_L$ is Cohen–Macaulay, linkage makes W Cohen–Macaulay. The image $R_1$ theorem again gives normality.

### Residual component linked to a Grassmannian

For ID 18403, put $E=L_{123456}$, of dimension six. All three four-planes $L_{1256},L_{1234},L_{3456}$ lie in E. Every three-plane in E meets all three, giving the component $G=\operatorname{Gr}(3,E)$, of dimension nine.

If $Y\not\subset E$, set $P=Y\cap E$, a two-plane. The three incidence equations say precisely that the projections of P to each of the three complementary coordinate blocks $12,34,56$ have rank at most one. Their locus R in $\operatorname{Gr}(2,E)$ is the irreducible five-dimensional positroid variety with three parallel pairs. Its dense parametrization consists of a rank-two three-column core and one pair ratio for each block. Over a fixed P, the three-planes Y with $Y\cap E=P$ form $\mathbb P(\mathbb C^7/P)\setminus\mathbb P(E/P)\cong\mathbb A^4$. Thus the part of the triple intersection outside G is an irreducible nine-dimensional affine bundle over R, generically smooth. Its closure W is the only component other than G.

Generic reducedness on G can be seen in its normal space $\operatorname{Hom}(Y,\mathbb C^7/E)$, of dimension three. The differentials of the three incidence equations evaluate a normal map on the three lines $Y\cap L_{1256}$, $Y\cap L_{1234}$ and $Y\cap L_{3456}$. These lines can be independent: choose a three-plane represented in the block order $12|34|56$ by the column pairs $(e_2,e_3)|(e_1,e_3)|(e_1,e_2)$. The three corresponding kernels are the three coordinate lines. Hence the divisor differentials are independent at such a point of G.

The triple intersection has dimension nine, so it is a complete intersection; the preceding generic smoothness on both components makes it reduced. The image of source 18403 is W. Indeed its columns 7 and 8 are nonzero and positively parallel. Modulo E, the external vectors $Z_7,Z_8$ have the same sign because the two ordered seven-row minors with rows $1234567$ and $1234568$ are positive. Their nonzero positive combination cannot vanish, so the target is not contained in E. Dimension nine then identifies its image with W.

The same colon-ideal argument links W to the smooth Cohen–Macaulay variety G. Thus W is Cohen–Macaulay, and its image $R_1$ property gives normality.

### Direct Schubert and positroid case

For completeness, the first three rows of the table use the supported-subspace consequence of the source interval-rank conditions. ID 19053 gives the Schubert condition $Y\cap L_{12}\ne0$. ID 18409 gives the flag conditions for $L_{125}\subset L_{12345}$, whose Schubert index is $(3,5,7)$ and dimension is nine. Their nine-dimensional source images dominate these irreducible models.

For ID 18419, put $F=L_{234}$ and $L=L_{1256}$. Their intersection is the line $L_2$. The incidence variety $\{Y:Y\cap F\ne0,\ Y\cap L\ne0\}$ is irreducible of dimension nine: distinct intersection lines have parameter count $2+3+4=9$, while coincident lines give only the eight-dimensional family containing $L_2$. In the adapted basis $(Z_3,Z_4,Z_2,Z_1,Z_5,Z_6,Z_7)$, the two subspaces are coordinate intervals $123$ and $3456$. Their incidence conditions are cyclic interval-rank conditions, so this irreducible variety is a positroid variety in that basis and is normal and Cohen–Macaulay. The nine-dimensional source image equals it. These direct descriptions agree with the independent catalog derivation.

The theorem proves normality of every first boundary closure of U: the four remaining split-pair endpoint images are already seven-row positroid images. It supplies the ambient normality needed at the first recursive step, but their own lower positive boundary pairs still require the descendant normality induction.

## Failure of the original-loop cover shortcut

The U region cannot be covered solely by images of nonnegative source cells with an original loop label. Here is an exact certificate already inside one of its nine-dimensional boundaries.

Use the alternating kernel $a=(-1,1,-1,1,-1,1,-1,1)$ and source columns

$$
C=\begin{pmatrix}
1&1&1&1&1&1&1&1\\
0&2&4&4&4&2&0&0\\
0&0&0&0&4&4&4&4
\end{pmatrix}.
$$

All ordered maximal minors are nonnegative. It has the marked parallel pairs and both core triple dependencies $123$ and $456$. For a fixed target representative, the only possible lift with column i zero is $C^{(i)}=C-C_i a^T/a_i$. Each such candidate has minors of both signs:

| Loop candidate i | Negative minor | Positive minor |
| ---: | --- | --- |
| 1 | $\Delta_{345}=-32$ | $\Delta_{235}=32$ |
| 2 | $\Delta_{378}=-16$ | $\Delta_{135}=32$ |
| 3 | $\Delta_{156}=-32$ | $\Delta_{125}=32$ |
| 4 | $\Delta_{125}=-16$ | $\Delta_{135}=32$ |
| 5 | $\Delta_{123}=-32$ | $\Delta_{126}=32$ |
| 6 | $\Delta_{128}=-16$ | $\Delta_{123}=32$ |
| 7 | $\Delta_{123}=-32$ | $\Delta_{128}=16$ |
| 8 | $\Delta_{134}=-32$ | $\Delta_{123}=32$ |

These values were calculated exactly with SymPy 1.14.0 under uv. The displayed matrix, kernel, lift formula, and minors reproduce the certificate without an auxiliary data file. A row-orientation reversal cannot cure mixed signs. This rules out the original-loop covering strategy for this U region, while leaving other triangulations or normality proofs available.

## Remaining algebraic task

The topological frontier and residue-region matching are now proved uniformly for every birational $(3,8)$ positroid image. All seven nonloop nine-dimensional first boundary closures of U are now normal, as are its loop-containing first boundaries. The projection theorem controls unwanted poles, and normality supplies uniqueness through the graph theorem. The unsolved step for U is the normality of the remaining dimension-preserving image closures at dimension eight and below, equivalently their $S_2$ condition. The independently proved three-rank-one block images and four-block family cover additional lower cases, but do not yet establish this condition for every intermediate U descendant.
