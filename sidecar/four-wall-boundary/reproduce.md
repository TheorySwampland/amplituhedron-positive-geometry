# Reproducing the four-wall example

Read the [English article](output/pdf/paper-en.pdf) or the [Chinese article](output/pdf/paper-zh.pdf). The [English explanation](output/pdf/significance-en.pdf) and [Chinese explanation](output/pdf/significance-zh.pdf) each stand alone. The [proof map](lean-map.md), [module index](lean-index.md), [verification record](verification.md) and [comparison with prior work](prior-art.md) separate the mathematics from the scope of the code.

## Exact arithmetic

The script uses Python 3.10 or newer and only the standard library. No network or Lean installation is needed. From the directory containing this file, with a compatible interpreter already available to uv, run

```sh
uv run --no-project --offline python -B script/certificate.py
```

The two pencils in §6 give eigenvalues $3/4,2/3$ and a binary form with discriminant $-1$, respectively. In §7 the expected normalized discriminant is $-152/42849$. The program also checks (33) and (34) by exact interpolation with proved degree bounds. This checks the rational example, including the convention that the six frame columns are fixed while solving the closed-wall quadratic. It is independent of the argument for arbitrary positive data.

## TeX

The four entry points use XeLaTeX. They share [format.tex](format.tex) and [reference.tex](reference.tex). Keep all subsidiary TeX files beside them. Use a TeX Live installation with XeTeX, CTeX, Fandol, TeX Gyre Pagella and its math font, TeX Gyre Heros, Latin Modern, AMS packages, unicode-math, microtype, geometry, titlesec, enumitem, booktabs, fancyhdr, etoolbox, needspace, bookmark and hyperref. The local theorem style is optional. Standard amsthm environments are provided as a fallback.

On a machine whose latexmk reads the leading engine comment and writes to `.aux`, a single entry builds with `latexmk paper-en.tex`. In a clean standalone environment with no such defaults, the following explicit equivalents write to the same relative output directory. Run one entry at a time.

```sh
latexmk -xelatex -outdir=.aux -interaction=nonstopmode -halt-on-error paper-en.tex
latexmk -xelatex -outdir=.aux -interaction=nonstopmode -halt-on-error paper-zh.tex
latexmk -xelatex -outdir=.aux -interaction=nonstopmode -halt-on-error significance-en.tex
latexmk -xelatex -outdir=.aux -interaction=nonstopmode -halt-on-error significance-zh.tex
```

The [review script](script/review.py) compares equation blocks, labels, citations and cross-references across languages. After compilation it checks final log files, font embedding, link sets, extractable text, metadata and page extents using Poppler commands `pdftotext`, `pdffonts` and `pdfinfo`. The optional `--stage` copies the checked PDFs to `output/pdf` and records the input hashes with each PDF in [the review inventory](output/review.json). Omit the switch for a read-only review.

```sh
uv run --no-project --offline python -B script/review.py --source-only
uv run --no-project --offline python -B script/review.py
```

Compiler versions, timestamps, fonts and citation link wrapping can change PDF bytes. The mathematical source and Lean file inventory are the stable comparison objects. Exclude `.aux`, SyncTeX, local overrides, logs and temporary renderings from distribution.

## Lean

Use the [Lean project](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/tree/main/research/recursive-boundary-lean/output/lean) at the revision in [lean-source.json](lean-source.json). In a standalone copy the project directory is `lean/`. The targets are `Boundary.Main` for the affine part of Theorem 7.1, `Boundary.Global` for the projective Theorem 7.2, `Boundary.NormalRecursion` for Theorem 7.3 and `Boundary.Atlas6` for the additional region test in the original coordinates. The [verification record](verification.md) lists the other targets and their precise scope. Start with the pinned [toolchain](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/lean-toolchain), [Lake configuration](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/lakefile.toml) and [dependency manifest](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/lake-manifest.json). The Mathlib revision is `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`. Retain the manifest and omit any path overrides from another machine.

On an independent machine with Git, elan and network access, use the following commands **inside the copied Lean project**. These are restoration instructions. The writing and review of this article used existing build records and did not perform a second full Lean build.

