# Generic normality of the seven-dimensional product section

Date: 2026-11-15. Status: complete generic normality, top-form vanishing and closed positive-geometry derivation for the source below; independent review pending. Rational singularities of its seven-dimensional image are not asserted. The generic external-data condition is kept distinct from the all-positive real-recovery statements.

## Source and retained component

The remaining seven-dimensional source has core mask 447296 and rank conditions

$$
r(C_{12}),r(C_{34}),r(C_{56}),r(C_{789})\leq1,
\qquad r(C_{123456})\leq2.
\tag{1}
$$

It is the direct sum of a rank-two source on $123456$ with three parallel pairs and a rank-one source on $789$. Put

$$
A=L_{123456},\qquad B=L_{789},\qquad C=A\cap B.
$$

For positive data, $\dim A=6$, $\dim B=3$, and generically, as always when $A+B$ is the whole seven-space, $\dim C=2$. Let $R\subset\operatorname{Gr}(2,A)$ be the five-dimensional positroid variety with parallel pairs $12,34,56$ in the basis $Z_1,\ldots,Z_6$.

The image closure M of (1) is the closure of $Y=T+\ell$, with $T\in R$ and $\ell\subset B$ a line. It has dimension seven and the source map is birational, by the retained exact image classification. The proof below identifies this image intrinsically and proves its normality for generic B.

The known three-divisor complete intersection

$$
D_{1234}\cap D_{1256}\cap D_{3456}=G\cup W,
\qquad G=\operatorname{Gr}(3,A),
\tag{2}
$$

is reduced, with two normal Cohen–Macaulay nine-dimensional components. W denotes the residual component, established intrinsically in [six-span-triple-component.md](six-span-triple-component.md). Outside G, it is the family with $T=Y\cap A\in R$; the extension Y/T gives an affine four-space over R. This is the same residual component used in the earlier rank-three facet proof.

For a general three-plane B, the desired image is exactly

$$
\boxed{M=W\cap X_B,\qquad X_B=\{Y:Y\cap B\ne0\}.}
\tag{3}
$$

The other component of the full intersection of (2) with $X_B$ is $G\cap X_B$. It is not the image M.

## Irreducibility and absence of excess components

For generic B, the two-plane $C=A\cap B$ is a general member of $\operatorname{Gr}(2,A)$. The map sending B to C is dominant on the open set $B\not\subset A$: for any C, adjoining a line outside A gives such a B.

