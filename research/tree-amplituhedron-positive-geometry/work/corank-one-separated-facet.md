# Separated facet source in every corank one rank

Date: 2026-11-15. Status: current derivation, independent review pending. For $n=k+5$, every physical support formed by two nonadjacent adjacent pairs has exactly one full-dimensional positive source phase. Its source projection is birational. This extends the rank-three separated-phase calculation; it does not prove every descendant image normal in higher rank.

## Statement

After a positivity-preserving cyclic rotation, write the physical support as

$$
I=\{1,2,p,p+1\},\qquad
G=\{3,\ldots,p-1\},\qquad
H=\{p+2,\ldots,n\}.
$$

Assume both gaps are nonempty and put $g=|G|$, $h=|H|$. Then $g+h=k+1$ and $1\leq g,h\leq k$. Let

$$
\Pi_{G,H}=
\{V\in\operatorname{Gr}(k,k+5):
\operatorname{rank}C_G\leq g-1,\quad
\operatorname{rank}C_H\leq h-1\}.
\tag{1}
$$

For every positive external Z, the actual regularized physical facet on $D_I$ is exactly the compact image of $(\Pi_{G,H})_{\geq0}$. The source has dimension $4k-1$, its projection is birational onto the normal physical Schubert divisor $D_I$, and its open positive cell maps to the facet interior.

If one gap has size one, this entire closed facet pair is a positive geometry under an invertible minimal-row positroid model. For general g,h, full positive geometry follows if all image closures along the noncollapsed source-facet recursion of (1) are normal, by the uniform corank-one theorem.

## Why the two exterior ranks add

Consider a nonnegative source point for which $V\cap E_I$ is a line with all four supported coordinates nonzero. These conditions hold at a generic point of any full-dimensional physical facet phase. Choose the first source row to be that supported vector u, so the exterior columns have the form

$$
C_{G\cup H}=\begin{pmatrix}0\\ B_{G\cup H}\end{pmatrix},
\qquad\operatorname{rank}B_{G\cup H}=k-1.
$$

For any basis J of this rank-$(k-1)$ exterior configuration, expansion in the first row gives nonzero source k-minors on $J\cup\{1\}$ and $J\cup\{p\}$. Both have the positive source sign. Their ratio has sign

$$
\operatorname{sgn}\left((-1)^{|J\cap G|}\frac{u_p}{u_1}\right)=+1.
\tag{2}
$$

Thus $|J\cap G|$ has the same parity for every exterior basis. The basis-exchange graph is connected, and a single exchange changes that integer by at most one. It is therefore constant, say c.

A basis of the restricted G-configuration extends to an exterior basis, so the largest possible value of $|J\cap G|$ is $\operatorname{rank}C_G$. The constant value is consequently that rank. The same argument on H gives

$$
\operatorname{rank}C_G+\operatorname{rank}C_H=k-1.
\tag{3}
$$

In particular, the two exterior column spans intersect trivially. This conclusion uses positivity of the source minors; it is not an arbitrary linear-algebra assertion about two subspaces.

The two entries of u on each adjacent pair have the same sign. Equation (2) then also determines the relative sign of the second pair from the exterior G-rank. No additional choice of a continuous metric parameter changes the rank allocation.

This parity argument itself does not use $n=k+5$. For arbitrary n, at a nondegenerate supported-line point it still gives $r_G+r_H=k-1$. What is special to corank one is the subsequent identity $d_G+d_H=2$ and the dimension analysis that leaves a unique full phase. For larger n, the allocation statement alone neither controls overlaps of different image phases nor proves their positive-geometry gluing.

## The three possible allocations

Define the cardinality defects

$$
d_G=g-\operatorname{rank}C_G,\qquad
d_H=h-\operatorname{rank}C_H.
$$

Equation (3) and $g+h=k+1$ give $d_G+d_H=2$. Thus the only possibilities are

