# Consecutive reduction at rank four

The all-positive \((3,8)\) theorem supplies the lower fiber of the consecutive \((4,9)\) facet. The new reduction below identifies its twenty horizontal complex closures and gives two explicit rank-two height families. Their positive quotient data, several actual closed boundary pairs, ambient normality, and unit dense residue formulas are proved. The full \((4,9)\) positive-geometry theorem remains open.

Status: current derivation, 2026-11-15; independent review pending. The [eight-point rank-three theorem](../output/eight-point-rank-three-theorem.md) is an input, not a theorem rechecked in this batch.

## Interval compactification

Let \(Z:\mathbb R^9\to E=\mathbb R^8\) have positive ordered eight-minors. For \(1\leq q\leq4\), put

\[
L_q=\operatorname{span}(Z_1,\ldots,Z_q),\quad
X_q=\{Y\in\operatorname{Gr}(4,E):Y\cap L_q\ne0\},\quad
S_q=\mathcal A_{9,4,4}(Z)\cap X_q.
\]

The interval-incidence identity gives the exact closed source

\[
S_q=\Sigma_{q,\geq0}Z,\qquad
\Sigma_q=\{V\in\operatorname{Gr}(4,9):
\operatorname{rank}C_{q+1,\ldots,9}\leq3\}.
\tag{1}
\]

It is a single positroid closure, so \(S_q\) is the closure of its dense source-cell image. Its incidence resolution

\[
\widetilde X_q=\{(\ell,Y):\ell\subset L_q,\ \ell\subset Y\}\longrightarrow X_q
\tag{2}
\]

is a \(\operatorname{Gr}(3,7)\)-bundle over \(\mathbb P^{q-1}\), of dimension \(q+11\). The exceptional image, where \(\dim(Y\cap L_q)\geq2\), has dimension at most \(2q+4\). The exceptional locus upstairs has codimension at least \(6-q\geq2\).

These dimension formulas are uniform in rank. For \(\operatorname{Gr}(k,k+4)\), the incidence model has dimension \(4k+q-5\), its exceptional image has dimension at most \(4k+2q-12\), and its exceptional locus has codimension at least \(6-q\). Thus all \(q\leq4\) interval resolutions are small.

On the unique-line chart write \(\ell=\sum_{i=1}^q u_iZ_i\), \(u_i>0\). The [cumulative-difference calculation](consecutive-facet.md) gives positive lower data

\[
Q_q(u)=(R_2,\ldots,R_q,Z_{q+1},\ldots,Z_9),
\qquad R_a=\sum_{i=a}^q u_iZ_i\pmod\ell.
\tag{3}
\]

The lower positive image is \(\mathcal A_{8,3,4}(Q_q(u))\), restricted to the unique-line incidence chart. The exterior source rank is three there. An arbitrary supported line in a higher-incidence source need not produce a nonnegative quotient. The compact incidence lift means the closure of the dense family, not every possible line choice in a positive source.

The interior has all \(u_i>0\) and its lower point in the amplituhedron interior. A zero recovered coordinate or a lower facet has nearby exterior points. At higher incidence, choose a mixed-sign line in \(Y\cap L_q\), and approximate \(Y\), among planes containing that line, by planes intersecting \(L_q\) in that line alone. The support identity excludes these approximating planes from the positive image. Thus higher incidence creates no additional interior chamber.

### Vertical boundary

At an endpoint retain the row which appears to vanish: \(R_2/u_1\equiv-Z_1\pmod\ell\). After rescaling, the endpoint data stay strictly positive and give the shorter interval family, with its cyclic signs. The fixed lower nonnegative source Grassmannian is compact, so this identifies the entire closed endpoint fiber.

At an internal zero \(u_i=0\), with neighboring supported coefficients positive, the original source column \(C_i\) is a loop on the unique-line chart. Source minors using \(i-1,i\) and \(i,i+1\), together with two exterior columns, impose opposite signs on the same determinant containing the bottom vector \(B_i\). Exterior rank three forces \(B_i=0\). The regularized boundary closure is therefore an eight-row positroid image under an invertible external matrix, and is a known positive geometry.

The dense form candidate is

\[
\omega_q=\Omega_{\Delta^{q-1}}(u)\wedge
\Omega_{\mathcal A_{8,3,4}(Q_q(u))}.
\tag{4}
\]

