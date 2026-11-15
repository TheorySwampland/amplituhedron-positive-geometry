# Rank-three separated facet

Date: 2026-11-15. Scope: $(k,n,m)=(3,8,4)$. Status: complete dense allocation and regularized-region classification, and complete positive geometry of the $1245$ facet; independent review pending. The balanced $1256$ facet is reduced to a specific positroid image with four established vertical boundary pairs and six remaining horizontal pairs. No general higher-rank conclusion is made.

## Allocation lemma

Let $I=\{1,2,j,j+1\}$ be a physical support, with gaps $G=\{3,\ldots,j-1\}$ and $H=\{j+2,\ldots,8\}$. At rank-one incidence with $L_I$, choose a nonnegative source representative

$$
C=\begin{pmatrix}u\\B\end{pmatrix},\qquad
u=(u_1,u_2,0,\ldots,0,u_j,u_{j+1},0,\ldots,0),
$$

where all four displayed coefficients are nonzero, $u_1>0$, and the outside $2\times4$ block has rank two. The source supported line maps to the unique line $Y\cap L_I$, by the physical incidence identity.

For two ordered outside labels $s<t$, a minor using one supported label i equals

$$
\Delta_{\{i,s,t\}}(C)=
\begin{cases}
u_i\det(B_s,B_t),&i<s\text{ or }t<i,\\
-u_i\det(B_s,B_t),&s<i<t,
\end{cases}
$$

where the column set is put in increasing order on the left. Thus:

* If the columns in either one gap span rank two, a nonzero minor from that gap forces all four $u_i$ to be positive. Every cross-gap $2$-minor must then vanish, because its signs at the first and second supported pairs are opposite. The other gap must have rank zero.
* If neither gap has rank two, total outside rank two forces ranks $(1,1)$. A nonzero cross-gap minor gives the supported-line signs $(+,+,-,-)$.

The complete generic allocation list is therefore

$$
(r_G,r_H)=(2,0),(0,2),(1,1),
$$

with sign patterns $(+,+,+,+)$ for the first two alternatives and $(+,+,-,-)$ for the last. This argument includes all nonzero supported coefficients and does not assume that the remaining rank-three configuration is simple or excludes antiparallel columns.

The omitted supported-coordinate loci have base codimension at least one in $\mathbb P(L_I)$; their target dimension is at most $2+\dim\operatorname{Gr}(2,6)=10$. Higher incidence $\dim(Y\cap L_I)\geq2$ has dimension at most eight. Neither can supply an additional eleven-dimensional facet phase.

## The $1245$ facet is a known positroid image

Here $G=\{3\}$ and $H=\{6,7,8\}$. The $(2,0)$ alternative is impossible. The $(0,2)$ alternative has loop column 3 and a rank-two block on $678$.

Deleting column 3 leaves the ordered seven labels $1245678$. Their $7\times7$ external matrix is invertible. On this selected Grassmannian $\operatorname{Gr}(3,7)$, the remaining condition is the ordinary cyclic boundary

$$
\Delta_{678}=0.
$$

The amplituhedron map is an algebraic isomorphism of the ambient Grassmannian and takes this divisor to $D_{1245}$. Its closed nonnegative region is a positroid positive geometry of dimension eleven.

The other allocation $(1,1)$ has all columns $678$ parallel. Consequently

$$
\dim(V\cap\mathbb R^{12345})=2,
$$

and the interval-incidence identity gives

$$
\dim(Y\cap L_{12345})\geq2.
$$

This is a ten-dimensional Schubert locus, so this allocation contributes no eleven-dimensional phase. Equivalently, its largest source cell has dimension eleven and a one-dimensional corank-one fiber. Its supported line has signs $(+,+,-,-)$ and can give a lower-dimensional part of the raw set $D_{1245}(\mathbb R)\cap\mathcal A$ outside the regularized facet. It must not be appended to the facet pair merely because it satisfies the physical equation.

It follows that the actual regularized facet region is exactly the compact image of the loop-3 positroid region with $\Delta_{678}=0$. Indeed, this is the unique full-dimensional dense phase, its image is closed, and the positroid region is the closure of its open cell. Taking the closure of the relative interior therefore gives precisely this region.

**Theorem.** The entire physical facet pair on $D_{1245}$ is a positive geometry for every positive $8\times7$ external matrix. Its canonical form is the transported cyclic positroid residue

$$
\Omega_{1245}
=\operatorname{Res}_{\Delta_{678}=0}
\Omega\bigl(\operatorname{Gr}_{\geq0}(3,\{1,2,4,5,6,7,8\})\bigr).
$$

