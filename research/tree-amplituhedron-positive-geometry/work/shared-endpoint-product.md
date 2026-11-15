# Shared-endpoint H1 product region

Status: complete derivation for the two shared-endpoint regions \(R_1,R_5\), 2026-11-15; **independent review pending**. The proof uses the actual nine-dimensional positroid source and its noncollapsed descendant recursion. It does not replace the compactification by the naive boundary of a product parametrization. Full positive geometry of H1 still requires its other unresolved first boundary pairs.

## Statement and source

Let \(Z\in\mathbb R^{8\times7}\) have positive ordered seven-minors, put

\[
A=\operatorname{span}(Z_1,\ldots,Z_5),\qquad
M=\operatorname{span}(Z_5,Z_6,Z_7,Z_8),\qquad C=A\cap M,
\]

and define \(R_5\) as the closure of

\[
\{T+\mathbb Cv:T\in\operatorname{Gr}_{>0}(2,5),\quad
v\in\Delta(Z_5,Z_6,Z_7,Z_8)^{\circ}\}.
\tag{1}
\]

The rank-three source is the positroid variety

\[
\Pi_R=\{V\in\operatorname{Gr}(3,8):
\operatorname{rank}C_{1234}\leq2,
\operatorname{rank}C_{678}\leq1\}.
\tag{2}
\]

It has dimension nine. Its dense positive cell has the product parametrization (1): \(T=V\cap E_{12345}\) is a supported nonnegative two-plane, and \(V\cap E_{5678}\) is a supported nonnegative line. Conversely these two inputs span a nonnegative source plane. The positroid closure theorem and compactness identify the entire closed positive image of (2) with \(R_5\), including limits where the product parametrization has rank drop.

Its complex image is the nine-dimensional Richardson variety

\[
X_R=\{Y:\dim(Y\cap A)\geq2,\quad Y\cap M\ne0\}
\subset\operatorname{Gr}(3,7).
\tag{3}
\]

Indeed \(\dim A=5\), \(\dim M=4\), and \(\dim C=2\), the minimal intersection dimension. The two inputs are recovered generically as \(Y\cap A\) and \(Y\cap M\), so the source map is birational. Normality of (3) is the usual Richardson normality.

**Theorem.** \((X_R,R_5)\) is a positive geometry for every positive external matrix. Its canonical form is the birational pushforward of the positroid canonical form on (2). On the product chart it is

\[
\Omega_{\operatorname{Gr}_{\geq0}(2,5)}\wedge
\Omega_{\Delta^3}.
\tag{4}
\]

The same theorem holds for \(R_1\), with the simplex on \(Z_1,Z_6,Z_7,Z_8\). The cyclic reflection \(1\leftrightarrow5\), \(2\leftrightarrow4\), \(6\leftrightarrow8\) exchanges the two source conditions; the common determinant signs are absorbed into the chosen source and target orientations.

## Why descendant normality is sufficient

The [birational frontier theorem](rank-three-u-closure.md) applies to (2) and every dimension-preserving positroid descendant. It identifies the actual smooth oriented interior with the open-cell image and the complete regularized first boundary pairs with noncollapsed source-facet images. A contracted source facet supplies no codimension-one target boundary.

The [positroid pole-center theorem](positroid-pole-center.md) identifies exactly the same divisors as the simple poles of the source form and gives their unit boundary residues. The [normal-image uniqueness theorem](corank-one-normality-route.md) supplies uniqueness for every normal corank-one image; rational singularities are not needed for that conclusion. Therefore it suffices to prove normality for all descendants reached through noncollapsed facets.

This route includes the shared positive indeterminacy \(T\ni Z_5,v=Z_5\) through the genuine positroid compactification. It does not assume that every coordinate face of the naive product maps to an entire prescribed boundary.

## Finite source classification

