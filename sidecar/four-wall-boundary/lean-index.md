# Lean module index

The [proof map](lean-map.md) explains hypotheses and the [verification record](verification.md) identifies conclusions. The [inventory](lean-source.json) fixes the file bytes. Each row below links to one included local source.

The right column lists audit programs that import the module directly or indirectly. It does not count a theorem as used merely because the module was imported. The entry module is listed separately from the audit programs.

右栏记录哪些审计入口直接或间接导入了该模块。某个模块出现在导入链中，不能据此断言其中全部定理都用于主结论。请对照[定理映射](lean-map.md)和[核验记录](verification.md)阅读。

## Audit entry

| Program | Printed types and axioms | Local modules imported |
| --- | --- | ---: |
| [Global](../../research/recursive-boundary-lean/output/lean/audit/Global.lean) | [Global.txt](../../research/recursive-boundary-lean/output/lean/audit/Global.txt) | 78 |
| [Kernel](../../research/recursive-boundary-lean/output/lean/audit/Kernel.lean) | [Kernel.txt](../../research/recursive-boundary-lean/output/lean/audit/Kernel.txt) | 49 |
| [Normal](../../research/recursive-boundary-lean/output/lean/audit/Normal.lean) | [Normal.txt](../../research/recursive-boundary-lean/output/lean/audit/Normal.txt) | 75 |
| [Projective](../../research/recursive-boundary-lean/output/lean/audit/Projective.lean) | [Projective.txt](../../research/recursive-boundary-lean/output/lean/audit/Projective.txt) | 77 |
| [Result](../../research/recursive-boundary-lean/output/lean/audit/Result.lean) | [Result.txt](../../research/recursive-boundary-lean/output/lean/audit/Result.txt) | 66 |
| [Trace](../../research/recursive-boundary-lean/output/lean/audit/Trace.lean) | [Trace.txt](../../research/recursive-boundary-lean/output/lean/audit/Trace.txt) | 69 |

## Boundary