It is rational: positive corank-one external matrices admit rational normalizations by row rescaling and target changes of basis. Endpoint limits in (4) are unit shorter-interval limits. The subsequent [rank-three canonical-form identification](rank-three-form.md) and [collision calculation](rank-three-collision-candidate.md) now prove the exact unit adjacent-row limit needed at an internal zero. This is a form theorem in addition to the geometric loop identification.

### A relative pole lemma

Let \(P\) be projective with a rational top form \(\eta\) logarithmic on a smooth log resolution. Let a rational birational family over a smooth base \(B\) transport \(\beta\wedge\eta\) from \(B\times P\). If the base top form \(\beta\) is regular at a divisor \(D\subset B\), the transported form has no vertical divisorial pole over \(D\).

Indeed, on the product log resolution every valuation over \(D\) has a center with a regular vanishing base parameter \(t\). The horizontal source pole divisors together with \(t=0\) form a simple normal-crossing divisor. Hence \((\beta\wedge\eta)/t\) has order at least \(-1\) at every divisorial valuation, by log canonicity of this reduced normal-crossing pair. Multiplication by \(t\), whose valuation is at least one, gives order at least zero for \(\beta\wedge\eta\). Projectivity of \(P\) supplies a source center even if the special rational map is indeterminate.

By [the positroid pole theorem](positroid-pole-center.md), this applies termwise to a fixed birational positroid sum. The subsequent [ten-term identification](rank-three-form.md) supplies exactly such an expression for the known \((3,8)\) canonical form, proved by its physical residues. Hence every noncoordinate vertical pole of (4) is excluded without expanding a common twelve-form numerator. The identification is not inferred merely from the lower positive-geometry theorem or a tiling statement.

## Horizontal closure

For \(q=4\), label the lower rows

\[
Q=(R_2,R_3,R_4,Z_5,Z_6,Z_7,Z_8,Z_9).
\]

Its twenty proved lower facets give twenty distinct horizontal first-boundary closures. Their generic fibers are distinct lower facet pairs, and each actual positive piece is the closure of its specified source family. The eight consecutive lower supports give:

| Lower support | Parent complex closure |
| --- | --- |
| \(1234\) | \(\dim(Y\cap L_{12345})\geq2\) |
| \(2345\) | \(D_{1234}\cap D_{3456}\) |
| \(3456\) | \(D_{1234}\cap D_{4567}\) |
| \(4567\) | \(D_{1234}\cap D_{5678}\) |
| \(5678\) | \(D_{1234}\cap D_{6789}\) |
| \(1678\) | \(D_{1234}\cap D_{1789}\) |
| \(1278\) | \(D_{1234}\cap D_{1289}\) |
| \(1238\) | \(\dim(Y\cap L_{12349})\geq2\) |

These equalities follow by wedging with \(\ell\). For example \(R_3,R_4\) span the same quotient two-plane as \(Z_3,Z_4\), while \(\ell,R_2,R_3,R_4,Z_5\) span \(L_{12345}\).

The eight short-gap lower facets have one source loop each. A loop at lower labels \(4,\ldots,8\) is an original loop \(5,\ldots,9\), giving five invertible eight-row positroid images. The remaining three are:

| Lower loop | Original condition in addition to \(\operatorname{rank}C_{56789}\leq3\) | Parent closure |
| --- | --- | --- |
| \(1\) | \(\operatorname{rank}C_{12}\leq1,\ \operatorname{rank}C_{567}\leq2\) | \(D_{1234}\cap D_{3489}\) |
| \(2\) | \(\operatorname{rank}C_{23}\leq1,\ \operatorname{rank}C_{678}\leq2\) | \(D_{1234}\cap D_{1459}\) |
| \(3\) | \(\operatorname{rank}C_{34}\leq1,\ \operatorname{rank}C_{789}\leq2\) | \(D_{1234}\cap D_{1256}\) |

They have fourteen-dimensional birational source models. Their actual recursive boundary requires more than the naive base-simplex list; see [the short-gap calculation](rank-four-short-gap.md).

The four balanced supports \(1256,2367,3478,1458\) give respectively

\[
D_{1234}\cap D_{1267},\quad D_{1234}\cap D_{3478},\quad
D_{1234}\cap D_{4589},\quad D_{1234}\cap D_{1569}.
\tag{5}
\]

Their source maps are birational because the lower separated maps are birational and the parent supported line is recovered generically.