Compress the parallel triple 678 to a single core label 6. The six-label core lies in \(\operatorname{Gr}(3,6)\) with \(\operatorname{rank}C_{1234}\leq2\). Its basis mask, in lexicographic order on three-subsets, is `0xffbec`. Expanding the last core label into three positive parallel columns adds two dimensions and preserves the loop-free closure order.

The exact retained enumeration gives 87 loop-free source descendants. Following only source facets whose image preserves dimension reaches 77 cells, including the root:

| Dimension | Reachable cells |
| ---: | ---: |
| 9 | 1 |
| 8 | 6 |
| 7 | 19 |
| 6 | 30 |
| 5 | 21 |

The computation and complete basis-mask records are in [shared-endpoint-product-catalog.py](shared-endpoint-product-catalog.py) and [its JSON output](shared-endpoint-product-catalog.json). Run `uv run python work/shared-endpoint-product-catalog.py` from the unit. The script imports the existing six-label positroid enumeration, computes interval ranks after expansion, and uses the proved rank-three fiber formula. Since 678 is already a deficient rank-one interval, the fiber direction is its line if every other deficient interval span contains it, and zero otherwise. No numerical dimension sampling is used.

A loop-containing descendant has an invertible supporting external map and is already a positive geometry. The loop-free connected possibilities are particularly small. Six projective directions consist of the four collinear directions 1234 and the two other directions. A second line can contain the two other directions and at most one of the first four. With five directions, the connected case has one three-point line, possibly a second three-point line. Four connected directions give the already established uniform four-direction model. Everything below that is disconnected. The exact catalog records all instances and the normality model assigned to each one.

The new normality arguments needed here are Cartier sections of normal Schubert or positroid varieties. They are proved next.

## A dimension lemma for the Cartier sections

The two-plane C contains \(\mathbb C Z_5\), and its other generator has nonzero coordinates on each of \(Z_1,\ldots,Z_4\). This follows from the unique eight-row relation, whose coefficients are all nonzero. In particular, a coordinate subspace of A not containing \(Z_5\) and using at most three of the other four labels has zero intersection with C. A coordinate three-plane containing \(Z_5\) meets C exactly in that line.

Suppose a normal Cohen–Macaulay variety G is defined by conditions on \(T=Y\cap A\), together with \(\dim(Y\cap A)\geq2\), and generically has the form of a \(\mathbb P^4\)-bundle over an irreducible family P of two-planes in A. Intersect G with the Cartier Schubert divisor \(D_M=\{Y:Y\cap M\ne0\}\).

If \(T\cap C=0\), the extension line \(Y/T\) is restricted to the projectivized four-dimensional image of M, giving a \(\mathbb P^3\)-fiber. If \(T\cap C\ne0\), every extension line is allowed, giving at most \(\mathbb P^4\). The remaining locus \(Y\subset A\) that meets M has dimension five: it is the Schubert divisor of three-planes in the five-space A meeting C.

Consequently, if the bad base \(\{T\in P:T\cap C\ne0\}\) has dimension at most \(\dim P-2\), all top-dimensional components of \(G\cap D_M\) are in the first open bundle. That bundle is irreducible. The Cartier section is Cohen–Macaulay and pure of dimension \(\dim P+3\), with no embedded components; its generic point is smooth. It is therefore reduced and irreducible and equals the desired image closure. The established \(R_1\) theorem for corank-one positroid images then gives normality by Serre's criterion.

The following cases verify the bad-base dimension explicitly. No connected-fiber normality argument is used.

## All five eight-dimensional base-facet images

A base facet of \(\operatorname{Gr}_{\geq0}(2,5)\) has equation \(\Delta_{ij}(T)=0\) for a cyclic adjacent pair. Let \(K_3\subset A\) be the coordinate three-plane on the complementary labels. Its base variety is

\[
P=\{T\in\operatorname{Gr}(2,A):T\cap K_3\ne0\},\qquad\dim P=5.
\]

The ambient variety

