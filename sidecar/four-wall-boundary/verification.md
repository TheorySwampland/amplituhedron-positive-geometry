# Verification record

The [source inventory](lean-source.json) pins the exported Git revision, project tree and SHA-256 for each Lean source, audit and dependency record. These proofs use Lean 4.37.0-rc1 and [Mathlib 31ce06ea](https://github.com/leanprover-community/mathlib4/tree/31ce06eaadf4a200c0e1407c5f10953cf606b8f8). The [proof map](lean-map.md) identifies the coordinates, exact hypotheses and conversion between real planes and projective points. The article numbers are the same in both languages.

## Version note on the original coordinates

The fixed-coordinate result in `189b5d22dcd4cd305261289d76f7449dd66ba7bd` extends the machine-checking account in §7.4. [`Boundary.ABL.no_generic_open`](../../research/recursive-boundary-lean/output/lean/audit/Atlas6.txt#L369-L377) states the negative result directly in the matrix variables of Problem 6. Set $R(Z)=$ `Boundary.ABL.Recursive 16 grass (tree Z)`. Then the checked statement is

$$
\neg\exists\, U\subseteq\mathbb R^{10\times8}\quad
\left[
\begin{gathered}
 U\text{ real Zariski open}\ \land\ U\ne\varnothing\\
 {}\land\ \forall Z\in U,\quad
 \bigl((\forall I,\ \Delta_I(Z)>0)\Longrightarrow R(Z)\bigr)
\end{gathered}
\right].
$$

Here $I$ ranges over all strictly increasing selections of eight of the ten rows. [The image and the region clauses](../../research/recursive-boundary-lean/output/lean/audit/Atlas6.txt#L153-L226) use the entire real row-space image of rank-four nonnegative sources. The test includes nonemptiness of the region as in [ABL §2.1](https://arxiv.org/pdf/1703.04541v2#page=8), ordered Plücker coordinates, subspace interiors and closures, an unoriented Euclidean atlas and the dimension-zero point clause. The [change of basis and restriction argument](../../research/recursive-boundary-lean/output/lean/audit/Atlas6.txt#L235-L344) carries these conditions into the test of Theorem 7.2. Only the row-space image in $R(Z)$ depends on $Z$.

[`sample_fails`, `open_family` and `counterexample`](../../research/recursive-boundary-lean/output/lean/audit/Atlas6.txt#L345-L368) give the particular matrix, an ordinary open family containing it and a positive counterexample in each nonempty real Zariski open. In [`Boundary.ABL.transfer`](../../research/recursive-boundary-lean/output/lean/audit/Atlas6.txt#L378-L382), the premise for any family $G$ is $\forall Z\in\mathbb R^{10\times8}$ with positive ordered maximal minors, $G(4,10,Z)\Rightarrow R(Z)$. The conclusion is `¬ EverySize G`. `no_generic_open` itself is unconditional. Orientation and (P2) are outside $R$, and there is no complete Comparator acceptance.

## What was proved

The theorems below use the full space of eighty real matrix entries and the same rational sample $Z_0$ in (30). They do not quotient the parameter space by a change of basis. In this table, $U$ is an arbitrary **nonempty real Zariski open set** of matrices. Positive means that every ordered maximal minor is strictly positive.

| Statement in the article | Checked conclusion | Evidence |
| --- | --- | --- |
| Theorem 7.1, equation (37) | `Boundary.open_counterexample` gives an ordinary open neighborhood of $Z_0$ on which every $Z$ is positive and fails the affine condition $\mathcal N_{4,10}(Z)$. `Boundary.counterexample_in_every_open` gives one such $Z$ in each $U$. | [Result, lines 639–650](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L639-L650) |
| Theorem 7.1, genericity | `Boundary.fixed_failure` rules out a suitable $U$ at this size. `Boundary.generic_failure : ¬ Boundary.GenericRecursion` refutes the every-size assertion for the affine predicate. Neither takes an extra hypothesis. | [Result, lines 651–654](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L651-L654) |
| Theorem 7.2, ordinary and Zariski neighborhoods | `global_open_family` and `global_counterexample` give the analogous neighborhood and the counterexample in every $U$ for $\mathcal P(Z)$ on real four-planes, with **global projective Krull dimension**. | [Global, lines 318–329](../../research/recursive-boundary-lean/output/lean/audit/Global.txt#L318-L329) |
| Theorem 7.2, genericity | `global_failure : ¬ GenericPositive GlobalTest` has no external premise. This is the fixed-size generic statement for the necessary projective recursion in §7.4. | [Global, lines 330–331](../../research/recursive-boundary-lean/output/lean/audit/Global.txt#L330-L331) |
| §7.4, alternative dimension witness | `planes_failure` proves failure of the version with a dimension witness on a nonempty chart. Its statement and proof are separate from the global dimension calculation. | [Projective, lines 462–477](../../research/recursive-boundary-lean/output/lean/audit/Projective.txt#L462-L477) |
| Theorem 1.1(i), real sets near $Z_0$ | `Boundary.Pivot.open_two_patches` gives a fourth prime of dimension twelve, open patches of dimensions eight and twelve in the **same** iterated real interior, and no atlas modeled on twelve-space. The real operations are evaluated on four prescribed primes. | [Trace, definitions](../../research/recursive-boundary-lean/output/lean/audit/Trace.txt#L51-L64) and [Trace, lines 151–163](../../research/recursive-boundary-lean/output/lean/audit/Trace.txt#L151-L163) |
| Theorem 7.3, local ring and genericity | `Boundary.Normal.open_non_normal` gives failure of integral closure at the reference point of the fourth prime throughout a neighborhood. `normal_failure_near`, `normal_counterexample` and `normal_failure` reject the local normality test at this size. | [Normal, lines 133–162](../../research/recursive-boundary-lean/output/lean/audit/Normal.txt#L133-L162) |

Unqualified lowercase declarations in the projective rows are in `Boundary.Pivot.Plucker`. The global dimension calculation and the final statements appear together in [the audit of the global test](../../research/recursive-boundary-lean/output/lean/audit/Global.txt#L289-L334), first checked at revision `119de2ce015163c6a2453024085ef07abe280c13`. The later inventory includes that result. The theorem for **every** positive matrix in Theorem 1.1 has wider scope than this neighborhood.

## What must be supplied for a transfer

Let $G(k,n,Z)$ be any family of predicates. `EverySize G` requires, for every $k,n\in\mathbb N$ with $1\leq k$ and $k+4\leq n$, a nonempty real Zariski open in $\mathbb R^{n\times(k+4)}$ on which all positive matrices satisfy $G$. The [printed definitions](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L1-L109) retain the original matrix quantifiers. The [affine clauses](../../research/recursive-boundary-lean/output/lean/Boundary/Affine.lean#L98-L101) and [global clauses](../../research/recursive-boundary-lean/output/lean/audit/Global.txt#L1-L11) retain the universal quantifier over children.

In addition to the fixed-coordinate transfer above, §§7.3–7.4 use two transfers with their own sufficient hypotheses. Their signatures include the implicit family.

```lean
theorem Boundary.transfer {P : ∀ k n : ℕ, Mat n (k + 4) ℝ → Prop}
    (himp : ∀ k n, 1 ≤ k → k + 4 ≤ n →
      ∀ Z : Mat n (k + 4) ℝ, Positive Z → P k n Z → Necessary k n Z) :
    ¬ EverySize P

theorem Boundary.Pivot.Plucker.global_transfer
    {G : ∀ k n : ℕ, Mat n (k+4) ℝ → Prop}
    (hi : ∀ Z : Data, Positive Z → G 4 10 Z → GlobalTest Z) :
    ¬ EverySize G
```

* [The affine transfer](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L655-L662) requires the implication at **all admissible sizes**. `Necessary` tests **every** invertible real target basis and **every** placement of pivot and free columns. The contradiction needs only one of these charts.
* [The global transfer](../../research/recursive-boundary-lean/output/lean/audit/Global.txt#L332-L334) requires the implication on **every positive** real $10\times8$ matrix, only at $(k,n)=(4,10)$. It makes no genericity assumption on the implication. The [chart-witness transfer](../../research/recursive-boundary-lean/output/lean/audit/Projective.txt#L475-L477) has this same quantifier with `PlaneTest` in the consequent.

For ABL, the implication to these tests is explained on paper in §§1, 7.3 and 7.4. Within the projective test, [restriction to the selected chart](../../research/recursive-boundary-lean/output/lean/audit/Global.txt#L289-L317) is checked. The projective component condition and its dimension, the whole real locus, ordinary relative interiors and closures, the sign conditions and the topological atlas enter this restriction. The test does not define the complete ABL predicate.

## Where the hypotheses enter

* [Source rank](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L241-L257) is the intrinsic dimension of the span of rows of a nonnegative source. The chart membership equivalence accepts arbitrary $k,n,Z,B,e,x$. Invertibility of $B$ enters the universal chart test.
* [Prime dimension and four steps](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L267-L275) use an open rational chart with rational inverse. The dimension computation needs no regularity of the real region. `FourStep.descend_four` requires both the local orthant condition and `Required 16`. It returns a chain and `Required 12` on its fourth child. [The physical orthant](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L570-L573) holds for every positive $10\times8$ external matrix after normalization.
* [Both graph neighborhoods](../../research/recursive-boundary-lean/output/lean/audit/Kernel.txt#L1077-L1098) can be fixed throughout one open external set. `OpenData` concerns a strictly opened fourth wall and valid quotient graphs. `ClosedData` concerns a different graph and a zero opening. They are both used in the [simultaneous neighborhood theorem](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L634-L638).
* [The rank equations](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L574-L580) hold on all nearby real points of the selected prime, given positivity and `OpenData` at the reference graph. [The real boundary theorem](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L581-L590) also needs the chain and opened data in a neighborhood. It puts every sufficiently near central point in the relative boundary of the actual third region.
* [`Pivot.fourth_defect`](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L591-L613) takes positivity, both neighborhood conditions and the specified chain. It rejects `Required 12` for the child and produces an open neighborhood at the reference point whose intersection with the fourth relative interior is homeomorphic to a nonempty open subset of eight-space. No assumption about normality is used.
* [`Pivot.recursion_fails`](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L614-L619) no longer takes the chain as input. In the contradiction argument, the assumed initial `Required 16` forces the chain. If a preceding requirement fails, the initial recursive test already fails. [Restriction to the leading-row chart](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L620-L633) takes this contradiction back to the original external matrix.

## Real traces and component selection

These conclusions have different inputs.

* [`FourStep.real_traces`](../../research/recursive-boundary-lean/output/lean/audit/Trace.txt#L70-L75) requires only the orthant. For the four fixed primes, each successive induced set contains its prescribed local face and is contained in the closure of the initial region. The initial image need not have been proved closed. [`FourStep.select_four`](../../research/recursive-boundary-lean/output/lean/audit/Trace.txt#L76-L82) additionally assumes `FiniteSigns` for $S,S_1,S_2,S_3$. It selects all four successive components. Lemma 2.2 provides the semialgebraicity argument in the article.
* [`Pivot.boundary_of_trace`](../../research/recursive-boundary-lean/output/lean/audit/Trace.txt#L128-L150) uses positive $Z$, $M$ equal to its normalization by the leading block, positivity and the identity leading block for $M$, and `OpenData` for all graphs sufficiently near the first graph. The reflected points are outside the **closure** of the full image. This gives the actual third boundary membership without a `Chain` premise.
* [`Pivot.two_patches`](../../research/recursive-boundary-lean/output/lean/audit/Trace.txt#L151-L158) starts from positive $Z$, $M$ equal to its normalization and both graph neighborhood conditions. [`TwoPatches M`](../../research/recursive-boundary-lean/output/lean/audit/Trace.txt#L51-L64) is quantified over proofs of `Positive M` and `InBasis M`. The neighborhood theorem [`Pivot.open_two_patches`](../../research/recursive-boundary-lean/output/lean/audit/Trace.txt#L159-L163) supplies both facts and the two-patch assertion. Thus the two open sets are verified for the same real iteration, independently of the finite sign hypothesis for component selection.

## Independent normality argument

The test in [NormalRecursion](../../research/recursive-boundary-lean/output/lean/Boundary/NormalRecursion.lean) uses only one specified graph chart at $(4,10)$. At each stage the complex coordinate ring is localized at the kernel of evaluation at a real point. [`NormalOnReal`](../../research/recursive-boundary-lean/output/lean/audit/Normal.txt#L27-L40) requires integral closure there at **all real points of the variety**, with no membership condition in the region. At positive depth [the recursive clause](../../research/recursive-boundary-lean/output/lean/audit/Normal.txt#L1-L7) adds finite signs for that region and recursion on every child. At zero it keeps just the local condition.

* [The pencil and local ring](../../research/recursive-boundary-lean/output/lean/audit/Normal.txt#L41-L125) give a conjugation-invariant integral fraction. The denominator need only be nonzero as an element of the domain. Its value at the reference point can vanish.
* [`fourth_non_normal`](../../research/recursive-boundary-lean/output/lean/audit/Normal.txt#L126-L143) needs positive $Z$, `OpenData` at the first reference graph and `ClosedData` in a neighborhood of the second. The theorem `open_non_normal` supplies the failure at the fixed reference point for every sufficiently near external matrix. This is a statement about the prescribed prime, before a component test.
* [`normal_at_fourth`](../../research/recursive-boundary-lean/output/lean/audit/Normal.txt#L144-L153) uses the orthant and `NormalRequired 16`. Under that assumption, the four tests of finite signs select the successive components. The resulting demand for integral closure contradicts the local computation. This proof uses neither the manifold axiom nor density of the real interior. It uses the same real child operation as the other proof.
* [`normal_failure`](../../research/recursive-boundary-lean/output/lean/audit/Normal.txt#L154-L162) has no external premise. It gives `¬ GenericPositive NormalTest`. It does not replace the projective computation of Theorem 7.2. Neither recursion takes place on a normalization.

## Audit and limits

| Entry and transcript | Recorded axiom queries | Function |
| --- | ---: | --- |
| [Kernel](../../research/recursive-boundary-lean/output/lean/audit/Kernel.lean) · [output](../../research/recursive-boundary-lean/output/lean/audit/Kernel.txt) | 136 | Ingredients of the affine construction |
| [Result](../../research/recursive-boundary-lean/output/lean/audit/Result.lean) · [output](../../research/recursive-boundary-lean/output/lean/audit/Result.txt) | 49 | Affine proof and all-size quantifiers |
| [Projective](../../research/recursive-boundary-lean/output/lean/audit/Projective.lean) · [output](../../research/recursive-boundary-lean/output/lean/audit/Projective.txt) | 42 | Restriction, real points and the chart dimension witness |
| [Atlas6](../../research/recursive-boundary-lean/output/lean/audit/Atlas6.lean) · [output](../../research/recursive-boundary-lean/output/lean/audit/Atlas6.txt) | 36 | Fixed ambient coordinates, ordered minors and the full real subspace operations |
| [Global](../../research/recursive-boundary-lean/output/lean/audit/Global.lean) · [output](../../research/recursive-boundary-lean/output/lean/audit/Global.txt) | 22 | Global dimension and recursion on real planes |
| [Trace](../../research/recursive-boundary-lean/output/lean/audit/Trace.lean) · [output](../../research/recursive-boundary-lean/output/lean/audit/Trace.txt) | 13 | Direct iteration, two patches and the separate component criterion |
| [Normal](../../research/recursive-boundary-lean/output/lean/audit/Normal.lean) · [output](../../research/recursive-boundary-lean/output/lean/audit/Normal.txt) | 21 | Local algebra at the reference point and the independent A.2 test |

The seven transcripts contain 319 recorded axiom queries on 312 distinct declaration names. Every printed list of transitive axioms is contained in `propext`, `Classical.choice` and `Quot.sound`. The packet program matches requests to declarations and checks the saved lists. These are existing successful incremental builds and separate import audits. The textual checks did not run a second full build or perform an independent kernel replay.

The proofs do not formalize the choice of orientation, the unique nonzero canonical form, its poles or the recursive residues. There is **no Lean Comparator acceptance of the complete statement of Problem 6**. The all-positive result, complex incidence geometry, two-point fiber, local normalization and Appendix A have their own mathematical proofs.

## 中文核验边界

* **固定原坐标的增补。** `Boundary.ABL.no_generic_open` 直接否定由实区域递归条件给出的开集断言。外部数据只通过完整行空间像进入，射影坐标基不随数据变化。`Region` 要求区域非空、闭、有序 Plücker 子式的齐次符号描述、相对内点稠密以及欧氏图册，并保留复维数和零维点条件。所有子区域都在整个实点子空间中先取内点再取闭包。`Boundary.ABL.transfer` 对外部谓词仍要求在该尺寸的每个正矩阵上证明蕴涵。代码文件名 `Atlas6` 不代表完整题面已被 Comparator 验收。
* 七份记录共有 319 项公理查询，覆盖 312 个不同的声明名。重复查询不另算新定理。打印的传递公理均限于 `propext`、`Classical.choice`、`Quot.sound`。这些记录来自增量构建与导入核对，没有独立重放整个内核证明。
* 定理 7.1 的式 (37) 及其 Zariski 推论由仿射版核验。`Boundary.generic_failure` 否定的是仿射必要条件在题面全部尺寸和矩阵量词下的断言。
* 定理 7.2 对应 `Boundary.Pivot.Plucker.global_failure` 及其开集形式。它在 $(4,10)$ 直接使用实四平面、实际相对边界的复齐次闭包、非零射影点上的不可约分量与整体 Krull 维数。到指定坐标图的限制已经核验。含样本的反例开集允许全部八十个实矩阵条目同时变化。逐个正矩阵的结论仍读定理 1.1 的纸面证明。
* 四个指定素理想的实区域可直接按式 (2) 计算。在同一个第四层内点集中，八维与十二维开片均已核验。另行认定四个素理想为逐层边界分量时，`FourStep.select_four` 要求象限及四个母区域的有限符号描述。否定起始递归的反证从递归假设获得各层条件。
* 定理 7.3 在同一尺寸用独立的 `Boundary.Normal.normal_failure` 否定通常正规性的一项必要条件。它在样本邻域内先证明指定素理想的参考实点处复代数局部环不整闭，再由正规性递归反设取得分量选择所需的有限符号描述。这条证明不借用流形结构和内点稠密性。
* 转移到任意外部谓词时，仿射版要求对全部合规尺寸和正矩阵证明蕴涵。整体射影版只要求在 $(4,10)$ 处对每个正矩阵证明它蕴含 `GlobalTest`。对 ABL 原定义的比较见正文。定向、(P2) 及完整题面均没有借此获得 Comparator 验收。

## Independent arithmetic

The standard-library [exact check](script/certificate.py) was run separately. It recovers the eigenvalues $3/4,2/3$ in §6.1 and the binary form $(d^2+e^2)/2$ with discriminant $-1$ in §6.3. It recomputed all 45 ordered external minors, all 210 ordered source minors at the corner, the denominator 8 and the derivative matrix $8I_4$. The two pivot pairs are $(6144,68)$ and $(384,16)$. The normalized discriminant is $-152/42849$. The polynomials in (33) and (34) are $2^{23}t(29t-24)$ and $64(1-r^2)$, respectively. The degree bounds follow from column multilinearity and the affine dependence on $r$. The program compares five and three exact values. These calculations do not supply a geometric boundary membership argument.
