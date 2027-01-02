# 四道边界与树级振幅体

## 审阅入口

| 文稿 | 中文 | English |
| --- | --- | --- |
| 研究论文 | [全文 PDF](output/pdf/paper-zh.pdf) · [TeX](paper-zh.tex) | [Article PDF](output/pdf/paper-en.pdf) · [TeX](paper-en.tex) |
| 独立说明 | [成果意义 PDF](output/pdf/significance-zh.pdf) · [TeX](significance-zh.tex) | [Significance PDF](output/pdf/significance-en.pdf) · [TeX](significance-en.tex) |

按 ABL v2 第 2.1 节和附录 A 的实点递归，$(k,n)=(4,10)$ 时每个正外部矩阵都给出反例。正文的定理 1.1 分两条证明。第 2、3 节共用同一条逐层边界链。第 4、5 节的八维相对开片排除十二维流形结构。第 6 节用两点纤维独立排除通常正规性，刻画正规化丢失的实点，并给出一个整分式证书。第 7 节可独立复核两个标架、外部开集、射影限制和独立的局部环递归检验。附录继续取集合边界，直到一个八维除子完全落在九维母簇的奇异集。

[形式化映射](lean-map.md) · [模块索引](lean-index.md) · [核验范围](verification.md) · [复现说明](reproduce.md) · [公开工作对照](prior-art.md) · [Lean 源码指纹](lean-source.json)

**核验边界。** 定理 7.1 的式 (37) 见 `Boundary.open_counterexample`，全尺寸仿射必要断言的否定见 `Boundary.generic_failure`。定理 7.2 见 [Global 的原始输出](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/audit/Global.txt#L289-L334)，在实四平面上递归，用复射影点的整体 Krull 维数判定余维。`global_failure` 无外部前提，`global_transfer` 要求未来的完整谓词在 $(4,10)$ 的每个正矩阵上蕴含这一检验。仿射版的 `Boundary.transfer` 则要求所有合规尺寸上的蕴涵。

[直接开片证明](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/audit/Trace.txt#L151-L163)在同一个第四层内点集上给出八维和十二维开片。此处无需假定递归成功。对四个指定素理想逐层核验分量身份时，仍要区分反证中的假设与单独选择定理的有限符号前提。Lean 的外部范围是有理样本在全部八十个实坐标中的一个开集。每个非空实 Zariski 开集都与之相交。定理 1.1 在每个正矩阵上的结论由论文给出。第 6 题的定向与 (P2) 尚未完整形式化，完整题面没有 Comparator 验收。尚无独立的人类同行审稿结论。

定理 7.3 见[独立正规性审计](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/audit/Normal.txt#L126-L162)。`Boundary.Normal.open_non_normal` 在样本邻域内直接证明指定第四个素理想在参考点处的复代数局部环不整闭。`Boundary.Normal.normal_failure` 进一步排除保留全部实点处局部整闭性、有限符号性质和相同实子区域递归的泛型断言。它不要求实内点图册或内点稠密性。

**固定原坐标的增补。** 第 7.4 节使用前八行给出的基。[核验说明](verification.md) 以 `189b5d2` 为源码锁版，另列原坐标版本 [`Boundary.ABL.no_generic_open`](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/audit/Atlas6.txt#L345-L382)。它显式要求所有有序最大子式的正性，在整个实点子空间内取内点和闭包，并以固定基和原始行空间像陈述失败。`Boundary.ABL.transfer` 仍需逐个正矩阵的蕴涵。定向、典范形式和留数均未借此形式化。

## 稿源与增量

本节给出私有工作区内的恢复坐标，不进入审阅 PDF 或独立分发包。

* 主源为 `research-atlas-cache` 的 `problem/0006-tree-amplituhedron-positive-geometry/attempt/20261211-boundary-projection/` 下 `6e83ecdb93e0e2034344cb4a3a36c9bb72096a47` 的 `output/four-wall.tex` 及 `9004dfc00d6c69adc15428390cb2fd32b378321c` 的 `review.md`、`source.md`。全正矩阵的符号论证、第四层关联簇与两点纤维已有其稿源。附录取自同一尝试的 `work/divisor.md`，将其前三步合并为一个三参数象限。未将另带前提的折叠与九形式留数草稿纳入结论。
* [独立复核](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/archive/lean/review/amplituhedron-update.md) 给出整数数据、两个标架、商图与秩方程等线索。参考快照的 SHA-256 为 `ec7bc7dfddc66b36e971fb21e45fb189f64a9c3bd914bb3baa95e340be8da64c`。
* `amplituhedron-positive-geometry--lean` 中 [Lean 单元](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/ENTRY.md) 的[几何对应](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/work/Correspondence.md)、[射影对应](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/work/Projective.md)、[局部环对应](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/work/Normal.md)、[进度](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/work/STATE.md)及实际源码用于核对量词。本文采用其行参数有理逆、开口恒等式、显式核心极限、反射、两帧反解和球面维数障碍。文中进一步将固定第四比值的反解用于任意正数据，给出两支相交的局部解析模型。第 6.3 节沿独立整闭性检验的思路，取实矩阵 $J$ 构造判别式为负一的二次型，并用显式复曲线验证分母为非零芽。机器核验另列。
* 两稿在同一坐标图上解释开、闭两组数据为何能配合。精确核算还原两点纤维的特征值、局部环例子的二次型、两张图的主元、负判别式与两个低次多项式。代码复用自何处、哪些工作仅作比较，均记录在[公开工作对照](prior-art.md)与[源码清单](lean-source.json)。
* 已经独立核查几何、公式、行文和双语一致性。终校以 [review.py](script/review.py) 比对两稿的公式、引用和书目键，检查最终日志、字体、元数据、链接和文字边界，再抽看首页、公式密集页、短页与参考文献。

## 本地恢复

在本目录执行。若 TeX 输入有更新，先按本机配置重新编译受影响的入口，再执行 `uv run --no-project --offline python -B script/review.py --stage`。它在检查全部四份日志和 PDF 后，更新 [PDF 与输入指纹](output/review.json)。组包时再次比对指纹，拒绝混用不同版本的输入和 PDF。以下指令只读 Git 对象，最后一项在本目录忽略的 `tmp/` 下创建新的本地审阅副本和带摘要前缀的 ZIP，不切换工作树、不导出 Git 历史、不上传。

```sh
uv run --no-project --offline python -B script/certificate.py
uv run --no-project --offline python -B script/review.py --source-only
uv run --no-project --offline python -B script/packet.py
uv run --no-project --offline python -B script/packet.py --assemble
```

独立副本使用原始锁版的 Lean 源码、依赖清单、许可、审计入口和上游修改声明，重写说明文档内相对链接以便在独立仓库中导航。清单中的文件全部按 SHA-256 核对。ZIP 中的每个文件都和独立副本逐字节比对，命令会输出压缩包路径和完整摘要。仓内源码相对链接跟随工作树。复核锁版时，以独立副本中按清单提取的文件为准。请将副本视为本地送审材料。论文与 PDF 元数据匿名，代码保留第三方归属与原修改声明。没有替新稿或新代码指定公开许可证。

编译和提交时保持本端材料与并行 Lean 工作分离。若 Lean 版本向前推进，先检查新提交及核验证据，按结果同步两种语言的范围说明和映射，再用 `script/packet.py --pin <commit>` 更新清单及逐文件导入索引。直接或间接输入有变化的 TeX 入口需要重新生成。不要将其它单元的工作树草稿混入已锁定的版本。
