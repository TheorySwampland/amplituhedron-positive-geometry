# Source section for the endpoint-block height family

Status: exact source identification and dense birational section calculation, 2026-11-15; independent review pending. This note supplies the three eleven-dimensional source parents H₂, H₃, H₄ and their nine ten-dimensional positroid sections for the height-polytope triangulation. It does not prove closed image normality or the full recursive positive geometry of these families.

The endpoint-block construction and positivity of the six quotient rays are established in [rank-three-boundary-geometry.md](rank-three-boundary-geometry.md). Their role as horizontal boundary families is recorded in [rank-three-interval.md](rank-three-interval.md).

## Parent condition

All labels below are original source labels in \(\operatorname{Gr}_{\geq0}(3,8)\). Write \(r_J=\operatorname{rank}C_J\). Each listed closed rank condition defines the closure of the intended dense positroid cell; the dense cell has every unforced ordered three-minor strictly positive.

| Family | Closed source condition | Generic source dimension | Generic image dimension |
| --- | --- | --- | --- |
| H₂ | \(r_{78}\leq1,\ r_{1278}\leq2,\ r_{5678}\leq2\) | 11 | 10 |
| H₃ | \(r_{1238}\leq2,\ r_{5678}\leq2\) | 11 | 10 |
| H₄ | \(r_{1234}\leq2,\ r_{5678}\leq2\) | 11 | 10 |

For H₂ and H₃ the supported two-plane T is the kernel of restriction to the exterior block, respectively 78 and 8. Its first and last endpoint blocks have lengths two and three. For H₄, T is the sum of the generic source lines supported on 1234 and 5678. In each case its positroid base has dimension six.

The height space modulo T has six independent source rays. Projectivization therefore gives a five-dimensional source fiber. Under the external map, the quotient by TZ has dimension five, and the six positive rays give a four-dimensional \(C_{6,4}\) fiber. This accounts for source dimension eleven, target dimension ten, and generic fiber dimension one.

## Ray order and section condition

Use the ordered height rays from the endpoint-block derivation:

\[
\begin{array}{c|c}
H_2&(L_1,H_3,H_4,R_5,Z_7,Z_8)\\
H_3&(L_1,L_2,H_4,R_5,R_6,Z_8)\\
H_4&(L_1,L_2,L_3,R_5,R_6,R_7).
\end{array}
\]

Here \(L_j\) is the weighted prefix indicator on labels at most j, \(H_j\) the weighted hinge at slope \(t_j\), and \(R_j\) the weighted suffix indicator on labels greater than j within the supported interval. The symbol H with a ray subscript denotes a hinge, not the family.

The standard even-omission triangulation consists of the three four-simplices obtained by omitting ray positions 2, 4, and 6. The omitted ray coefficient is zero, and the other five coefficients are positive on the section interior.

| Family | Omitted position | Omitted ray | Additional source condition |
| --- | --- | --- | --- |
| H₂ | 2 | \(H_3\) | \(\Delta_{234}=0\) |
| H₂ | 4 | \(R_5\) | \(r_{56}\leq1\) |
| H₂ | 6 | \(Z_8\) | Column 8 is a loop |
| H₃ | 2 | \(L_2\) | \(r_{23}\leq1\) |
| H₃ | 4 | \(R_5\) | \(r_{56}\leq1\) |
| H₃ | 6 | \(Z_8\) | Column 8 is a loop |
| H₄ | 2 | \(L_2\) | \(r_{23}\leq1\) |
| H₄ | 4 | \(R_5\) | \(r_{56}\leq1\) |
| H₄ | 6 | \(R_7\) | \(r_{78}\leq1\) |

For a prefix indicator, setting its coefficient to zero makes the neighboring heights equal within a repeated-slope block, hence the corresponding source columns parallel. The same argument applies to suffix indicators. For H₂, the coefficient of \(H_3\) is a positive multiple of the second divided difference on the three distinct slopes at labels 2,3,4, hence its vanishing is precisely \(\Delta_{234}=0\). An exterior ray omission sets its sole source column to zero.