All displayed pair intersections are irreducible and normal with rational singularities by [two-divisor geometry](two-divisor-geometry.md). The two five-plane rank conditions are ordinary Schubert varieties. This proves first ambient normality, not full recursion for the selected positive pieces.

A locus above base codimension at least two has dimension at most thirteen in (2), while a first boundary of \(S_4\) has dimension fourteen. The exceptional image is smaller still. Thus no further first divisor is missing: \(S_4\) has twenty horizontal and four vertical first pairs. The new horizontal work consists of seven birational source images and eight positive-fiber-dimension families; five horizontal loop images are already known.

## Five-label height family

Consider

\[
\Pi_5=\{\operatorname{rank}C_{6789}\leq2\}\subset\operatorname{Gr}(4,9),
\qquad B_5=\{Y:\dim(Y\cap L_{12345})\geq2\}.
\tag{6}
\]

The dimensions are sixteen and fourteen, and \(\Pi_{5,\geq0}Z=\mathcal A\cap B_5\). On minimal incidence, \(T=V\cap E_{12345}\) is recovered from \(Y\cap L_{12345}\). Contraction against a positive exterior two-minor makes \(T\) nonnegative.

Normalize its open positive chart by \(T_i=a_i(1,t_i)\), \(a_i>0\), \(t_1<\cdots<t_5\). Modulo \(T\), write the two remaining rows as

\[
H_i=a_i\sum_{r=2}^4 c_r(t_i-t_r)_+\ (i\leq5),\qquad
H_b=v_b\ (6\leq b\leq9),
\tag{7}
\]

where the \(c_r,v_b\) are two-vectors. If the exterior block has rank two, then

\[
V\geq0\quad\Longleftrightarrow\quad
W=(c_2,c_3,c_4,v_6,v_7,v_8,v_9)\in\operatorname{Gr}_{\geq0}(2,7).
\tag{8}
\]

Here is the full missing-minor calculation. Put \(x=t_2-t_1,y=t_3-t_2,z=t_4-t_3,w=t_5-t_4\) and \(d_{rs}=\det(c_r,c_s)\). After dividing by \(\prod_{i\in I}a_i\), the five four-column minors inside \(12345\) are

\[
\begin{array}{c|l}
1234&xyz\,d_{23}\\
1235&xy(z+w)d_{23}+xyw\,d_{24}\\
1245&xyw\,d_{23}+xw(y+z)d_{24}+xzw\,d_{34}\\
1345&xzw\,d_{24}+(x+y)zw\,d_{34}\\
2345&yzw\,d_{34}.
\end{array}
\tag{9}
\]

Two interior and two exterior columns give a positive factor times \(\det(v_b,v_c)\). A consecutive interior triple centered at \(r\), and one exterior column \(b\), isolates a positive factor times \(\det(c_r,v_b)\); other triples give nonnegative sums. Thus only \(d_{24}\) remains. Choose \(v_p,v_q\) with positive determinant. Each \(c_r\) lies in the pointed cone \(\alpha_rv_p-\beta_rv_q\), \(\alpha_r,\beta_r\geq0\). For its positive functional \(l(c_r)=\alpha_r+\beta_r\),

\[
d_{24}l(c_3)=d_{23}l(c_4)+d_{34}l(c_2).
\]

This proves \(d_{24}\geq0\) unless \(c_3=0\); then the \(1235\) row of (9) proves it. Conversely all source minors are nonnegative sums of these two-minors. This proves (8).

### Quotient positivity

Let \(f_r(i)=a_i(t_i-t_r)_+\) on the first five coordinates and zero elsewhere. The seven quotient rows are

\[
(f_2Z,f_3Z,f_4Z,Z_6,Z_7,Z_8,Z_9)\pmod{TZ}.
\tag{10}
\]

Write \(P_{\widehat j}=\Delta_{[9]\setminus j}(Z)>0\) and \(a_I=\prod_{i\in I}a_i\). Their ordered six-minors, oriented by the ordered basis of \(TZ\), are

