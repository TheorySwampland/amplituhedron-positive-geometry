# Verification record

The [file inventory](lean-source.json) pins the Lean source at `7089a708cecf8d0596b1189200bf0b763ac40041` and records the SHA-256 of each exported file. The import closure of `Boundary.Main` contains 63 modules in `Boundary` and three in `PaperLib`. The packet adds the library entry, both audit programs, both transcripts and the dependency and license records. The main module [Boundary.Main](../../research/recursive-boundary-lean/output/lean/Boundary/Main.lean) compiled with Lean 4.37.0-rc1 and [Mathlib 31ce06ea](https://github.com/leanprover-community/mathlib4/tree/31ce06eaadf4a200c0e1407c5f10953cf606b8f8). See [the proof map](lean-map.md) for notation, dimensions and the distinction between the two reference frames. This record was made from the existing successful incremental builds and separate import audits. No second full Lean build was run to prepare the articles.

## What the result establishes

The paper's Theorem 7.1 has two parts. The implication from the global ABL axioms to the local test $\mathcal N$ is justified on paper by restriction to open charts. The failure of this test in (37), including the matrix and genericity quantifiers below, is checked in Lean. The [printed definitions](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L1-L109) are part of the statement. For the quantifier over all children, read [the two defining clauses of `Required`](../../research/recursive-boundary-lean/output/lean/Boundary/Affine.lean#L98-L101) directly. The elaborator prints this recursion using `Nat.brecOn`. In particular, `Necessary` tests **every** invertible real target basis and **every** placement of pivot and free columns. It is rejected by a particular chart when $(k,n)=(4,10)$.

| Checked declaration in `Boundary` | Content |
| --- | --- |
| [`eventually_not_necessary` and `open_counterexample`](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L639-L646) | An open set $V\subset\mathbb R^{10\times8}$ contains the displayed sample. **Every** $Z\in V$ is positive and violates `Necessary 4 10 Z`. The statement has no premise about the sample or its neighborhood. |
| [`counterexample_in_every_open`](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L647-L650) | For every $U$ in the original matrix space, if $U$ is real Zariski open and nonempty, some $Z\in U$ is positive and violates that same test. No quotient by changes of basis is taken. |
| [`fixed_failure` and `generic_failure`](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L651-L654) | No nonempty real Zariski open set works for all its positive matrices at this size. Thus the analogous every-size statement for the affine test is false. |
| [`transfer`](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L655-L662) | Conditional on $\forall k,n\in\mathbb N$ with $1\leq k$ and $k+4\leq n$, and $\forall Z\in\mathbb R^{n\times(k+4)}$ with positive ordered maximal minors, $P(k,n,Z)\Rightarrow\mathcal N_{k,n}(Z)$, the every-size statement for the supplied family $P$ is false. Lean does not instantiate $P$ with a complete definition of ABL positive geometry. |

The following signatures from the checked source retain the implicit predicate and the entire premise. `GenericRecursion` abbreviates `EverySize Necessary`. The results about that predicate have no missing geometric hypothesis.

```lean
theorem generic_failure : ¬ GenericRecursion

theorem transfer {P : ∀ k n : ℕ, Mat n (k + 4) ℝ → Prop}
    (himp : ∀ k n, 1 ≤ k → k + 4 ≤ n →
      ∀ Z : Mat n (k + 4) ℝ, Positive Z → P k n Z → Necessary k n Z) :
    ¬ EverySize P
```

## Where the hypotheses enter

* [Source rank](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L241-L257) is the intrinsic dimension of the span of rows of a nonnegative source. The chart membership equivalence accepts arbitrary $k,n,Z,B,e,x$. Invertibility of $B$ enters the universal chart test.
* [Prime dimension and four steps](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L267-L275) use an open rational chart with rational inverse. The dimension computation needs no regularity of the real region. `FourStep.descend_four` requires both the local orthant condition and `Required 16`. It returns a chain and `Required 12` on its fourth child. [The physical orthant](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L570-L573) holds for every positive $10\times8$ external matrix after normalization.
* [Both graph neighborhoods](../../research/recursive-boundary-lean/output/lean/audit/Kernel.txt#L1077-L1098) can be fixed throughout one open external set. `OpenData` concerns a strictly opened fourth wall and valid quotient graphs. `ClosedData` concerns a different graph and a zero opening. They are both used in the [simultaneous neighborhood theorem](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L634-L638).
* [The rank equations](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L574-L580) hold on all nearby real points of the selected prime, given positivity and `OpenData` at the reference graph. [The real boundary theorem](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L581-L590) also needs the chain and opened data in a neighborhood. It puts every sufficiently near central point in the relative boundary of the actual third region.
* [`Pivot.fourth_defect`](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L591-L613) takes positivity, both neighborhood conditions and the specified chain. It rejects `Required 12` for the child and produces an open neighborhood at the reference point whose intersection with the fourth relative interior is homeomorphic to a nonempty open subset of eight-space. No assumption about normality is used.
* [`Pivot.recursion_fails`](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L614-L619) no longer takes the chain as input. In the contradiction argument, the assumed initial `Required 16` forces the chain. If a preceding requirement fails, the initial recursive test already fails. [Restriction to the leading-row chart](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L620-L633) takes this contradiction back to the original external matrix.

## Audit

[The ingredient audit](../../research/recursive-boundary-lean/output/lean/audit/Kernel.lean) produced [136 axiom queries](../../research/recursive-boundary-lean/output/lean/audit/Kernel.txt). [The result audit](../../research/recursive-boundary-lean/output/lean/audit/Result.lean) imports `Boundary.Main` and produced [49 axiom queries](../../research/recursive-boundary-lean/output/lean/audit/Result.txt). Some declarations occur in both. Every printed list is contained in `propext`, `Classical.choice` and `Quot.sound`. The result audit includes the [full statement and dependencies of the final declarations](../../research/recursive-boundary-lean/output/lean/audit/Result.txt#L639-L662). The local packet program compares the names, counts and printed axiom lists to the recorded requests. That textual check is separate from compilation.

These are successful builds and import audits. They do not constitute an independent kernel replay or a Lean Comparator comparison against a frozen positive-geometry statement. No complete Comparator declaration for Problem 6 was available at the time of this audit. The paper proves its all-positive theorem, complex incidence and nonnormality results, normalization model and Appendix A independently. The affine test includes neither the orientations nor the unique nonzero canonical forms and their residues.

## 中文核验边界

定理 7.1中式 (37) 及其 Zariski 推论已由 Lean 核验。被否定的是保留所有实点、欧氏边界、复消失理想的余维一极小素分量、实子区域和局部流形图册的仿射递归必要条件。结论覆盖样本周围全部八十个实坐标中的一个非空欧氏开集，进而在每个非空实 Zariski 开集中给出至少一个正矩阵反例。定理 1.1 的逐个正矩阵结论仍按纸面证明阅读。

第四层八维开片定理以指定分量链为前提。初始必要条件的否证由反设和双向象限定理推出这条链。向任意谓词 $P$ 转移时，必须对所有合规尺寸、每个正矩阵证明 $P$ 蕴含该必要条件。对 ABL 原定义的这一步见第 7.3 节。基础接口和主结论的公理输出分别有 136、49 项，存在重叠，所列传递公理仅有 `propext`、`Classical.choice` 和 `Quot.sound`。尚无第 6 题完整命题的 Comparator 验收。

## Independent arithmetic

The standard-library [exact check](script/certificate.py) was run separately. It recomputed all 45 ordered external minors, all 210 ordered source minors at the corner, the denominator 8 and the derivative matrix $8I_4$. The two pivot pairs are $(6144,68)$ and $(384,16)$. The normalized discriminant is $-152/42849$. The polynomials in (33) and (34) are $2^{23}t(29t-24)$ and $64(1-r^2)$, respectively. The degree bounds follow from column multilinearity and the affine dependence on $r$. The program compares five and three exact values. These calculations do not supply a geometric boundary membership argument.
