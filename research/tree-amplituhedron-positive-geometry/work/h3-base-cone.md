# H3 base cone and unit source form

Date: 2026-11-15. Status: complete finite cone certificate over all H3 base cells, and unit dense source-form factorization; independent review pending. This note does not identify every target boundary: a full-height base divisor can be contracted by loss of base recovery.

## Source and base

Let

$$
\Pi=\{C\in\operatorname{Gr}(3,8):r(C_{1238})\leq2,\ r(C_{5678})\leq2\}.
$$

For $C_8\ne0$, choose its first two row combinations to annihilate column 8. They form a supported rank-two plane T on labels $1234567$. Its base positroid B has parallel classes $123$ and $567$, with singleton 4. The dense base dimension is six. Conversely, a lift is represented by rows $[T;b]$, together with exterior column $C_8=(0,0,v_8)^{\mathsf T}$, $v_8>0$.

For any closed positive base point T define

$$
K(T)=\{b\in\mathbb R^7/T:\Delta_{ijk}([T;b])\geq0\text{ for every }i<j<k\leq7\}.
\tag{1}
$$

The exterior coefficient $v_8$ is independently nonnegative. The calculation below concerns the full cone (1), not only heights obtained by retaining one fixed choice of dense ray coordinates.

## Exact finite classification

There are exactly 259 positroid cells in $B_{\geq0}$. To enumerate them, choose nonempty subsets A of $123$ and C of $567$. If column 4 is nonzero, their three original groups have either three distinct directions or one of the three cyclic pair mergers. The merger of A with C is antiparallel across the two endpoints. These give $7\cdot7\cdot4=196$ cells. With column 4 zero there are another 49 cells. If one endpoint block is entirely zero, the other endpoint block and column 4 must both be nonzero, giving $7+7$ cells.

Every cell has at most three projective directions. A real $\operatorname{GL}_2$ change and positive column scalings therefore reduce every point of it to one fixed rational representative. There is no residual cross-ratio parameter. The three-direction representative uses $(1,0),(1,1),(0,1)$; the cyclic merger uses $(1,0),(0,1),(-1,0)$ in the group order A,4,C. The other two mergers use ordinary repeated first or last directions. This makes an exact calculation on each representative a statement about its entire continuous positive cell.

The reproduction script is [h3-base-cone.py](h3-base-cone.py), with complete records in [h3-base-cone.json](h3-base-cone.json). Run it from the repository root using

~~~sh
uv run sage -python research/tree-amplituhedron-positive-geometry/work/h3-base-cone.py
~~~

The script fixes a nonzero base two-minor, sets the two corresponding height coordinates to zero modulo T, and constructs the rational polyhedral cone from all 35 three-minor inequalities. Sage computes its rays and lineality exactly over $\mathbb Q$. The resulting count is

| Height dimension h | Base cell count |
| ---: | ---: |
| 1 | 2 |
| 2 | 14 |
| 3 | 49 |
| 4 | 92 |
| 5 | 102 |
| Total | 259 |

Every cone is pointed and has exactly h independent extreme rays. Thus every cone is simplicial.

The same script prepends the two T rows to subsets of the height-ray rows and exterior row $e_8$, and checks every maximal coefficient minor. For h=5, an ordering of the five height rays, followed by $e_8$, makes every five-ray selection have nonzero coefficient minors of one common sign. Cauchy–Binet with the positive seven-minors of Z proves all ordered quotient five-minors are strictly positive. The projected fiber is consequently $C_{6,4}$.

For $h\leq4$, the matrix of T and all $h+1$ rays has rank $h+3\leq7$ and maximal coefficient minors of one sign. Its row space cannot contain the strictly alternating kernel of a positive $8\times7$ matrix: a rank-$h+3$ totally nonnegative row space has variation at most $h+2\leq6$, while that kernel has seven sign changes. Hence projection preserves its rank, and the $h+1$ quotient rays are independent. They give an h-simplex. This argument also establishes the claim after restoring arbitrary positive column scalings.

## First base facet

The base B has nine facets. Their generic cone dimensions are:

| Base facet | Height dimension | Generic height fiber after adding exterior 8 |
| --- | ---: | --- |
| $T_1=0$ | 5 | $C_{6,4}$ |
| $T_2=0$ | 4 | Four-simplex |
| $T_3=0$ | 4 | Four-simplex |
| $T_5=0$ | 4 | Four-simplex |
| $T_6=0$ | 4 | Four-simplex |
| $T_7=0$ | 5 | $C_{6,4}$ |
| A merges with 4 | 5 | $C_{6,4}$ |
| 4 merges with C | 5 | $C_{6,4}$ |
| A and C merge cyclically | 5 | $C_{6,4}$ |

At the four height-four coordinate facets, the corresponding height coordinate is forced to zero by the inequalities, so the *rank-three source* column is a loop. At $T_1=0$ or $T_7=0$, a surviving prefix or suffix ray makes that source column positively parallel to column 8 instead. These are distinct types of source degeneration.

At the cyclic A/C merger, T contains the coordinate vector $e_4$. Therefore every target Y of the family contains $Z_4$. Its image is contained in the eight-dimensional variety $\{Y:Z_4\in Y\}\cong\operatorname{Gr}(2,6)$. This base facet has dimension five and still has a four-dimensional fiber at each fixed T, but its total target image is at most eight dimensional. It does not supply a nine-dimensional first boundary of H3. The contraction is due to nonunique recovery of T, and cannot be detected from the height-dimension table alone.

## Exact source-fiber classification

The script also records the minimal rank-three source positroid and its corank-one fiber dimension over each base cell. For a fixed representative T, take the height to be the sum of all extreme rays and set the exterior coefficient to one. Every minor functional nonzero on the height cone is then strictly positive, so this source point belongs to the generic lift cell. Its zero three-minors identify that entire positroid cell.