$$
(d_G,d_H)=(1,1),\ (2,0),\ (0,2),
\tag{4}
$$

with a case omitted if its rank would be negative.

For fixed ranks $r_G,r_H$, the two column-rank conditions involve disjoint matrix blocks. Their full-rank matrix locus is an open subset of a product of two determinantal varieties and a free four-column block. It is nonempty and irreducible. Quotienting by row change gives an irreducible cyclic-interval rank variety, hence a positroid variety. Its codimension in $\operatorname{Gr}(k,k+5)$ is

$$
(k-r_G)(g-r_G)+(k-r_H)(h-r_H).
\tag{5}
$$

For $(1,1)$, (5) is $k+1$, so its source dimension is $5k-(k+1)=4k-1$. At its generic point the gap spans have dimensions $g-1,h-1$ and intersect trivially. The corank-one affine fiber directions must belong to both gap spans, so the generic fiber is zero dimensional. The linear-fiber model therefore makes the projection birational.

For $(2,0)$, the only nontrivial defining rank condition is $r_G\leq g-2$. The source dimension is $3k+2g-4$, and the generic affine fiber is exactly the $(g-2)$-dimensional G-span. Hence its image dimension is

$$
3k+g-2=(4k-1)-h<4k-1.
\tag{6}
$$

Likewise the $(0,2)$ image has dimension $(4k-1)-g$. These dimension statements follow directly from the rank-one-update fiber equations; the [twist rigidity theorem](twist-fiber-rigidity.md) also makes the ranks constant on the positive cells.

Thus only the middle allocation has a full-dimensional physical facet image.

## Entire regularized facet

The rank-preservation theorem identifies the source physical condition with $V\cap E_I\ne0$. The image locus where this intersection has dimension at least two lies in the singular stratum of $D_I$, of smaller dimension. On the rank-one locus, setting any supported coordinate $u_i$ to zero gives a proper divisor in the projective three-dimensional line-incidence base, so it also cannot support a full-dimensional facet phase.

Consequently every full-dimensional positive facet piece is accounted for by (3)–(4). The two outer allocations have strictly smaller image dimension by (6). The middle source positive closure maps compactly, and its open cell has full image dimension $4k-1$; its complex image is therefore the whole irreducible divisor $D_I$. Its image interior is the open-cell image by the uniform corank-one interior theorem.

The actual regularized facet is the closure of its full-dimensional positive part. It is therefore precisely the closed image of (1). Any lower-dimensional appendage from an outer allocation is not promoted to that boundary pair. This is the same regularization distinction used in the earlier rank-two and rank-three constructions.

## The one-label gap theorem

Suppose $g=1$. Equation (1) makes that gap column a loop. Deleting it leaves $k+4$ external rows, an invertible square matrix. In the reduced cyclic order, the physical four-label support is consecutive, and the complementary H-block has k labels. Its source condition is the cyclic positroid divisor

$$
\Delta_H=0\quad\text{in }\operatorname{Gr}_{\geq0}(k,k+4).
$$

The entire closed facet, with all recursive boundary pairs and canonical residues, is its image under that invertible external map. Hence it is a positive geometry for every positive external matrix, in every k. The case $h=1$ follows by exchanging the two cyclic gaps.

For $g,h\geq2$, the source (1) still projects birationally and has the exact real frontier given by [the uniform reduction](twist-fiber-rigidity.md). Its target normality is already known because it is a physical Schubert divisor. The remaining higher-rank requirement is normality of its recursively needed noncollapsed descendant images, not an additional full-dimensional source-phase classification.

The consecutive case has one empty gap and is outside the theorem above. Its source has exterior rank at most $k-1$ on $k+1$ labels, generic fiber dimension $k-1$, and the dense simplex family with lower amplituhedron $\mathcal A_{k+4,k-1,4}$. Its higher-dimensional-fiber boundary recursion remains a separate problem beyond the established low ranks.
