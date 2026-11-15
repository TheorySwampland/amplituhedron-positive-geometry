# Interior of an interval union

Two closed interval regions in a common incidence variety cannot acquire new interior points along a contact of codimension at least two. This remains true at the higher-incidence singular locus. It supplies the real-region condition needed by the descending-\(q\) two-phase gluing argument.

Status: complete topological and local-geometric derivation, 2026-11-15; independent review pending. This note assumes the separate classification of common boundary components and does not establish canonical-form residues.

## Statement

Let \(E=\mathbb R^6\), let \(L\subset E\) have dimension \(1\leq q\leq4\), and put

\[
X_L(\mathbb R)=
\{Y\in\operatorname{Gr}(2,E):Y\cap L\ne0\},
\qquad d=q+3.
\]

Let \(A,B\subset X_L(\mathbb R)\) be closed semialgebraic subsets, and assume

\[
\dim_{\mathbb R}(A\cap B)\leq d-2.
\tag{1}
\]

Then

\[
\operatorname{int}_{X_L(\mathbb R)}(A\cup B)
=
\operatorname{int}_{X_L(\mathbb R)}A
\ \cup\
\operatorname{int}_{X_L(\mathbb R)}B.
\tag{2}
\]

If each region is regular closed, its union is regular closed. If their interiors are smooth oriented \(d\)-manifolds, the union interior is their disjoint union and is also a smooth oriented \(d\)-manifold. Compactness is preserved as well.

The assertion applies to the interval regions in [the rank-two interval theorem](rank-two-interval-theorem.md), and to their copies under different selected external configurations.

## Local real model at higher incidence

When \(q=1\), the variety is the smooth \(\mathbb P^4\) of planes containing \(L\). When \(q\geq2\), consider a point \(Y_0\subset L\). Choose a direct-sum decomposition

\[
E=Y_0\oplus U,\qquad \dim U=4,\qquad
L=Y_0\oplus W,\quad W\subset U,\quad \dim W=q-2.
\]

Nearby planes are graphs of linear maps \(a:Y_0\to U\). Let \(b\) be the induced map to \(U/W\). The graph meets \(L\) nontrivially exactly when \(\ker b\ne0\), or equivalently \(\operatorname{rank}b\leq1\). Thus the local real variety is

\[
\mathbb R^{\,2(q-2)}
\times
\{b\in\operatorname{Mat}_{(6-q)\times2}(\mathbb R):
\operatorname{rank}b\leq1\}.
\tag{3}
\]

The first factor records the \(W\)-component of \(a\). The dimension is

\[
2(q-2)+(6-q)+2-1=q+3=d.
\]

The singular part in this chart is exactly \(b=0\). Its dimension is \(2(q-2)\), which equals 0, 2, or 4 for \(q=2,3,4\). Every such point is a limit of real rank-one matrices.

The nonzero rank-one matrices in a Frobenius-norm ball have the parametrization

\[
b=tuv^{\mathsf T},\qquad
0<t<\varepsilon,\quad
u\in S^{5-q},\quad v\in S^1,
\qquad (u,v)\sim(-u,-v).
\tag{4}
\]

For \(q\leq4\), both spheres in (4) are connected. Therefore the smooth part of a sufficiently small product neighborhood in (3) is a connected \(d\)-manifold. It is dense in the whole neighborhood.

At a point where \(\dim(Y\cap L)=1\), the incidence variety is smooth and an ordinary coordinate ball has the same connectedness and density properties. Hence these properties hold around every real point of \(X_L\).

## Removing the contact does not disconnect

A connected smooth \(d\)-manifold remains connected after deleting a closed semialgebraic subset of dimension at most \(d-2\). One proof is to take a finite smooth stratification of that subset. Any smooth path between two points in its complement can be perturbed, keeping its endpoints fixed, to be transverse to every stratum. Since each stratum has codimension at least two, a one-dimensional transverse path misses all of them. This also applies in the connected smooth part of the local model above.

