# 四道边界与树级振幅体

## 审阅入口

| 文稿 | 中文 | English |
| --- | --- | --- |
| 研究论文 | [全文 PDF](output/pdf/paper-zh.pdf) · [TeX](paper-zh.tex) | [Article PDF](output/pdf/paper-en.pdf) · [TeX](paper-en.tex) |
| 独立说明 | [成果意义 PDF](output/pdf/significance-zh.pdf) · [TeX](significance-zh.tex) | [Significance PDF](output/pdf/significance-en.pdf) · [TeX](significance-en.tex) |

按 ABL v2 第 2.1 节和附录 A 的实点递归，$(k,n)=(4,10)$ 时每个正外部矩阵都给出反例。正文的定理 1.1 分两条证明。第 2、3 节共用同一条逐层边界链。第 4、5 节的八维相对开片排除十二维流形结构。第 6 节用另一条两点纤维排除通常正规性，并刻画正规化丢失的实点。第 7 节可独立复核两个标架和外部开集。附录继续取集合边界，直到一个八维除子完全落在九维母簇的奇异集。

[形式化映射](lean-map.md) · [核验范围](verification.md) · [复现说明](reproduce.md) · [公开工作对照](prior-art.md) · [Lean 源码指纹](lean-source.json)

**核验边界。** 定理 7.1 的式 (37) 见 `Boundary.open_counterexample`。它在全部八十个实坐标中的一个开集上排除了仿射必要条件。`Boundary.generic_failure` 由此否定该条件的全尺寸一般性断言。若要改成任意外部谓词，须满足 `Boundary.transfer` 的全尺寸、逐个正矩阵蕴涵前提。纸面定理 1.1 的范围更广。第 6 题完整命题尚无 Comparator 验收，亦无独立的人类同行审稿结论。

## 稿源与增量

本节给出私有工作区内的恢复坐标，不进入审阅 PDF 或独立分发包。

* 主源为 `research-atlas-cache` 的 `problem/0006-tree-amplituhedron-positive-geometry/attempt/20261211-boundary-projection/` 下 `6e83ecdb93e0e2034344cb4a3a36c9bb72096a47` 的 `output/four-wall.tex` 及 `9004dfc00d6c69adc15428390cb2fd32b378321c` 的 `review.md`、`source.md`。全正矩阵的符号论证、第四层关联簇与两点纤维已有其稿源。附录取自同一尝试的 `work/divisor.md`，将其前三步合并为一个三参数象限。未将另带前提的折叠与九形式留数草稿纳入结论。
* [独立复核](../../../../research-discussion/zoo/lean/review/amplituhedron-update.md) 给出整数数据、两个标架、商图与秩方程等线索。参考快照的 SHA-256 为 `ec7bc7dfddc66b36e971fb21e45fb189f64a9c3bd914bb3baa95e340be8da64c`。
* 同仓 [Lean 单元](../../research/recursive-boundary-lean/ENTRY.md) 的[几何对应](../../research/recursive-boundary-lean/work/Correspondence.md)、[进度](../../research/recursive-boundary-lean/work/STATE.md)及实际源码用于核对量词。本文采用其行参数有理逆、开口恒等式、显式核心极限、反射、两帧反解和球面维数障碍。文中进一步将固定第四比值的反解用于任意正数据，给出两支相交的局部解析模型。机器核验另列。
* 两稿在同一坐标图上解释开、闭两组数据为何能配合。精确核算还原两张图的主元、负判别式与两个低次多项式。代码复用自何处、哪些工作仅作比较，均记录在[公开工作对照](prior-art.md)与[源码清单](lean-source.json)。
* 已经独立核查几何、公式、行文和双语一致性。终校以 [review.py](script/review.py) 比对两稿的公式、引用和书目键，检查最终日志、字体、元数据、链接和文字边界，再抽看首页、公式密集页、短页与参考文献。

## 本地恢复

在本目录执行。若 TeX 输入有更新，先按本机配置重新编译受影响的入口，再执行 `uv run --no-project --offline python -B script/review.py --stage`。它在检查全部四份日志和 PDF 后，更新 [PDF 与输入指纹](output/review.json)。组包时再次比对指纹，拒绝混用不同版本的输入和 PDF。以下指令只读 Git 对象，最后一项在本目录忽略的 `tmp/` 下创建新的本地审阅副本，不切换工作树、不导出 Git 历史、不上传。

```sh
uv run --no-project --offline python -B script/certificate.py
uv run --no-project --offline python -B script/review.py --source-only
uv run --no-project --offline python -B script/packet.py
uv run --no-project --offline python -B script/packet.py --assemble
```

独立副本使用原始锁版的 Lean 源码、依赖清单、许可、审计入口和上游修改声明，重写说明文档内相对链接以便在独立仓库中导航。清单中的文件全部按 SHA-256 核对。请将副本视为本地送审材料。论文与 PDF 元数据匿名，代码保留第三方归属与原修改声明。没有替新稿或新代码指定公开许可证。

编译和提交时保持本端材料与并行 Lean 工作分离。若 Lean 版本向前推进，先检查新提交及核验证据，按结果同步两种语言的范围说明和映射，再用 `script/packet.py --pin <commit>` 更新清单。直接或间接输入有变化的 TeX 入口需要重新生成。不要将其它单元的工作树草稿混入已锁定的版本。