```sh
export LEAN_NUM_THREADS=1
elan toolchain install "$(cat lean-toolchain)"
lake exe cache get
lake build Boundary.Atlas6 Boundary.Main Boundary.NormalRecursion
lake env lean audit/Atlas6.lean
lake env lean audit/Global.lean
lake env lean audit/Result.lean
lake env lean audit/Normal.lean
```

Each command must exit successfully. The [original-coordinate audit](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/audit/Atlas6.txt) includes the definition of the tree image and the printed type of `Boundary.ABL.no_generic_open`. Its build already imports `Boundary.Global`. In the [global transcript](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/audit/Global.txt#L289-L334) check the dimension of the Grassmannian, `Restriction.descend`, the chart restriction, the ordinary open neighborhood, `global_counterexample`, `global_failure` and the premise of `global_transfer`. In the [affine transcript](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/audit/Result.txt#L639-L662) compare this premise to `Boundary.transfer`. The two implications have different quantifiers and consequents. For the [normality audit](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/audit/Normal.txt#L126-L162), distinguish the local ring statement for the fixed prime from the failure of the recursion that would impose normality there.

To reproduce the whole set of included audits in the **same checkout**, collect their direct imports into one incremental build and run the audit programs. The following loop deliberately avoids building the entire dependency library. It also avoids overwriting any saved transcript.

```sh
awk '$1 == "import" { print $2 }' audit/*.lean | sort -u | xargs lake build
for src in audit/*.lean
do
  lake env lean "$src" || exit 1
done
```

Compare each output with the adjacent `.txt` file. Start with the printed definitions, then read the types and the transitive axiom lists. A successful audit of an abstract lemma does not check that its premises hold in a geometric example. There is no full Atlas Comparator test in this distribution.

For a freshly assembled standalone packet use `shasum -a 256 -c SHA256SUMS` in its top directory before any builds, or use an equivalent SHA-256 checker.

## Source provenance

OpenAI's finite Cauchy–Binet argument, adaptations from Google DeepMind's PaperLib and the Tau Ceti point-set equivalence are identified in the [comparison](prior-art.md). Preserve [the sphere adaptation record](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/PaperLib/Topology/BorsukUlam/ORIGIN), the [Tau Ceti license](https://github.com/TheorySwampland/amplituhedron-positive-geometry--lean/blob/main/research/recursive-boundary-lean/output/lean/license/TauCeti-LICENSE), all other license files and the modification notices in the sources. The transitive dependency commits are in the pinned Lake manifest. No license for newly written material is inferred from the licenses of its dependencies.

## 中文复现说明

在本目录运行上面的有理数核查和双语核对命令。四个 TeX 入口分别对应中英文全文与中英文重要性说明，共用文献表和排版设置。本机按既有 latexmk 设置读取首行引擎标记。其他机器可以显式选 XeLaTeX。独立副本中的 `lean/` 只需锁定的工具链、清单及所列源码与许可，不应包含原机器的缓存、路径覆盖或构建产物。

独立副本可先在根目录用 `shasum -a 256 -c SHA256SUMS` 核对文件，再进入 `lean/`。在同一个工作树内增量构建 `Boundary.Atlas6`、`Boundary.Main` 和 `Boundary.NormalRecursion`，核对 `audit/Atlas6.lean`、`audit/Global.lean`、`audit/Result.lean` 与 `audit/Normal.lean` 的输出。按上文循环可核对全部审计程序，结果与同名 `.txt` 逐项比对。整体射影版仅对尺寸 $(4,10)$ 要求外部蕴涵，仿射版则对全部合规尺寸要求蕴涵。

先读[核验记录](verification.md)，再核对[定理映射](lean-map.md)中的隐式参数、正性、非退化性、相对内点和邻域量词。构建一个模块、打印某条定理的公理和用独立的 Comparator 核对完整题面是不同操作。文稿的全正矩阵范围、正规化结论和奇异除子加强须按各自的纸面证明阅读。