The general-position input is [Kleiman, *The transversality of a general translate*](https://www.numdam.org/article/CM_1974__28_3_287_0.pdf): in characteristic zero, general translates in a homogeneous space meet properly, and their smooth loci meet transversely. Apply it to the indicated Schubert loci and separately to the finitely many singular or exceptional strata below.

The locus of T in R meeting C has dimension at most two. Indeed, meeting a general two-plane is a codimension-three Schubert condition in $\operatorname{Gr}(2,6)$, and generic transversality gives dimension $5-3=2$. Over $T\cap C=0$, the extension lines defining $Y=T+\ell$ form $\mathbb P(B)\cong\mathbb P^2$, and Y is not contained in A when $\ell\not\subset C$. This yields one irreducible seven-dimensional open family.

For a bad T with $T\cap C\ne0$, every extension line in $E/T$ is permitted by the condition $Y\cap B\ne0$. Its projective dimension is four. Hence the entire bad-base image has dimension at most $2+4=6$.

The part inside A is also smaller. Since W and G are distinct irreducible ninefolds, $\dim(W\cap G)\leq8$. On $G=\operatorname{Gr}(3,A)$, meeting a general C is a codimension-two Schubert condition. Thus

$$
\dim(W\cap G\cap X_B)\leq6.
$$

Every point of $W\cap X_B$ is in the open family, the bad-base locus, or this inside-A locus. Consequently (3) has one seven-dimensional component and no other component of that dimension. The general intersection dimension theorem forces every irreducible component to have dimension at least $9+10-12=7$, so no lower-dimensional component is separate from that closure. This proves (3), irreducibility and the expected dimension.

## Cohen–Macaulayness and normality

Both W and the Schubert variety $X_B$ are Cohen–Macaulay. Their intersection has the expected dimension seven in the smooth twelve-dimensional Grassmannian. Proper intersections of Cohen–Macaulay varieties in a smooth ambient variety are Cohen–Macaulay: locally take their Cohen–Macaulay product and pull back the ambient diagonal. The twelve diagonal equations have the expected codimension twelve and therefore form a regular sequence. This proves Cohen–Macaulayness of (3).

For generic B, the smooth loci of W and $X_B$ meet transversely. The singular locus of W has dimension at most seven, since W is normal, so its intersection with a general codimension-two $X_B$ has dimension at most five. The singular locus of $X_B$ is the higher-incidence locus $\dim(Y\cap B)\geq2$, of dimension six in the ambient Grassmannian. Its general intersection with W has dimension at most three. Generic transversality on the two smooth loci leaves no other singular points. Thus M satisfies $R_1$, and Cohen–Macaulayness supplies $S_2$.

The intersection is generically smooth, hence reduced; with the preceding irreducibility it is a normal Cohen–Macaulay sevenfold. All uses of general position here are open conditions on B. They pull back to a nonempty Zariski-open condition on the last three external rows. This open set meets positive external data and is compatible with the finite common-open convention used for the other generic normality matches.

## Top-form vanishing

Use the *whole* intersection

$$
Z=X_B\cap D_{1234}\cap D_{1256}\cap D_{3456}.
\tag{4}
$$

For generic B, both components coming from (2) have dimension seven: one is M, and the other is

$$
G\cap X_B=\{Y\subset A:Y\cap C\ne0\},
$$

a seven-dimensional Schubert variety. There is no excess-dimensional component. Thus the three divisor equations form a regular sequence on the ten-dimensional Cohen–Macaulay Schubert variety $X_B$, and Z is Cohen–Macaulay and pure of dimension seven. General transversality away from $W\cap G$ makes both components generically reduced; the intersection with $W\cap G$ has dimension at most six. Hence Z is reduced as well.

The canonical-cohomology calculation for the small line-incidence resolution of $X_B$ is the one used in [nine-middle-center-two.md](nine-middle-center-two.md#top-form-vanishing), now with three cuts. On its $\operatorname{Gr}(2,6)$ fibers, the twists $\omega_{X_B}(jH)$ for $j=1,2,3$ correspond to $\mathcal O(-5),\mathcal O(-4),\mathcal O(-3)$ and are acyclic. The untwisted canonical sheaf has no cohomology below degree ten. The dualizing Koszul complex for the three regular Cartier equations in (4) therefore gives

$$
H^0(Z,\omega_Z)=0.
$$

Since M is a Cohen–Macaulay component of Z of the same dimension,

$$
\omega_M\cong\mathcal Hom_Z(\mathcal O_M,\omega_Z)
\hookrightarrow\omega_Z.
$$

This is the component-duality argument of [component-dualizing-vanishing.md](component-dualizing-vanishing.md). It proves $H^0(M,\omega_M)=0$. Normality makes this the required reflexive top-form vanishing. No rational-singularity conclusion about M is needed.

## Closed positive geometry and method boundary

The [parallel-triple admissibility theorem](nine-middle-fiber-admissibility.md) applies to (1), so its normal image has a smooth oriented actual positive interior. Its only three proper loop-free source facets merge two of the rank-two parallel classes, giving three disjoint rank-one blocks of sizes $(4,2,3)$. Their direct laminar inclusion quiver is $D_4$, so [generic-shadow-normality.md](generic-shadow-normality.md) gives normal images with rational singularities on a common generic external set. Their further source facets have loops and are already proved positive geometries by the retained eight-row matching. All other first facets of (1) themselves have loops.

Thus every required first boundary pair is a complete positive geometry. The arbitrary-corank boundary theorem supplies the actual compact source-image boundary pairs and unit canonical residues. The vanishing above supplies uniqueness. Consequently the entire closed image of (1) is a positive geometry for generic positive external data.

The finite Bott test in [nine-middle-bott.md](nine-middle-bott.md) shows that a simpler affine-shadow argument with $F_0$ equal to the ambient polynomial ring is unavailable for this source. That is a method obstruction, not a nonnormality result. The incidence-section argument here proves the needed generic image normality directly.
