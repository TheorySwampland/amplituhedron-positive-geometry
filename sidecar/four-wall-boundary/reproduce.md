# Reproducing the four-wall example

Read the [English article](output/pdf/paper-en.pdf) or the [Chinese article](output/pdf/paper-zh.pdf). The [English explanation](output/pdf/significance-en.pdf) and [Chinese explanation](output/pdf/significance-zh.pdf) each stand alone. The [proof map](lean-map.md), [verification record](verification.md) and [comparison with prior work](prior-art.md) separate the mathematics from the scope of the code.

## Exact arithmetic

The script uses Python 3.10 or newer and only the standard library. No network or Lean installation is needed. From the directory containing this file, with a compatible interpreter already available to uv, run

```sh
uv run --no-project --offline python -B script/certificate.py
```

The expected normalized discriminant is $-152/42849$. The program also checks (33) and (34) by exact interpolation with proved degree bounds. This checks the rational example, including the convention that the six frame columns are fixed while solving the closed-wall quadratic. It is independent of the argument for arbitrary positive data.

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

Use the [Lean project](../../research/recursive-boundary-lean/output/lean/) at the revision in [lean-source.json](lean-source.json). In a standalone copy the project directory is `lean/`. The main checked target is `Boundary.Main`. Its mathematical scope and the auxiliary audit are recorded in [verification.md](verification.md). Start with the pinned [toolchain](../../research/recursive-boundary-lean/output/lean/lean-toolchain), [Lake configuration](../../research/recursive-boundary-lean/output/lean/lakefile.toml) and [dependency manifest](../../research/recursive-boundary-lean/output/lean/lake-manifest.json). The Mathlib revision is `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`. Retain the manifest and omit any path overrides from another machine.

On an independent machine with Git, elan and network access, use the following commands **inside the copied Lean project**. These are restoration instructions. The writing and review of this article used existing build records and did not perform a second full Lean build.

```sh
export LEAN_NUM_THREADS=1
elan toolchain install "$(cat lean-toolchain)"
lake exe cache get
lake build Boundary.Main
lake env lean audit/Result.lean
```

The last command should exit successfully. Compare its output to [the result transcript](../../research/recursive-boundary-lean/output/lean/audit/Result.txt). Inspect the printed definitions of `Necessary` and `EverySize`, the neighborhood and real Zariski quantifiers, the type of `Boundary.generic_failure` and the premise of `Boundary.transfer`. Check the printed axiom lists for the individual declarations.

The ingredient audit can be run in the same checkout. The command below collects its explicit imports into one incremental build. The transcript is [Kernel.txt](../../research/recursive-boundary-lean/output/lean/audit/Kernel.txt).

```sh
awk '$1 == "import" { print $2 }' audit/Kernel.lean | xargs lake build
lake env lean audit/Kernel.lean
```

Both audits read elaborated types and print transitive axiom dependencies. There is no full Atlas Comparator test in this distribution. To check the bytes of a fresh standalone packet before any builds, run `shasum -a 256 -c SHA256SUMS` in its top directory, or use an equivalent SHA-256 checker.

## Source provenance

OpenAI's finite Cauchy–Binet argument and adaptations from Google DeepMind's PaperLib are identified in the [comparison](prior-art.md). Preserve [the sphere adaptation record](../../research/recursive-boundary-lean/output/lean/PaperLib/Topology/BorsukUlam/ORIGIN), the adjacent license files and the notices in the sources. The transitive dependency commits are in the pinned Lake manifest. No license for newly written material is inferred from the licenses of its dependencies.

## 中文复现说明

在本目录运行上面的有理数核查和双语核对命令。四个 TeX 入口分别对应中英文全文与中英文重要性说明，共用文献表和排版设置。本机按既有 latexmk 设置读取首行引擎标记。其他机器可以显式选 XeLaTeX。独立副本中的 `lean/` 只需锁定的工具链、清单及所列源码与许可，不应包含原机器的缓存、路径覆盖或构建产物。

独立副本可先在根目录用 `shasum -a 256 -c SHA256SUMS` 核对文件，再进入 `lean/` 按上面的顺序构建 `Boundary.Main`，分别用 `lake env lean audit/Result.lean` 与 `lake env lean audit/Kernel.lean` 核对两份记录。后者的导入目标可在同一工作树增量构建。

先读[核验记录](verification.md)，再核对[定理映射](lean-map.md)中的隐式参数、正性、非退化性、相对内点和邻域量词。构建一个模块、打印某条定理的公理和用独立的 Comparator 核对完整题面是不同操作。文稿的全正矩阵范围、正规化结论和奇异除子加强须按各自的纸面证明阅读。