| Source | Subject | Imported by |
| --- | --- | --- |
| [Boundary](../../research/recursive-boundary-lean/output/lean/Boundary.lean) | Library entry importing Boundary.Main | Library entry |
| [ActualTrace](../../research/recursive-boundary-lean/output/lean/Boundary/ActualTrace.lean) | Two open patches in one and the same iterated real trace | Trace |
| [Adjacent](../../research/recursive-boundary-lean/output/lean/Boundary/Adjacent.lean) | Signed additions between neighboring columns | Global, Kernel, Normal, Projective, Result, Trace |
| [Affine](../../research/recursive-boundary-lean/output/lean/Boundary/Affine.lean) | ABL Appendix A.1 in an affine chart | Global, Kernel, Normal, Projective, Result, Trace |
| [AtlasChart](../../research/recursive-boundary-lean/output/lean/Boundary/AtlasChart.lean) | Leading-row basis and the complete chart image | Global, Normal, Projective, Result |
| [Basic](../../research/recursive-boundary-lean/output/lean/Boundary/Basic.lean) | Positive matrices, nonnegative sources and the sample | Global, Kernel, Normal, Projective, Result, Trace |
| [Basis](../../research/recursive-boundary-lean/output/lean/Boundary/Basis.lean) | The graph chart with pivot columns 1, 2, 7, 8 | Global, Kernel, Normal, Projective, Result, Trace |
| [Bichart](../../research/recursive-boundary-lean/output/lean/Boundary/Bichart.lean) | Rational coordinates on inverse open domains | Global, Kernel, Normal, Projective, Result, Trace |
| [Bracket](../../research/recursive-boundary-lean/output/lean/Boundary/Bracket.lean) | Bracket expansion and sign constraints | Global, Kernel, Normal, Projective, Result, Trace |
| [CauchyBinet](../../research/recursive-boundary-lean/output/lean/Boundary/CauchyBinet.lean) | Finite Cauchy–Binet identities adapted from OpenAI | Global, Kernel, Normal, Projective, Result, Trace |
| [CenterChart](../../research/recursive-boundary-lean/output/lean/Boundary/CenterChart.lean) | Passage of the two frame limits to the same sixteen-coordinate chart | Global, Normal, Projective, Result, Trace |
| [Central](../../research/recursive-boundary-lean/output/lean/Boundary/Central.lean) | Central coordinates, continuation and the open data | Global, Kernel, Normal, Projective, Result, Trace |
| [Chart](../../research/recursive-boundary-lean/output/lean/Boundary/Chart.lean) | Sixteen real coordinates in the pivot chart | Global, Kernel, Normal, Projective, Result, Trace |
| [ChartData](../../research/recursive-boundary-lean/output/lean/Boundary/ChartData.lean) | The two graph conditions at the reference point | Global, Normal, Projective, Result, Trace |
| [ClosedData](../../research/recursive-boundary-lean/output/lean/Boundary/ClosedData.lean) | One external open set for the two different plane patches | Global, Kernel, Normal, Projective, Result, Trace |
| [ClosedLeaf](../../research/recursive-boundary-lean/output/lean/Boundary/ClosedLeaf.lean) | An open image with the fourth opening closed | Global, Kernel, Normal, Projective, Result, Trace |
| [ComponentTest](../../research/recursive-boundary-lean/output/lean/Boundary/ComponentTest.lean) | Direct formulation with Mathlib's irreducible components | Global, Projective |
| [Cone](../../research/recursive-boundary-lean/output/lean/Boundary/Cone.lean) | Irreducible projective sets and changes of pivot | Global |
| [ConeDimension](../../research/recursive-boundary-lean/output/lean/Boundary/ConeDimension.lean) | Projective dimension by chains of irreducible closed sets | Global |
| [Continuation](../../research/recursive-boundary-lean/output/lean/Boundary/Continuation.lean) | Vanishing on real patches and prime complex ideals | Global, Kernel, Normal, Projective, Result, Trace |
| [CoreLimit](../../research/recursive-boundary-lean/output/lean/Boundary/CoreLimit.lean) | A positive-core degeneration in actual frame coordinates | Global, Normal, Projective, Result, Trace |
| [Defect](../../research/recursive-boundary-lean/output/lean/Boundary/Defect.lean) | A real open patch in the fourth child | Global, Normal, Projective, Result, Trace |
| [Dimension](../../research/recursive-boundary-lean/output/lean/Boundary/Dimension.lean) | Relative open patches of different dimensions | Global, Kernel, Normal, Projective, Result, Trace |
| [Discriminant](../../research/recursive-boundary-lean/output/lean/Boundary/Discriminant.lean) | The real common-transversal test | Global, Kernel, Normal, Projective, Result, Trace |
| [Extension](../../research/recursive-boundary-lean/output/lean/Boundary/Extension.lean) | Extending the transversal obstruction to the full real locus | Global, Normal, Projective, Result, Trace |
| [Factor](../../research/recursive-boundary-lean/output/lean/Boundary/Factor.lean) | Factorization of the four bracket numerators | Global, Normal, Projective, Result, Trace |
| [FamilyChart](../../research/recursive-boundary-lean/output/lean/Boundary/FamilyChart.lean) | The row chart on open determinant domains | Global, Normal, Projective, Result, Trace |
| [Flag](../../research/recursive-boundary-lean/output/lean/Boundary/Flag.lean) | The complex closures of coordinate faces | Global, Kernel, Normal, Projective, Result, Trace |
| [Flatten](../../research/recursive-boundary-lean/output/lean/Boundary/Flatten.lean) | Matrices and indexed coordinates | Global, Normal, Projective, Result, Trace |
| [FourStep](../../research/recursive-boundary-lean/output/lean/Boundary/FourStep.lean) | Four actual A.1 steps in a sixteen-dimensional affine chart | Global, Kernel, Normal, Projective, Result, Trace |
| [FrameRank](../../research/recursive-boundary-lean/output/lean/Boundary/FrameRank.lean) | Ordered source minors and the rank of the source plane | Global, Normal, Projective, Result |
| [Generic](../../research/recursive-boundary-lean/output/lean/Boundary/Generic.lean) | Real Zariski open sets and the quantifiers on size | Global, Kernel, Normal, Projective, Result, Trace |
| [Global](../../research/recursive-boundary-lean/output/lean/Boundary/Global.lean) | A.1 and P1 on projective points with their global Krull dimension | Global |
| [GraphMap](../../research/recursive-boundary-lean/output/lean/Boundary/GraphMap.lean) | Rationality of the row map and its inverse | Global, Normal, Projective, Result, Trace |
| [Grassmannian](../../research/recursive-boundary-lean/output/lean/Boundary/Grassmannian.lean) | Agreement with the quotient Grassmannian | Trace |
| [HomogeneousPoint](../../research/recursive-boundary-lean/output/lean/Boundary/HomogeneousPoint.lean) | Irreducible components on projective points | Global, Projective |
| [Inverse](../../research/recursive-boundary-lean/output/lean/Boundary/Inverse.lean) | Recovery of four rows from graph coordinates | Global, Kernel, Normal, Projective, Result, Trace |
| [Leaf](../../research/recursive-boundary-lean/output/lean/Boundary/Leaf.lean) | Two-row frames in the six-dimensional quotient | Global, Kernel, Normal, Projective, Result, Trace |
| [LeafInverse](../../research/recursive-boundary-lean/output/lean/Boundary/LeafInverse.lean) | Solving the equations for the weight columns | Global, Kernel, Normal, Projective, Result, Trace |
| [LeafRow](../../research/recursive-boundary-lean/output/lean/Boundary/LeafRow.lean) | From the sparse four-wall source to the cubic rank equations | Global, Normal, Projective, Result, Trace |
| [LocalDimension](../../research/recursive-boundary-lean/output/lean/Boundary/LocalDimension.lean) | An open patch in the induced topology obstructs a manifold chart | Global, Kernel, Normal, Projective, Result, Trace |
| [LocalSquare](../../research/recursive-boundary-lean/output/lean/Boundary/LocalSquare.lean) | A real point where an integral square root cannot be regular | Normal |
| [Localization](../../research/recursive-boundary-lean/output/lean/Boundary/Localization.lean) | Locality of the real part of ABL A.1 | Global, Projective |
| [Main](../../research/recursive-boundary-lean/output/lean/Boundary/Main.lean) | Failure of the necessary recursion | Result |
| [MatrixRational](../../research/recursive-boundary-lean/output/lean/Boundary/MatrixRational.lean) | Matrix operations in affine rational coordinates | Global, Kernel, Normal, Projective, Result, Trace |
| [MinorCertificate](../../research/recursive-boundary-lean/output/lean/Boundary/MinorCertificate.lean) | Relations among signed maximal minors | Global, Kernel, Normal, Projective, Result, Trace |
| [Necessary](../../research/recursive-boundary-lean/output/lean/Boundary/Necessary.lean) | A consequence required of every proposed positive geometry | Global, Kernel, Normal, Projective, Result |
| [NegativeSquare](../../research/recursive-boundary-lean/output/lean/Boundary/NegativeSquare.lean) | A separate local argument for the usual normality convention | Normal |
| [NonNormal](../../research/recursive-boundary-lean/output/lean/Boundary/NonNormal.lean) | Failure of normality at the real central point | Normal |
| [NormalRecursion](../../research/recursive-boundary-lean/output/lean/Boundary/NormalRecursion.lean) | The separate obstruction under the usual normality convention | Normal |
| [Normalize](../../research/recursive-boundary-lean/output/lean/Boundary/Normalize.lean) | External basis and the quotient by the central pair | Global, Kernel, Normal, Projective, Result, Trace |
| [OpenData](../../research/recursive-boundary-lean/output/lean/Boundary/OpenData.lean) | Positive external data and the eight free plane coordinates | Global, Kernel, Normal, Projective, Result, Trace |
| [Opposite](../../research/recursive-boundary-lean/output/lean/Boundary/Opposite.lean) | An excluded side inside the same third complex component | Global, Normal, Projective, Result, Trace |
| [Orthant](../../research/recursive-boundary-lean/output/lean/Boundary/Orthant.lean) | Selection of actual recursive boundary pairs in a real orthant | Global, Kernel, Normal, Projective, Result, Trace |
| [Parameter](../../research/recursive-boundary-lean/output/lean/Boundary/Parameter.lean) | Independent row coordinates for the four adjacent column operations | Global, Kernel, Normal, Projective, Result, Trace |
| [ParameterOpen](../../research/recursive-boundary-lean/output/lean/Boundary/ParameterOpen.lean) | Openness and the identification of the sparse rows | Global, Kernel, Normal, Projective, Result, Trace |
| [Pencil](../../research/recursive-boundary-lean/output/lean/Boundary/Pencil.lean) | Extracting the binary quadratic before testing its discriminant | Normal |
| [PhysicalChart](../../research/recursive-boundary-lean/output/lean/Boundary/PhysicalChart.lean) | Applying the real recursion to the amplituhedron in the 1278 chart | Global, Normal, Projective, Result, Trace |
| [PivotTest](../../research/recursive-boundary-lean/output/lean/Boundary/PivotTest.lean) | Coordinate tests on the physical graph chart | Global, Kernel, Normal, Projective, Result, Trace |
| [PivotTopology](../../research/recursive-boundary-lean/output/lean/Boundary/PivotTopology.lean) | The pivot chart in the quotient topology of real frames | Global, Projective, Trace |
| [PlanePoint](../../research/recursive-boundary-lean/output/lean/Boundary/PlanePoint.lean) | Real four-planes and projective points with real Plücker ratios | Projective |
| [PluckerTrace](../../research/recursive-boundary-lean/output/lean/Boundary/PluckerTrace.lean) | Restricting complex projective equations to the pivot chart | Global, Projective |
| [PointDimension](../../research/recursive-boundary-lean/output/lean/Boundary/PointDimension.lean) | Dimension on the space of projective points | Global |
| [ProjectiveComponent](../../research/recursive-boundary-lean/output/lean/Boundary/ProjectiveComponent.lean) | Maximal projective components meeting the chosen chart | Global, Projective |
| [ProjectiveReal](../../research/recursive-boundary-lean/output/lean/Boundary/ProjectiveReal.lean) | Matching the real Grassmannian and the chart of a complex component | Global, Projective |
| [ProjectiveSign](../../research/recursive-boundary-lean/output/lean/Boundary/ProjectiveSign.lean) | Restriction of ABL homogeneous sign conditions to a polynomial chart | Global, Projective |
| [RankDrop](../../research/recursive-boundary-lean/output/lean/Boundary/RankDrop.lean) | Cubic rank equations for four projected planes | Global, Kernel, Normal, Projective, Result, Trace |
| [Rational](../../research/recursive-boundary-lean/output/lean/Boundary/Rational.lean) | Real fractions and complex Zariski closure in an affine chart | Global, Kernel, Normal, Projective, Result, Trace |
| [RationalPencil](../../research/recursive-boundary-lean/output/lean/Boundary/RationalPencil.lean) | Fractions for the quadratic pencil | Normal |
| [RationalSquare](../../research/recursive-boundary-lean/output/lean/Boundary/RationalSquare.lean) | Clearing a square identity without losing the exceptional fibers | Normal |
| [Reach](../../research/recursive-boundary-lean/output/lean/Boundary/Reach.lean) | A jointly open set of attained two-row frames | Global, Kernel, Normal, Projective, Result, Trace |
| [ReachLimit](../../research/recursive-boundary-lean/output/lean/Boundary/ReachLimit.lean) | Strict-core limits for the open and closed fourth wall | Global, Normal, Projective, Result, Trace |
| [RealLocalRing](../../research/recursive-boundary-lean/output/lean/Boundary/RealLocalRing.lean) | Conjugation and evaluation on a real algebraic patch | Normal |
| [RealPoint](../../research/recursive-boundary-lean/output/lean/Boundary/RealPoint.lean) | Real projective points of the Grassmannian | Projective |
| [Reflection](../../research/recursive-boundary-lean/output/lean/Boundary/Reflection.lean) | Reflection across the first central coordinate | Global, Kernel, Normal, Projective, Result, Trace |
| [Restriction](../../research/recursive-boundary-lean/output/lean/Boundary/Restriction.lean) | From homogeneous equations and the space of real planes to the chart test | Global, Projective |
| [RowEquation](../../research/recursive-boundary-lean/output/lean/Boundary/RowEquation.lean) | The two row conditions at the central locus | Global, Kernel, Normal, Projective, Result, Trace |
| [RowFamily](../../research/recursive-boundary-lean/output/lean/Boundary/RowFamily.lean) | The actual external rows defining the graph map | Global, Kernel, Normal, Projective, Result, Trace |
| [RowOrthant](../../research/recursive-boundary-lean/output/lean/Boundary/RowOrthant.lean) | Row-space membership in a real orthant | Global, Normal, Projective, Result, Trace |
| [RowPositive](../../research/recursive-boundary-lean/output/lean/Boundary/RowPositive.lean) | Positive row frames and nonzero chart determinants | Global, Kernel, Normal, Projective, Result, Trace |
| [Sample](../../research/recursive-boundary-lean/output/lean/Boundary/Sample.lean) | A strictly positive external matrix of size ten by eight | Global, Kernel, Normal, Projective, Result, Trace |
| [Selection](../../research/recursive-boundary-lean/output/lean/Boundary/Selection.lean) | Selecting all four components using only finite signs | Normal, Trace |
| [Separation](../../research/recursive-boundary-lean/output/lean/Boundary/Separation.lean) | The last real step of the four-wall argument | Global, Kernel, Normal, Projective, Result, Trace |
| [Shuffle](../../research/recursive-boundary-lean/output/lean/Boundary/Shuffle.lean) | The permutation sign for selected external rows | Global, Kernel, Normal, Projective, Result, Trace |
| [Sign](../../research/recursive-boundary-lean/output/lean/Boundary/Sign.lean) | Detecting an actual codimension-one component | Global, Kernel, Normal, Projective, Result, Trace |
| [SlicePatch](../../research/recursive-boundary-lean/output/lean/Boundary/SlicePatch.lean) | Coordinates on a relative open patch of a slice | Trace |
| [Source](../../research/recursive-boundary-lean/output/lean/Boundary/Source.lean) | The strict core and its ten-column expansion | Global, Kernel, Normal, Projective, Result, Trace |
| [Sparse](../../research/recursive-boundary-lean/output/lean/Boundary/Sparse.lean) | Nonnegativity of the sparse source | Global, Kernel, Normal, Projective, Result, Trace |
| [Spectrum](../../research/recursive-boundary-lean/output/lean/Boundary/Spectrum.lean) | Interpreting the selected prime and its dimension | Projective |
| [Stack](../../research/recursive-boundary-lean/output/lean/Boundary/Stack.lean) | Brackets of frames with two adjacent label pairs | Global, Kernel, Normal, Projective, Result, Trace |
| [Trace](../../research/recursive-boundary-lean/output/lean/Boundary/Trace.lean) | The real traces before checking the component criterion | Normal, Trace |
| [Transversal](../../research/recursive-boundary-lean/output/lean/Boundary/Transversal.lean) | Common transversals on the real quotient chart | Global, Kernel, Normal, Projective, Result, Trace |
| [TwelvePatch](../../research/recursive-boundary-lean/output/lean/Boundary/TwelvePatch.lean) | The twelve-dimensional patch of the fourth real interior | Trace |
| [Witness](../../research/recursive-boundary-lean/output/lean/Boundary/Witness.lean) | Maximal minors detecting the four openings | Global, Kernel, Normal, Projective, Result, Trace |

## PaperLib

| Source | Subject | Imported by |
| --- | --- | --- |
| [AntipodalSphere](../../research/recursive-boundary-lean/output/lean/PaperLib/Topology/BorsukUlam/AntipodalSphere.lean) | Antipodal action and spheres | Global, Kernel, Normal, Projective, Result, Trace |
| [KuhnParity](../../research/recursive-boundary-lean/output/lean/PaperLib/Topology/BorsukUlam/KuhnParity.lean) | Kuhn triangulation and the parity lemma | Global, Kernel, Normal, Projective, Result, Trace |
| [SphereLabeling](../../research/recursive-boundary-lean/output/lean/PaperLib/Topology/BorsukUlam/SphereLabeling.lean) | Cubical-to-Sphere Projections, Ky Fan Sphere Labels, and Alternating Chains | Global, Kernel, Normal, Projective, Result, Trace |