\[
G=\{Y:\dim(Y\cap A)\geq2,\quad Y\cap K_3\ne0\}
\]

is a nine-dimensional Schubert variety for the nested flag \(K_3\subset A\), hence normal and Cohen–Macaulay.

The bad base has dimension at most three. Choose a line \(v\subset T\cap C\). If \(v\not\subset K_3\), the second direction of T lies in \((K_3+v)/v\), giving a \(\mathbb P^2\), over a one-dimensional choice of v. If \(v\subset K_3\), then v must be \(\mathbb C Z_5\), and all two-planes through it form \(\mathbb P^3\). The exceptional case \(T=C\) is smaller. Thus the dimension lemma applies: the cut \(G\cap D_M\) is an irreducible reduced Cohen–Macaulay eightfold, and \(R_1\) makes it normal.

This proves all five base-facet image normalities at once. When the complementary three-plane excludes \(Z_5\), the variety is also directly a Richardson intersection; the Cartier proof handles the other cases without an extra genericity assumption.

The sixth noncollapsed loop-free first boundary is the disjoint \(5|3\) product K, already proved positive in [disjoint-product-theorem.md](disjoint-product-theorem.md). The remaining three first boundaries have source loops 6, 7, or 8 and are invertible images.

There is one additional source facet of dimension eight, with core mask `0xdaaa4`: label 5 is a coloop and the other seven labels carry a rank-two plane with 678 parallel. Its image has dimension seven, so it is contracted and is not a first boundary. This is exactly why a source-facet count must be distinguished from the target's nine first boundaries.

## Seven-dimensional shared-triple image

Suppose the rank-two base has a three-label parallel class S containing label 5. Set \(J=A\setminus S\), a coordinate two-plane disjoint from C. The base is

\[
P=\{T:T\cap J\ne0\},\qquad\dim P=4.
\]

The eight-dimensional ambient G defined by \(\dim(Y\cap A)\geq2\) and \(Y\cap J\ne0\) is a normal Cohen–Macaulay Schubert variety. A two-plane meeting both J and C is the span of one line from each, so the bad base has dimension two. The dimension lemma gives an irreducible reduced Cohen–Macaulay seven-dimensional section \(G\cap D_M\), hence normality by \(R_1\).

The three source instances have core masks `0xf79e0`, `0x0fbec`, and `0x7f86c`. The JSON retains an explicit expanded-label permutation from each to the first model. Base triples not containing the shared label lead to the already proved uniform-four-direction source image instead.

## Seven-dimensional two-pair image

Now the rank-two base has two disjoint parallel pairs, one of which contains label 5. Let their complementary coordinate three-planes be \(K_1,K_2\subset A\), numbered so that \(Z_5\in K_1\). Then

\[
K_1+K_2=A,\quad \dim(K_1\cap K_2)=1,\quad
C\cap K_1=\mathbb C Z_5,\quad C\cap K_2=0.
\]

The base P of two-planes meeting both three-planes has dimension four. Its lifted ambient

\[
G=\{Y:\dim(Y\cap A)\geq2,\quad Y\cap K_1\ne0,\quad Y\cap K_2\ne0\}
\tag{5}
\]

is a normal Cohen–Macaulay positroid variety in an auxiliary basis. To verify this, reorder the five coordinate labels so the two pairs are 12 and 45 and the remaining singleton is 3, then adjoin two complementary basis vectors as 6,7. The conditions are precisely

\[
\operatorname{rank}Y_{67}\leq1,\quad
\operatorname{rank}Y_{1267}\leq2,\quad
\operatorname{rank}Y_{4567}\leq2.
\tag{6}
\]

These are cyclic interval rank conditions for a nonempty positroid. For example, take the supported two-plane with columns \((1,t_i)\), slopes \((0,0,1,2,2)\), and a third row of heights \((1,0,0,1,2)\); append two columns \((0,0,1)^{\mathsf T}\). Its nonzero minors are exactly the bases not excluded by (6). Thus (6) defines its positroid variety, of dimension eight. The coordinate reordering is used only for complex normality, not to identify positive regions.