For the alternating kernel $a=(-1,1,-1,1,-1,1,-1,1)$, every lift is $C+ua^{\mathsf T}$. A vanishing source three-minor gives a linear equation on $u\in\mathbb R^3$: its j-th coefficient is the determinant obtained by replacing row j of that three-column submatrix by the corresponding entries of a. The exact rank of all these equations gives the source-fiber dimension. The [rank-three fiber theorem](rank-three-fiber.md) makes this dimension constant on the whole positive source cell, so the calculation is a matroidal classification rather than a pointwise sample.

| Height dimension | Generic source-fiber dimension | Base cell count |
| ---: | ---: | ---: |
| 1 | 0 | 2 |
| 2 | 0 | 14 |
| 3 | 0 | 49 |
| 4 | 0 | 92 |
| 5 | 1 | 101 |
| 5 | 2 | 1 |

The sole exceptional row is the full-support cyclic A/C merger just described. Thus every height-at-most-four lift cell maps birationally. Every other full-height cell has precisely the expected one-dimensional coefficient fiber and image dimension $\dim B'+4$. The JSON includes every source nonbasis list, source dimension, fiber dimension, and image dimension so that the source sections can be matched directly to a separate positroid catalog.

These are fiber dimensions for each cell's **own minimal source positroid**, not relative fibers in the original closed H3 parent. Every cyclic A/C-merger cell contains $e_4$ in T and maps to a Y containing $Z_4$, even when endpoint loops reduce its minimal fiber dimension. At such a point the two generic endpoint kernel lines can still coincide; extra base conditions may be needed to recover T. A positive singleton fiber in a smaller source cell must not be substituted for a singleton fiber in the entire closed parent.

## Unit source factor

The source canonical form has the dense factorization

$$
\Omega_\Pi=\Omega_{B_{\geq0}}(T)\wedge\Omega_{\Delta^5}(w),
\tag{2}
$$

where w consists of the five height coefficients and the exterior coefficient, with the source-compatible orientation. In particular the coefficient in (2) has magnitude one.

One way to fix the normalization is to start with the top positive Grassmannian $\operatorname{Gr}_{\geq0}(3,8)$. Use column 8 as the exterior pivot, use base pivot $p_{12}=1$, and gauge the first two heights to zero. Put $h_i=\Delta_{i-1,i,i+1}$ for $i=2,\ldots,6$. The Jacobian of these five coordinates with respect to $b_3,\ldots,b_7$ is

$$
p_{23}p_{34}p_{45}p_{56}.
$$

The three remaining cyclic source minors are $p_{67},p_{17},p_{12}$. Substitution into the standard Grassmannian form leaves exactly the rank-two base denominator $p_{12}p_{23}p_{34}p_{45}p_{56}p_{67}p_{17}$. Thus the full top-source form is the rank-two base form wedged with the logarithmic form in the five height coefficients and the exterior coefficient.

Now merge the first two base columns, merge their class with column 3, and perform the reflected two mergers on columns $567$. These are four successive positroid facet residues on the source. At every step the height cone remains five dimensional. Rescaling the disappearing endpoint hinges gives nonzero prefix or suffix indicators, and the resulting six source rays remain an independent simplex configuration. The simplex canonical form is invariant under individual ray rescalings, and its nondegenerate limit has coefficient one. The four source residues and the four corresponding base residues therefore give (2). This is a source residue argument; it does not assume positive geometry of the projected H3 pair.

There is also an explicit final chart. Set $C_1=e_1,C_7=e_2,C_8=e_3$ and write

$$
\begin{aligned}
C_2&=a_2(e_1-\alpha_1e_3),&
C_3&=a_3(e_1-(\alpha_1+\alpha_2)e_3),\\
C_4&=xe_1+ye_2-[x(\alpha_1+\alpha_2)+y(\beta_1+\beta_2)+\gamma]e_3,\\
C_5&=b_5(e_2-(\beta_1+\beta_2)e_3),&
C_6&=b_6(e_2-\beta_2e_3).
\end{aligned}
$$

All eleven displayed parameters are positive on the source cell. The six base coordinates are $a_2,a_3,b_5,b_6,x,y$, and the five height coordinates are $\alpha_1,\alpha_2,\gamma,\beta_1,\beta_2$. Formula (2) is the wedge of the logarithmic differentials of these eleven parameters, up to the single chosen orientation. The nonnegativity inequalities are exactly the two decreasing left height gaps, the two increasing right height gaps, and the remaining middle hinge gap $\gamma\geq0$.

## Full-cone inheritance and limitation

Let $B'\subset B$ be any positroid base closure whose generic cone has h=5, and let $\Pi_{B'}$ be the positroid closure of its generic lifts with all six source coefficients positive. Over $C_8\ne0$, its closed positive source has exactly the full cone (1) over every point of $B'_{\geq0}$.

Indeed, a three-minor involving column 8 is its positive exterior coefficient times a base two-minor. An internal three-minor is linear in $\mathbb R^7/T$. Because the generic cone spans that whole five-dimensional quotient, such a minor vanishes identically on the generic source precisely when all three base two-minors on its labels vanish, equivalently those T columns have rank at most one. These rank conditions persist on the base closure and impose no additional height equation beyond (1). Conversely, all points of the full cone satisfy the source nonbasis equations and positivity, hence belong to the closed positroid source. This is the exact closed-source statement needed for taking rescaled ray limits.

The cone classification and unit source factor are now complete. They provide no blanket claim that every h=5 base descendant maps with a recoverable base or contributes a first target boundary. The cyclic facet above is an explicit reason that the target-incidence contraction analysis must remain a separate part of the H3 proof.