Let \(T=A\cap B\), and suppose a point \(x\) has a neighborhood \(N\subset A\cup B\). Shrink \(N\) to one of the product or smooth neighborhoods just described, and let \(M\) be its smooth part. By (1),

\[
M\setminus T
\]

is connected and dense in \(N\). It is the disjoint union of

\[
(A\setminus B)\cap M
\qquad\text{and}\qquad
(B\setminus A)\cap M.
\]

Each is closed relative to \(M\setminus T\), because \(A,B\) are closed; as complementary subsets, each is also open. Connectedness therefore forces one of them to be empty. The other region contains all of \(M\setminus T\), and its closedness implies that it contains \(N\). Thus \(x\) already belongs to the interior of one region. This proves (2), including the singular points \(Y_0\subset L\).

The argument needs neither a mixed-sign line outside both base simplices nor a pointwise comparison of the two fiber polytopes. The connected smooth part of the real determinantal model supplies the missing local control.

## Regular closure and boundary

Assume now that

\[
A=\overline{\operatorname{int}A},
\qquad
B=\overline{\operatorname{int}B}.
\]

Equation (2) gives

\[
\overline{\operatorname{int}(A\cup B)}
=\overline{\operatorname{int}A\cup\operatorname{int}B}
=A\cup B.
\]

The two interiors are disjoint by the dimension bound (1). In fact \(A\cap\operatorname{int}B\) and \(B\cap\operatorname{int}A\) are both empty: if, for example, a point of \(A\) lay inside \(B\), regular closure of \(A\) would give an open subset of \(\operatorname{int}A\) inside \(B\), contradicting (1).

It follows that the Euclidean boundary is

\[
\partial(A\cup B)=\partial A\cup\partial B.
\tag{5}
\]

The contact itself has codimension at least two and cannot create a new codimension-one boundary component. Shared complex boundary components can still carry the union of two positive boundary regions; their recursive geometry is the separate gluing problem. Nonshared components retain their original regularized boundary regions, provided the other region meets them in lower dimension.

These statements extend to a finite collection of regions whose pairwise contacts have dimension at most \(d-2\), by induction.

## Application to descending two-phase faces

The original rank-two phases meet in

\[
P_I\simeq\operatorname{Gr}_{\geq0}(2,4),
\qquad \dim P_I=4,
\]

as proved in [eight-point contact](eight-point-contact.md); the quotient-cone proof there works for arbitrary gap lengths.

Suppose two descendant regions lie in the same \(X_S\), where \(|S|=q\leq3\), and are obtained from the two original phase configurations by the specified endpoint or loop deletions. Let \(K\subseteq I\) be the labels remaining in both selected configurations, with \(|K|\leq3\). Any common point remains in \(P_I\). For every nonnegative source lift, the physical incidence identity for the original four-support \(I\) gives

\[
\dim(VZ\cap L_I)=2
\quad\Longrightarrow\quad
V\subset E_I.
\]

The external rows on \(I\) are independent, so the source plane on those four labels is unique. A lift in either selected configuration has zeros at the deleted labels; hence this unique plane is supported on \(K\). Therefore the descendant contact is contained in

\[
P_K\simeq\operatorname{Gr}_{\geq0}(2,|K|).
\tag{6}
\]

For \(|K|<2\) it is empty, for \(|K|=2\) it is a point, and for \(|K|=3\) it has dimension at most two. Since \(d=q+3\geq4\), the inequality \(2\leq d-2\) applies. Equation (2) therefore proves that the child union has no new interior point, including every higher-incidence point \(Y\subset L_S\).

For the original \(q=4\) phase union, the contact bound is \(4\leq7-2\), so the same lemma also applies directly.

The known interval-region theorem supplies compactness, semialgebraicity, regular closure, smooth oriented interiors, and the identification of each individual interior. The present argument preserves all of those real-region properties under each proposed child union. It leaves the classification of shared divisors, relative residue orientations, nonvanishing, and pole cancellation to the accompanying algebraic gluing argument.