\[
\begin{aligned}
M_{\widehat{f_2}}&=yzw\,a_{2345}P_{\widehat1}+(x+y)zw\,a_{1345}P_{\widehat2}+xzw\,a_{1245}P_{\widehat3},\\
M_{\widehat{f_3}}&=xzw\,a_{1345}P_{\widehat2}+xw(y+z)a_{1245}P_{\widehat3}+xyw\,a_{1235}P_{\widehat4},\\
M_{\widehat{f_4}}&=xyw\,a_{1245}P_{\widehat3}+xy(z+w)a_{1235}P_{\widehat4}+xyz\,a_{1234}P_{\widehat5},\\
M_{\widehat b}&=xyzw\,a_{12345}P_{\widehat b}\quad(6\leq b\leq9).
\end{aligned}
\tag{11}
\]

Cauchy–Binet and (9) give these formulas. They prove strict positivity. The closure of each fixed-positive-\(T\), full-exterior-rank fiber is therefore the proved \(\mathcal A_{7,2,4}\). This gives a six-dimensional \(\operatorname{Gr}_{\geq0}(2,5)\) base and an eight-dimensional rank-two amplituhedron fiber.

### Internal parallel boundary

At a generic base face \(\Delta_{23}(T)=0\), put \(t_2=t_3\), with the other gaps positive. Minors on \(123b\) and \(234b\) force opposite signs for the determinant of \(H_3/a_3-H_2/a_2\) against each exterior column. Exterior rank two forces this difference to vanish, hence \(C_2,C_3\) are parallel.

The remaining distinct hinges number two. Together with the four exterior rays, they form an independent six-row quotient configuration. The generic boundary fiber is \(\operatorname{Gr}_{\geq0}(2,6)\). Its entire regularized boundary is the compact image of the positroid closure

\[
\operatorname{rank}C_{23}\leq1,\qquad
\operatorname{rank}C_{6789}\leq2.
\tag{12}
\]

The complex image is the thirteen-dimensional flag Schubert variety

\[
F_{23}=\{Y:\dim(Y\cap L_{12345})\geq2,\ Y\cap L_{145}\ne0\}.
\tag{13}
\]

Indeed the recovered \(T\) has \(\Delta_{23}=0\) exactly when it meets \(E_{145}\). Dimension agrees, and the generic source map is birational because the six quotient rows are independent. Its partition is \((2,1)\) for the flag \(L_{145}\subset L_{12345}\), so the ambient is normal with rational singularities. The \(\Delta_{34}=0\) case uses \(L_{125}\).

The height candidate is

\[
\Omega_{\operatorname{Gr}_{\geq0}(2,5)}(T)
\wedge\Omega_{\mathcal A_{7,2,4}(Q(T))}.
\tag{14}
\]

As \(y\to0\) in (11), the minors omitting \(f_2\) or \(f_3\) stay nonzero and all others vanish to first order. Thus [the proved rank-two collision limit](rank-two-collision.md) applies. The residue of (14) on (13) is the base parallel-facet form wedged with \(\Omega_{\operatorname{Gr}_{\geq0}(2,6)}\), with coefficient one. This is an exact dense residue identity; the full recursive positive geometry of (12) is not inferred solely from its ambient normality.

### Higher-incidence caution

The rank hypothesis in (8) is essential for arbitrary \(T\). Set \(a_i=1,t_i=i-1\), and

\[
c_2=(1,0),\quad c_3=(0,1),\quad c_4=(-1,-1/2),\quad v_6=\cdots=v_9=0.
\]

The five four-minors in (9) are \(1,3/2,1,3/2,1\), so \(V\geq0\), but \(\det(c_2,c_4)<0\). Thus every possible \(T\) inside a higher-incidence positive source is not a valid positive height chart. The compactified family is the closure of the minimal-incidence chart. The higher-incidence target locus has dimension at most ten, so it cannot supply a first divisor of \(B_5\).

## Disjoint four-plane height family

A second new family has an especially simple complex base. Put \(A=1234,B=5678\), with remaining label \(9\), and consider

\[
\Pi_{A,B}=\{V:V\cap E_A\ne0,\ V\cap E_B\ne0\},\qquad
X_{A,B}=D_A\cap D_B\subset\operatorname{Gr}(4,E).
\tag{15}
\]

The source dimensions are sixteen and fourteen. The physical support identity identifies the full positive image with \(\mathcal A\cap X_{A,B}\). The source is a single positroid variety: the independent witness incidence is irreducible, and the two exterior rank conditions are cyclic interval conditions.

