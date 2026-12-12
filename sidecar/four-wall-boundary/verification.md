# Verification record

## Checked scope

The source inventory [lean-source.json](lean-source.json) selects commit `2aba786d1bf9060cb0981b85bd85493f96f9917d`. This is a checkpoint dated 12 December 2026, 04:22 UTC. The accompanying [source map](lean-map.md) includes work beyond the compiled modules. Availability of source by itself is not evidence of compilation.

The successful builds cover 43 local `Boundary` modules and three adapted `PaperLib` modules. They establish the abstract four-step descent below, sign and coordinate results, the two local projected frame inversions, the rank obstruction on the negative-discriminant chart and the chart dimension contradiction. The signed bracket tests work for arbitrary positive data of the fixed size. The two reference neighborhoods involve particular projected rows and frames.

* `Window.dim_exact` takes a finite index type, a window with a rational chart and rational inverse, an open subset of its source, a base in that subset and a finite set $J$ of fixed indices. The complex prime of the image slice has coheight $\#\iota-\#J$.
* `FourStep.descend_four` takes an arbitrary such window on the sixteen coordinates, the actual region $S$, a two-sided orthant test at every nonnegative point of the window, and the initial `Required 16`. It concludes the prescribed chain and `Required 12` for its fourth child. It does not assume or prove that every positive matrix supplies such a window.
* `bothData_rectangle` gives an open set of positive $10\times8$ matrices containing $Z_0$ and two open sets of graph coordinates, one containing the open-frame graph and one containing the closed-frame graph. For every matrix in the first set, `OpenData` holds on the whole first graph neighborhood and `ClosedData` on the whole second one. This retains the common external neighborhood before taking any real Zariski open set.
* `Transversal.eq_zero_of_minors` has implicit real $2\times2$ blocks $A,B$ and a vector $x$ of length four. Its two hypotheses are a strictly negative binary discriminant and the vanishing of **all** three-minors of the specified four-equation system. Its conclusion is $x=0$.
* `chart_patch_12_8` takes a topological space, a subset with an atlas modeled on twelve real coordinates, a point of that subset, a continuous map on the ambient space to eight real coordinates, and an open neighborhood of the point on whose intersection with the subset the map is injective. Its conclusion is falsehood. This is a conditional dimension obstruction.

The first printed inventory listed only `propext`, `Classical.choice` and `Quot.sound` among 103 axiom queries. That command returned an error for an unsupported formatting option, so it is not counted as a successful audit. The corrected [ingredient audit](../../research/recursive-boundary-lean/output/lean/audit/Kernel.lean) includes further checks. The [result audit](../../research/recursive-boundary-lean/output/lean/audit/Result.lean) is a separate entry point.

## Outstanding in this checkpoint

The concrete image orthant, the two-sided parent reachability for the selected prime, the projection rank equations on the actual fourth component, and the final specialization to external matrices are not certified here. In particular this record does not certify `Boundary.Main`, `generic_failure` or `transfer`. The all-positive Gram proof, projective comparison, normality, the local normalization and Appendix A are paper arguments. Orientation, canonical forms and residues are not defined by the tested affine predicate. No complete Atlas #6 Comparator declaration or acceptance is claimed.

## 中文范围

截至上述版本，已通过的通用定理在任意有理双向窗口上计算坐标截片的复维数。在十六维窗口满足双向象限条件，且起点满足递归必要条件的前提下，它强制产生四个指定的实际边界分量与实子区域，并推出第四层也须满足十二维的必要条件。另有同一个八十维外部数据邻域和两个不同的八维图邻域，其上分别成立开口族与闭口族的数据条件。应用到振幅体还须验证具体坐标图、中心极限的实边界归属及第四层全体实点的秩约束。现有子定理和草稿不能代替整条否证链。首轮公理查询有排版选项错误，故排除在成功审计之外。复几何结论、附录加强、定向与留数都不计入这个核验范围。

## Independent arithmetic

The standard-library [exact check](script/certificate.py) was run separately. It recomputed all 45 ordered external minors, all 210 ordered source minors at the corner, the denominator 8 and the derivative matrix $8I_4$. The two pivot pairs are $(6144,68)$ and $(384,16)$. The normalized discriminant is $-152/42849$. The polynomials in (33) and (34) are $2^{23}t(29t-24)$ and $64(1-r^2)$, respectively. The degree bounds follow from column multilinearity and the affine dependence on $r$. The program compares five and three exact values. These calculations do not supply a geometric boundary membership argument.