The source is twelve-dimensional, so the displayed residue is an eleven-form. The ambient isomorphism preserves its complete boundary recursion, not just its top residue. The physical bracket pulls back to a positive constant times $\Delta_{678}$, fixing the induced orientation. Cyclic relabeling proves the same result for every support with gap sizes $(1,3)$ or $(3,1)$.

## The balanced $1256$ region

Here $G=\{3,4\}$ and $H=\{7,8\}$. The allocations $(2,0)$ and $(0,2)$ have two loop columns and at most six nonloop rows. Their source dimension is at most $\dim\operatorname{Gr}(3,6)=9$, so neither is a full facet phase.

The unique full-dimensional phase is $(1,1)$. Its source positroid variety and closed nonnegative region are

$$
\Pi=\{V\in\operatorname{Gr}(3,8):
\operatorname{rank}C_{34}\leq1,\quad
\operatorname{rank}C_{78}\leq1\},\qquad \Pi_{\geq0}.
\tag{1}
$$

Its bases are exactly the three-subsets not containing $34$ or $78$. The two adjacent parallel-pair conditions have total codimension four, so $\dim\Pi=11$. Its dense positive cell has both pairs nonzero with different column lines. The corank-one fiber-direction condition is then the intersection of those two different lines, hence zero. The map is birational onto $D_{1256}$ and injective on this dense positive cell.

The actual regularized facet region is exactly

$$
P_{1256}=\Phi_Z(\Pi_{\geq0}).
\tag{2}
$$

The argument is the same closure argument as above: all other allocation images have dimension at most nine, the coordinate-degenerate supported lines have dimension at most ten, and the compact image in (2) is the closure of the unique eleven-dimensional phase. This statement is about the actual facet region; it does not identify it with the entire raw intersection with $D_{1256}(\mathbb R)$.

The exact source catalog independently records this maximal positroid and its ten first covers in [the rank-three facet catalog](rank-three/facet-catalog.json). The classification above follows directly from the allocation signs and dimension bounds; the catalog supplies explicit combinatorial indices and further contraction information.

## Positive product parameter and quadrilateral base

Adjacent nonzero parallel columns in a rank-three nonnegative configuration are positive multiples. Replacing each pair by its sum therefore gives a nonnegative core on the six ordered groups

$$
(1,2,34,5,6,78).
$$

Conversely, every nonnegative core $C'\in\operatorname{Gr}_{\geq0}(3,6)$ can be split by

$$
C_3=tC'_{34},\quad C_4=(1-t)C'_{34},\qquad
C_7=sC'_{78},\quad C_8=(1-s)C'_{78},
\qquad 0\leq t,s\leq1.
\tag{3}
$$

This gives an exact surjection from the closed product of two intervals and the positive Grassmannian onto $\Pi_{\geq0}$. Ratios are not unique when a whole pair vanishes, so it is not claimed to be a closed-product isomorphism. On the dense cell the parameters are unique.

The projected target lies in the six-plane

$$
E(t,s)=L_{1256}+
\operatorname{span}\bigl(tZ_3+(1-t)Z_4,\ sZ_7+(1-s)Z_8\bigr).
\tag{4}
$$

For fixed t,s this identifies its fiber with $\operatorname{Gr}_{\geq0}(3,6)$ in the six effective external rows. Every such frame is independent on the closed parameter square. In the quotient $V/L_{1256}\cong\mathbb R^3$, the four exterior rays form a positive ordered projective quadrilateral. The plane $E/L_{1256}$ joins a point on the $34$ edge to a point on the opposite $78$ edge. Their positive intervals avoid the intersection of the two complex supporting lines, so this gives a one-to-one projective-dual quadrilateral base.

An explicit projective description is useful. Write the positive circuit as

$$
\gamma_3q_3-\gamma_4q_4+\gamma_7q_7-\gamma_8q_8=0,
\qquad\gamma_i>0.
$$

For a dual covector with sign pattern $(+,-,-,+)$ on these four rays, set

$$
a=\gamma_3\eta(q_3),\quad b=-\gamma_4\eta(q_4),\quad
c=-\gamma_7\eta(q_7),\quad d=\gamma_8\eta(q_8).
$$

Then $a,b,c,d\geq0$ and $a+b=c+d$. Normalizing both sums to one realizes the base as a square. Effective rows can be taken as

$$
g=\gamma_3 b Z_3+\gamma_4 a Z_4,
\qquad h=\gamma_7 d Z_7+\gamma_8 c Z_8,
$$