Since \(L_A\cap L_B=0\), the complex base is \(\mathbb P^3\times\mathbb P^3\), with no indeterminacy point. Choosing supported lines \(a,b\), then a four-plane containing \(T=\operatorname{span}(aZ,bZ)\), gives a smooth \(\operatorname{Gr}(2,6)\)-bundle resolution. The target is normal by the two-divisor theorem. The positive base is \(\Delta^3\times\Delta^3\).

On the open base, use quotient coefficient rows

\[
L_i=\sum_{j\leq i}a_je_j\ (i=1,2,3),\qquad
R_i=\sum_{j>i}b_je_j\ (i=5,6,7),\qquad e_9.
\tag{16}
\]

Write the two height rows in this basis, with two-vector columns \(l_1,l_2,l_3,r_5,r_6,r_7,v\). If both physical incidences have rank one, then

\[
V\geq0\quad\Longleftrightarrow\quad
W=(l_1,l_2,l_3,r_5,r_6,r_7,v)\in\operatorname{Gr}_{\geq0}(2,7).
\tag{17}
\]

For completeness, after division by positive \(a,b\) factors, the source minors are determinants of the following pairs:

* Two \(A\) and two \(B\) columns: an interval sum of the \(l\)'s and an interval sum of the \(r\)'s.
* Three \(A\) and one \(B\) column: two successively ordered disjoint interval sums of the \(l\)'s.
* One \(A\) and three \(B\) columns: two successively ordered disjoint interval sums of the \(r\)'s.
* Two \(A\), one \(B\), and label \(9\): an interval sum of the \(l\)'s and \(v\).
* One \(A\), two \(B\), and label \(9\): an interval sum of the \(r\)'s and \(v\).

All other minors vanish. These isolate every two-minor of \(W\) except \(\det(l_1,l_3)\) and \(\det(r_5,r_7)\). Minimal incidence on \(A\) says \(\operatorname{rank}(r_5,r_6,r_7,v)=2\); the mixed minors place the three \(l\)'s in a pointed cone. The same positive-functional determinant identity used above recovers their outer minor, unless the middle vector vanishes, when a nonconsecutive source triple isolates it directly. Minimal incidence on \(B\) proves the other missing minor. This proves (17), including its converse.

Choose the external kernel signs \(\operatorname{sgn}\lambda=(+,-,+,-,+,-,+,-,+)\). The unique relation among the seven quotient rows in (16) has coefficients

\[
\lambda_i/a_i-\lambda_{i+1}/a_{i+1}\ (i=1,2,3),\quad
\lambda_{i+1}/b_{i+1}-\lambda_i/b_i\ (i=5,6,7),\quad \lambda_9.
\tag{18}
\]

Their signs are \((+,-,+,-,+,-,+)\). Hence all ordered six-minors are nonzero with a common sign. The closed generic height fiber is again \(\mathcal A_{7,2,4}\).

### Generic closed base face

The endpoint signed rays and forced internal loops extend (16) without division by a zero base coefficient. On \(A\), use leading \(+e_i\), weighted prefixes between consecutive positive support positions, and trailing \(-e_i\). On \(B\), use leading \(-e_i\), weighted suffixes, and trailing \(+e_i\). Keep \(e_9\).

An internal zero between two positive support coordinates forces the entire original column to vanish. The two pair minors with its neighboring support positions impose opposite determinant signs against a spanning residual exterior collection, so the height two-vector is zero. At a generic base facet there are therefore:

* Seven strictly positive quotient rays at an endpoint zero \(a_1,a_4,b_5,b_8\). Their alternating relation follows from (18), replacing the coefficient of a new signed basis ray by \(\lambda_i\) or \(-\lambda_i\).
* Six independent quotient rays at an internal zero \(a_2,a_3,b_6,b_7\). The original loop leaves eight independent external rows.

The coefficient-minor proof of (17) persists on these generic faces: a signed endpoint ray is isolated by pairing its zero column with a positive support anchor, and a remaining prefix or suffix jump is isolated by consecutive positive anchors. The two-minor pairs within a three-ray endpoint block are directly isolated by its three-column minors. Thus endpoint fibers are full rank-two seven-point amplituhedra, and internal fibers are minimal \(\operatorname{Gr}_{\geq0}(2,6)\) fibers.

These are actual closed first boundary pairs. Endpoint row rescaling gives a continuous strictly positive external map on the fixed compact source \(\operatorname{Gr}_{\geq0}(2,7)\). For an internal face, any minimal-row positive source is approximated by splitting one quotient column into two adjacent positive multiples and reopening the vanishing base coordinate. Conversely any limit with the two physical incidences still minimal has the forced original loop. Taking compact source closures gives the claimed regularized pairs.

