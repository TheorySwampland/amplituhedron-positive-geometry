# Rank-three facet source catalog

Date: 2026-11-15. Parameters: \((k,n,m)=(3,8,4)\). Status: exhaustive exact combinatorial catalog, with geometric deductions using the proved rank-three fiber theorem; independent review pending. No claim of novelty is made.

## Result

The three cyclic and reversal classes of physical facets have representatives \(D_{1234}\), \(D_{1245}\), and \(D_{1256}\). Their outside label sets are respectively \(5678\), \(3678\), and \(3478\).

Each preimage has exactly one maximal positroid source cell whose image has dimension eleven. The regularized actual facet region is the compact positive image of that cell's positroid closure.

| Physical support | Source description of the full-dimensional phase | Source dimension | Fiber dimension | Image dimension |
| --- | --- | ---: | ---: | ---: |
| \(1234\) | \(\operatorname{rank}C_{5678}\leq2\) | 13 | 2 | 11 |
| \(1245\) | \(C_3=0,\ \operatorname{rank}C_{678}\leq2\) | 11 | 0 | 11 |
| \(1256\) | \(\operatorname{rank}C_{34}\leq1,\ \operatorname{rank}C_{78}\leq1\) | 11 | 0 | 11 |

The middle facet is isomorphic, including its positive region, to a positroid variety in \(\operatorname{Gr}(3,7)\). Therefore it is a positive geometry for every positive \(Z\), with the orientation transported from the actual facet.

For the balanced facet \(D_{1256}\), all ten source facets of its full-dimensional phase map to ten distinct ten-dimensional actual boundary varieties. Its positive projection can fail to be injective only over the images of three smaller positroid closures: one has source/image dimensions \(7/6\), and two have dimensions \(5/4\). The seven-dimensional source case involves antiparallel gap directions and is essential.

## Artifact

* [Enumeration source](rank-three/facet-catalog.py).
* [Complete targeted output](rank-three/facet-catalog.json).

Run from the repository root:

~~~sh
uv run python research/tree-amplituhedron-positive-geometry/work/rank-three/facet-catalog.py
~~~

The script uses only the Python standard library. It enumerates all 26,799 rank-three positroids on eight labels, then selects the three physical preimages. No external matrix is sampled and no symbolic Jacobian is computed.

The output records bounded affine permutations, complete Grassmann necklaces and basis sets for every maximal source phase, source and image dimensions, physical zeros, source codimension-one covers, maximal common source frontiers, and maximal positive-dimensional fiber cells. Cell IDs are deterministic indices in the lexicographically sorted affine-permutation list; the affine permutation is the intrinsic identifier.

## Exact enumeration

A bounded affine permutation is recorded by its one-based window \(f(1),\ldots,f(8)\), satisfying

\[
i\leq f(i)\leq i+8,\qquad
f(i+8)=f(i)+8,\qquad
\sum_{i=1}^{8}(f(i)-i)=24.
\]

The script enumerates each permutation of the residue labels and chooses the loop or coloop decoration of its fixed points subject to this rank condition. This exhausts bounded affine permutations of type \((3,8)\).

Its Grassmann necklace is obtained by the finite juggling rule

\[
I_a=\{f(j)\bmod8:a-8\leq j<a,\ f(j)\geq a\}.
\]