Every section is a positroid cell of dimension ten, not merely a semialgebraic slice of a larger cell. All five retained quotient rays are independent. Combined with rational recovery of T on the dense target rank locus, this makes each section map birational onto its ten-dimensional image. It does not establish any claim about every descendant or boundary fiber.

## Exact basis mask

The mask convention agrees with [rank-three/facet-catalog.py](rank-three/facet-catalog.py): bit j corresponds to the j-th lexicographically ordered three-element subset of \(\{1,\ldots,8\}\), starting with bit zero for 123. A bit is one precisely for a basis. Affine permutations are displayed in the catalog's one-based convention.

| Family | Omission | Basis mask | Affine permutation | Source dimension | Fiber dimension |
| --- | --- | --- | --- | --- | --- |
| H₂ | None | `0x7dff7ffefffcf` | `(4,5,6,9,7,11,8,10)` | 11 | 1 |
| H₂ | 2 | `0x7dff7ffcfffcf` | `(5,4,6,9,7,11,8,10)` | 10 | 0 |
| H₂ | 4 | `0x79ef7bfef7fcf` | `(4,5,7,9,6,11,8,10)` | 10 | 0 |
| H₂ | 6 | `0x2cb72dde5bbcf` | `(4,5,6,9,7,11,10,8)` | 10 | 0 |
| H₃ | None | `0xffffffdfffbde` | `(3,5,6,9,7,8,12,10)` | 11 | 1 |
| H₃ | 2 | `0xffffffc1ffbde` | `(5,3,6,9,7,8,12,10)` | 10 | 0 |
| H₃ | 4 | `0xfbeffbdff7bde` | `(3,5,7,9,6,8,12,10)` | 10 | 0 |
| H₃ | 6 | `0x2cb72dde5bbde` | `(3,5,6,9,7,10,12,8)` | 10 | 0 |
| H₄ | None | `0xfffffffdfffbc` | `(3,4,6,9,7,8,10,13)` | 11 | 1 |
| H₄ | 2 | `0xffffffc1fffbc` | `(4,3,6,9,7,8,10,13)` | 10 | 0 |
| H₄ | 4 | `0xfbeffbfdf7fbc` | `(3,4,7,9,6,8,10,13)` | 10 | 0 |
| H₄ | 6 | `0x7dff7ffcfffbc` | `(3,4,6,9,7,10,8,13)` | 10 | 0 |

For reproducible exact representatives, take all positive column weights equal to one and use the following two supported rows, padded by zero exterior entries:

\[
T_1=(1,\ldots,1),\qquad
T_2=\begin{cases}
(0,0,1,2,3,3)&H_2,\\
(0,0,0,1,2,2,2)&H_3,\\
(0,0,0,0,1,1,1,1)&H_4.
\end{cases}
\]

Take the third row to be the sum of the six listed source rays for the parent, or of the five retained rays for a section. All 56 three-minors were evaluated with integer arithmetic. Their zero patterns give the masks above. Each minor is a nonnegative linear combination of the ray coefficients by the proved height-cone inequalities, so this strictly positive coefficient choice creates no accidental cancellation. The recovered Grassmann necklace reproduces exactly the same basis mask through the cyclic Gale inequalities, certifying that each mask is a positroid. The existing affine-length and exact projection-fiber functions return the displayed dimensions. No global source-cell enumeration or relabeling search was needed.

## Scope of the triangulation

The three source closures cover the dense target height fiber and have disjoint simplex interiors there. Taking their compact images and closures therefore covers the closed H region, with the intended regularized definition from the interval note. Boundary overlap, normality of noncollapsed descendant images, and recursive residue matching remain separate obligations. In particular, the explicit nine sections provide catalog roots; they are not by themselves a proof that H₂, H₃, or H₄ is a positive geometry.