The bad base again has dimension two. For a line \(v\subset C\) different from \(Z_5\), the second T-direction belongs to both hyperplanes \((K_1+v)/v\) and \((K_2+v)/v\) in the four-space \(A/v\). They are distinct because \(K_1+K_2=A\). Their intersection gives a \(\mathbb P^1\), over the one-dimensional choice of v. For \(v=Z_5\), the first condition is automatic and the second gives a \(\mathbb P^2\). Hence the bad base has dimension at most two throughout.

The dimension lemma proves the corresponding sevenfold \(G\cap D_M\) is reduced, irreducible, Cohen–Macaulay, and normal. The four source instances have core masks `0x7fbe0`, `0xcf9ec`, `0x7e3ec`, and `0xfe1ec`. Their expanded matroids are isomorphic to the first model; explicit witnesses are retained in the catalog.

## Closure of the finite normality induction

Every one of the 77 reached loop-free images is now normal:

| Normality input | Cells |
| --- | ---: |
| Root Richardson variety | 1 |
| Eight-dimensional flag-Schubert Cartier cut | 5 |
| Seven-dimensional shared-triple Cartier cut | 3 |
| Seven-dimensional two-pair positroid Cartier cut | 4 |
| Disjoint rank-two/rank-one product, line factor size at least two | 26 |
| Fixed-coloop rank-two hypersurface | 3 |
| Fixed-coloop rank-two three-class Dynkin model | 11 |
| Uniform four-direction quiver model | 3 |
| Three-rank-one block image | 21 |

The last five inputs are established in the [disjoint product theorem](disjoint-product-theorem.md), [closure catalog's fixed-coloop arguments](rank-three-closure-catalog.md), [four-block theorem](rank-three-four-block.md), and [three-block theorem](rank-three-block-image.md). For a fixed-coloop seven-dimensional image, the quotient target is the smooth \(\operatorname{Gr}(2,6)\); its image is a hypersurface, so Cartier Cohen–Macaulayness plus the established \(R_1\) condition gives normality. In dimension six, the three rank-two direction classes give the already proved Dynkin star incidence.

The catalog exhausts the noncollapsed source-facet chains and records every child mask, every contracted nonloop facet, and the applicable theorem. Consequently the birational frontier, pole-center, and normal-image uniqueness theorems apply recursively from the root to the loop or zero-dimensional ends. This proves the whole closed positive-geometry pair \((X_R,R_5)\), with normalized residues \(\pm1\) at its oriented zero-dimensional boundaries.

The product expression (4) is its canonical form. Its normalization follows from the unit H1 source factorization and the two height-coordinate residues giving this horizontal facet, recorded in [rank-three-height-form.md](rank-three-height-form.md). Hence it agrees with the horizontal residue required in the H1 candidate form, not merely up to an unspecified scalar.

## Complex transfer to other catalogs

An abstract matroid isomorphism can be used to transfer the **complex normality** proved here. The corresponding coordinate permutation sends the positroid source scheme to the other source scheme. It sends the external kernel to another line with all coordinates nonzero. A complex diagonal change restores the chosen full-support kernel while preserving the target positroid scheme, and induces an isomorphism of quotient Grassmannians and image closures.

This does not identify the oriented positive regions under an arbitrary permutation. The positive-geometry conclusion for another source still uses its own frontier and residue theorem. The JSON includes verified expanded-label permutations to balanced-U representatives: the seven-dimensional models match IDs 12515 or 21026/21012/11373, and the eight-dimensional five-direction models match IDs 21008/11349. These are normality transfers only.

No part of this proof asserts that H1 itself is already a positive geometry; its remaining vertical pairs require their own closure argument.