A triple \(B\) is a basis precisely when \(B\geq_a I_a\) in every cyclic Gale order. These are the standard positroid/necklace correspondences; see [Postnikov, *Positive Grassmannian and Polyhedral Subdivisions*, Theorems 3.8 and 3.9](https://math.mit.edu/~apost/papers/positive_Grassmannian.pdf). Source dimension is

\[
\dim\Pi_f=15-\ell(f),
\qquad
\ell(f)=\#\{(i,j):1\leq i\leq8,\ i<j\leq i+8,\ f(i)>f(j)\},
\]

using [Knutson–Lam–Speyer, Theorem 5.9](https://arxiv.org/abs/1111.3660).

For a physical support \(I\), positivity gives

\[
Y\in D_I
\iff \operatorname{rank}C_{I^c}\leq2
\iff \text{no basis of }C\text{ is contained in }I^c.
\]

Thus selecting a preimage requires only testing four forbidden triples. Source closure containment is basis-set inclusion. The maximal phases are the maximal basis sets satisfying the forbidden-triple condition.

The [rank-three fiber theorem](rank-three-fiber.md) computes the fiber dimension from loops, parallel classes, and deficient cyclic-interval plane flats. Cyclic-interval ranks come directly from the necklace's greedy basis. Subtracting that fiber dimension from source dimension gives the image dimension for every positive \(Z\), rather than a sampled or merely generic lower bound.

## Full-dimensional source identifier

| Support | Cell ID | Bounded affine permutation |
| --- | ---: | --- |
| \(1234\) | 14665 | \([4,5,6,9,7,8,10,11]\) |
| \(1245\) | 18267 | \([5,6,3,7,9,8,10,12]\) |
| \(1256\) | 18365 | \([5,6,4,7,9,10,8,11]\) |

The necklaces are:

\[
\begin{aligned}
1234:\quad&
(123,\ 234,\ 345,\ 456,\ 156,\ 167,\ 178,\ 128),\\
1245:\quad&
(124,\ 245,\ 456,\ 456,\ 567,\ 167,\ 178,\ 128),\\
1256:\quad&
(123,\ 235,\ 356,\ 456,\ 567,\ 167,\ 127,\ 128).
\end{aligned}
\]

Their basis descriptions are especially short:

* For \(1234\), all triples except the four triples contained in \(5678\).
* For \(1245\), all triples avoiding label \(3\), except \(678\).
* For \(1256\), all triples except those containing either pair \(34\) or pair \(78\).

The full JSON also records the individual bases explicitly.

## All maximal source phase

Write \(r(S)=\operatorname{rank}C_S\). The listed conditions describe the closed source positroid variety; its maximal cell has no additional zero basis.

| Support | Cell ID | Source condition | Source/fiber/image dimension |
| --- | ---: | --- | --- |
| \(1234\) | 14665 | \(r(5678)\leq2\) | \(13/2/11\) |
| \(1245\) | 10859 | \(r(123678)\leq2\) | \(11/2/9\) |
| \(1245\) | 14675 | \(r(678)\leq1\) | \(11/1/10\) |
| \(1245\) | 16079 | \(r(345678)\leq2\) | \(11/2/9\) |
| \(1245\) | 18267 | \(C_3=0,\ r(678)\leq2\) | \(11/0/11\) |
| \(1256\) | 10229 | \(r(123478)\leq2\) | \(11/2/9\) |
| \(1256\) | 16079 | \(r(345678)\leq2\) | \(11/2/9\) |
| \(1256\) | 18365 | \(r(34)\leq1,\ r(78)\leq1\) | \(11/0/11\) |
| \(1256\) | 14678 | \(C_7=C_8=0\) | \(9/0/9\) |
| \(1256\) | 21150 | \(C_3=C_4=0\) | \(9/0/9\) |

The corresponding preimages contain 15,539, 12,261, and 11,723 positive source cells. These are source counts, not numbers of target faces.

Distinct maximal source phases can have intersecting or nested positive images. The maximal common source frontiers in the JSON describe common source points; they are not asserted to equal intersections of target images.

## Regularization deduction

Let \(P\) be the compact positive image of the unique eleven-dimensional source phase for a chosen facet, and let \(Q\) be the union of the other maximal phase images. Exhaustiveness of the source catalog gives

\[
D_I(\mathbb R)\cap\mathcal A=P\cup Q.
\]

The set \(Q\) has dimension at most ten. The set \(P\) is closed, because it is the continuous image of a compact nonnegative positroid closure. Its top positive cell maps to an open eleven-dimensional subset of the irreducible divisor \(D_I\), by the constant-rank theorem. Density of that source cell and compactness show that \(P\) is the closure of this open image.

Therefore

\[
\overline{\operatorname{int}_{D_I(\mathbb R)}
(D_I(\mathbb R)\cap\mathcal A)}=P.
\tag{1}
\]

Indeed, outside the closed set \(P\), the remaining set \(Q\) has no relative interior; conversely the dense top-cell image is contained in that interior. This is the actual regularized facet region. Lower-dimensional positive appendages in \(Q\) do not create an additional full facet pair.

For \(1234\) there is only one maximal source phase, so \(Q\) is empty.

## Positive geometry of the short-gap facet

For \(I=1245\), remove row \(3\) of \(Z\). The remaining \(7\times7\) matrix \(Z_{\widehat3}\) is invertible. Multiplication by it is a global complex Grassmannian isomorphism

\[
\operatorname{Gr}(3,\mathbb C^{\{1,2,4,5,6,7,8\}})
\longrightarrow\operatorname{Gr}(3,7).
\]

Under this isomorphism the physical equation becomes

\[
\langle CZ_{\widehat3}\,Z_1Z_2Z_4Z_5\rangle
=\Delta_{678}(C)\det Z_{\widehat3},
\]

up to one fixed ordering sign. The unique full source phase is consequently the positroid divisor \(\Delta_{678}=0\) in this seven-column Grassmannian.

By (1), its nonnegative part maps exactly onto the actual facet region, not merely onto a dense subset. Positroid varieties with their nonnegative parts are positive geometries. Transporting the induced facet orientation through the isomorphism proves the full recursive positive geometry of the \(D_{1245}\) facet for every positive \(Z\).

Cyclic rotation and reversal give the corresponding statement for every physical facet of this gap type. This result addresses one of the three facet classes; it does not settle the other two classes or the complete \((3,8)\) amplituhedron.

## First frontier of the balanced facet

Let \(\Pi_{\mathrm{bal}}\) be the full phase \(r(34)\leq1,\ r(78)\leq1\). It has ten source boundary divisors. Every one has source dimension ten, zero fiber dimension, and image dimension ten.

| Source cell ID | Additional source condition | Additional physical zero |
| ---: | --- | --- |
| 11295 | \(r(1234)\leq2\) | \(5678\) |
| 18269 | \(C_3=0\) | \(1245\) |
| 18366 | \(C_8=0\) | \(1267\) |
| 18367 | \(r(1278)\leq2\) | \(3456\) |
| 18371 | \(r(1678)\leq2\) | \(2345\) |
| 18389 | \(C_7=0\) | \(1568\) |
| 18401 | \(r(5678)\leq2\) | \(1234\) |
| 18461 | \(C_4=0\) | \(2356\) |
| 18651 | \(r(3456)\leq2\) | \(1278\) |
| 20964 | \(r(2345)\leq2\) | \(1678\) |

All rows retain the defining pair-rank conditions of \(\Pi_{\mathrm{bal}}\), except where a loop makes one redundant.

These ten images are distinct actual codimension-one boundary varieties of the balanced facet. The whole main projection is birational. Its generic coefficient-rank drop cannot dominate a reached divisor, by the codimension bound in the global obstruction route. Thus at a generic point of each listed source divisor the map is locally an isomorphism, so its genuine source boundary maps to a genuine target boundary. Distinct additional physical zero sets distinguish the image varieties.

Conversely, every target boundary point has source preimages in the boundary of the compact positive source phase: an interior source point maps openly to the facet. The source boundary is the union of these ten positroid divisors. Hence there are no other codimension-one boundary varieties. Regularizing on each image variety gives the compact positive image of the corresponding source divisor. Further recursive behavior still requires its own argument.

## Positive contraction locus of the balanced facet

The maximal descendant cells with positive-dimensional cell fibers are:

| Cell ID | Source condition in addition to the balanced phase | Source/fiber/image dimension |
| ---: | --- | --- |
| 12509 | \(r(3478)\leq1,\ r(123478)\leq2,\ r(345678)\leq2\) | \(7/1/6\) |
| 5166 | \(r(123478)\leq1\) | \(5/1/4\) |
| 26767 | \(r(345678)\leq1\) | \(5/1/4\) |

Their affine permutations are respectively

\[
[3,9,4,6,7,13,8,10],\qquad
[2,3,4,7,13,14,8,9],\qquad
[9,10,4,5,6,7,8,11].
\]

In the first cell, the two gap pairs occupy opposite rays on a common line, and the two remaining arcs lie in distinct planes through that line. It must not be omitted by replacing “same projective line” with “same positive ray.” The following explicit source matrix supplies such a configuration, with its columns displayed:

\[
(0,0,1),\ (1,0,1),\ (1,0,0),\ (1,0,0),\
(0,1,0),\ (-1,1,0),\ (-1,0,0),\ (-1,0,0).
\]

The other two cells have six columns on one positive ray and the two complementary adjacent labels as coloops.

Every nontrivial positive fiber is contained in the image of the closure of one of these three cells. To see why the cellwise list suffices, take a relative interior point of a positive-dimensional convex fiber. Its active zero Plücker set is constant on the fiber's relative interior, so it lies in a source cell with positive-dimensional cell fiber. Fiber endpoints lie in that cell's closure. The exact enumeration then gives the three maximal possibilities.

Thus noninjectivity of the balanced positive projection is confined to a target subset of dimension at most six, of codimension at least five in the facet. The latter two images reduce to six-vertex cyclic four-polytopes after quotienting by their two adjacent coloop rows. The six-dimensional antiparallel image is the larger remaining contraction geometry.

This bounds the positive contraction locus. It does not assert that all three closures have nontrivial fibers at every boundary point, nor that controlling these sets alone proves the entire facet recursion.

## Consecutive frontier

The full consecutive phase has nine source codimension-one covers. Two have image dimension ten, while seven still have image dimension eleven. Therefore its source facet list cannot be used directly as the target facet-boundary list.

Intersecting with every other physical divisor and retaining maximal source cells of image dimension ten produces eighteen distinct source descriptions of target boundary components. The output groups them by additional physical support; IDs 14821 and 14675 each appear under two supports and must be counted once.

Four are the base-simplex boundaries of the consecutive incidence chart:

| Base boundary | Cell ID | Source condition | Source/fiber/image dimension |
| --- | ---: | --- | --- |
| \(u_1=0\) | 14683 | \(r(15678)\leq2\) | \(12/2/10\) |
| \(u_2=0\) | 16803 | \(C_2=0,\ r(5678)\leq2\) | \(10/0/10\) |
| \(u_3=0\) | 18303 | \(C_3=0,\ r(5678)\leq2\) | \(10/0/10\) |
| \(u_4=0\) | 14845 | \(r(45678)\leq2\) | \(12/2/10\) |

In particular, the middle base faces occur in source codimension three while mapping to target codimension one. The other fourteen source descriptions match the fourteen physical facets of the lower \((2,7)\) amplituhedron appearing in the dense consecutive-facet fiber. The catalog supplies exact source labels for the compactification analysis; it does not replace the proof of oriented gluing at their contacts.

## Remaining use

The short-gap facet is now reduced completely to a standard positive positroid pair. The other two classes have sharply different mechanisms:

* The consecutive facet has a two-dimensional generic fiber and requires a compactification of its lower-rank factorization.
* The balanced facet is birational, has ten explicitly identified boundary divisors, and has a positive contraction locus of dimension at most six.

These are source and boundary descriptions for further proofs. They do not infer the general proposition from a cell count, smoothness, or contractibility alone.