Every vertical ambient is

\[
\{Y:Y\cap L_{A\setminus i}\ne0,\ Y\cap L_B\ne0\}
\quad\text{or its }A,B\text{ counterpart}.
\tag{19}
\]

Its disjoint three- and four-plane witnesses admit an adapted common interval basis, proving normality and rational singularities. The four internal-loop positive pairs are already complete positroid positive geometries. The four endpoint positive pairs still require their recursion.

### First boundary and residue reduction

There are exactly eight vertical and fourteen horizontal first boundary pairs in (15). The fourteen horizontals are closures of the known lower \(\mathcal A_{7,2,4}\) facets over the open base. They are distinct on the generic fiber. A base stratum of codimension at least two has incidence dimension at most \(4+8=12\), below first-boundary dimension thirteen. The higher physical-incidence target loci have dimension at most eleven: choose a two-plane in one four-plane, a line in the other, and the remaining line of \(Y\). They too produce no further first divisor. Mixed-sign line perturbations exclude them from the real interior.

The dense form is

\[
\Omega_{\Delta^3}(a)\wedge\Omega_{\Delta^3}(b)
\wedge\Omega_{\mathcal A_{7,2,4}(Q(a,b))}.
\tag{20}
\]

Endpoint vertical residues retain the same lower canonical form; internal vertical residues have the unit \(\operatorname{Gr}_{\geq0}(2,6)\) collision limit. These collision limits are transverse: after the appropriate row rescaling, exactly two adjacent rays coalesce, the six distinct limiting rays stay independent, and every maximal minor containing both colliding rays has first-order nonzero coefficient. The proof is the kernel formula (18) or a positive Cauchy–Binet expansion.

The lower seven-point family already has a rational dlog expression and the exact single-maximal-minor no-pole calculation used in [rank-three-interval.md](rank-three-interval.md). Away from coordinate base divisors, (18) has pairwise distinct adjacent-difference zero loci; generically at most one quotient maximal minor vanishes. That calculation excludes every noncoordinate vertical pole of (20).

The source form normalization has coefficient one. Apply the parent consecutive adjacent bridges and then the lower consecutive adjacent bridges. They give

\[
\Omega_{\Delta^3}(a)\wedge\Omega_{\Delta^3}(b)
\wedge\Omega_{\operatorname{Gr}_{\geq0}(2,7)}
\]

on the sixteen-dimensional source. The two descriptions of the residual coefficient plane both identify its whole nonnegative Grassmannian, so their base-dependent linear change preserves its canonical form; wedging the full base form removes base differentials. The lower seven-point canonical expression therefore gives (20) with unit normalization. Horizontal residues are precisely the base form wedged with the proved lower facet forms.

Among the fourteen lower facets, seven short-gap facets have birational source maps. One has its quotient loop at \(e_9\), hence is an original-loop boundary and already a positroid positive geometry; the other six produce adjacent parallel columns in one of the two four-blocks. The seven consecutive lower facets retain a one-dimensional source fiber and produce new three-witness height families. Their complete closed recursion, together with that of the four endpoint vertical pairs, is still required. The pole and dense residue statements do not replace those obligations.

## Concrete stopping point

This batch establishes a usable next-rank reduction:

* The consecutive \((4,9)\) facet has a small interval resolution and twenty explicitly identified horizontal pairs, all with normal complex ambients.
* Its five-label height family has the exact hinge equivalence (8), positive quotient formula (11), and the normal internal parallel boundary (13) with a unit rank-two collision residue.
* Its disjoint-four-plane height family has a full compact base, exact seven-ray rank-two quotient, and a proved \(8+14\) first-boundary classification. Four internal verticals and one horizontal are already complete minimal-row positroid pairs.
* The three short-gap bridge-loop families have explicit birational source equations and normal pair-intersection targets. Their additional source-specific boundary is treated separately, rather than discarded as a base edge.

What remains open is the recursive positive geometry of the new thirteen- and fourteen-dimensional nonloop image pairs. The subsequent rank-three form and collision theorem has closed the separate form-identification and internal-limit obligations. No \((4,9)\) theorem is claimed, and no old H2–H4 catalog or optional normality model is required for the reductions recorded here.