alongside $Z_1,Z_2,Z_5,Z_6$. This is the coordinate model from [rank-three boundary geometry](rank-three-boundary-geometry.md).

The dual incidence variety

$$
\widetilde D=\{(E,Y):L_{1256}\subset E,\ \dim E=6,\ Y\subset E\}
\longrightarrow D_{1256}
$$

is a Grassmannian bundle over $\mathbb P^2$ and is small. The closed positive lift is the above quadrilateral family of positive Grassmannians. The dense canonical candidate is the quadrilateral base form wedged with the relative $\operatorname{Gr}_{\geq0}(3,6)$ form. Equivalently, on the split-column source chart it has the usual parallel-column logarithmic factors

$$
\frac{dt}{t(1-t)}\wedge\frac{ds}{s(1-s)}
\wedge\Omega_{\operatorname{Gr}_{\geq0}(3,6)}.
$$

This formula by itself is not a proof of the compactified target's recursive axioms.

## Ten first boundary targets

The four interval endpoints in (3) give loop columns $3,4,7,8$. Their image pairs are known positroid positive geometries under the invertible seven-row external maps. Their complex varieties are the corresponding ten-dimensional Schubert loci

$$
\{Y:\dim(Y\cap E_J)\geq2\},
\qquad J=12456,12356,12568,12567.
$$

For example, loop 3 leaves the rank-one pair $78$; its source rank condition says that the three-plane has a two-plane supported on $12456$.

The six cyclic boundary divisors of the core positive Grassmannian give the six nonloop horizontal targets

$$
D_{1256}\cap D_M,
\quad
M\in\{5678,1678,1278,1234,2345,3456\}.
\tag{5}
$$

Each has dimension ten. For instance, the core cyclic minor on the groups $(1,2,34)$ vanishes precisely when the target meets the span of $(5,6,78)$ inside its recovered six-plane E. This is equivalent on dense rank-one incidence to the additional condition $Y\cap L_{5678}\ne0$. The other five cases follow by the same cyclic-complement calculation.

These are normal irreducible two-divisor varieties by the earlier common-basis positroid argument. Normality alone does not prove positive geometry of their actual closed real image regions. Their first-region identification and the absence of additional divisorial boundaries are detailed in the boundary-geometry note.

All six M in (5) are consecutive-four supports. This gives a concrete bridge to the separate consecutive-facet task. For example, on $D_{5678}$ let its supported line have positive coefficients $u_5,u_6,u_7,u_8$. Its rank-two quotient data can be represented by

$$
Q=(-Z_5,\ u_7Z_7+u_8Z_8,\ Z_8,Z_1,Z_2,Z_3,Z_4).
$$

Modulo that line, $L_{1256}$ is spanned by Q labels $1245$. Thus the balanced horizontal face is the lower $(2,7)$ separated-pair facet $1245$ over the three-dimensional base. The lower facet is an established positive geometry. What remains is the closed total-space recursion of that family; it must be proved independently rather than inferred from its dense lower-rank fiber.

## Positive contraction caution

The dense map in (2) is injective, but its positive closure has nontrivial fibers. If both gap pairs have the same projective column line, their common fiber direction can be one-dimensional. The two gap pairs may occupy opposite rays of that line; discarding this antiparallel case is incorrect.

One explicit nonnegative configuration has columns

$$
(e_3,\ e_1+e_3,\ e_1,\ e_1,\ e_2,\ -e_1+e_2,\ -e_1,\ -e_1).
$$

It has rank three, all ordered maximal minors nonnegative, and both required adjacent parallel pairs. With the normalized alternating kernel vector $(-,+,-,+,-,+,-,+)$, shifts by $q e_1$ remain nonnegative for $|q|<1/2$. The relevant source stratum has dimension seven and image dimension six; its two cyclic arcs lie in distinct planes through the antiparallel line. The updated exact catalog records this stratum in addition to the two five-dimensional same-ray strata whose images have dimension four.

These contractions lie in higher target incidence and do not create a new eleven-dimensional phase. They do prevent an argument that replaces the whole closed map by a global isomorphism.

## Remaining requirement

The gap-size $(1,3)$ facet is fully solved by its ambient positroid isomorphism. The gap-size $(2,2)$ facet has an exact single-positroid region, an explicit compact incidence lift, and four fully understood first boundary pairs. Its six horizontal pairs in (5) are the precise outstanding positive-geometry problem. A proof for them from the consecutive-facet construction, combined with the source pole-center argument and unit residue comparison, would finish this balanced facet without assuming that an interior Grassmannian bundle automatically implies positive geometry.
