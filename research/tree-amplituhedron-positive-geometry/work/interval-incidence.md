# Cyclic interval incidence

For every cyclic interval of external labels, the amplituhedron map preserves incidence rank above the unavoidable dimension-counting baseline. This proves that the five-plane condition in the consecutive-label case of the two-divisor overlap is controlled by source positroid cells.

Status: complete derivation from classical variation theorems; no genericity or novelty claim. Recorded 2026-11-15, awaiting independent review. The separated edge-plus-triple five-label configuration is not covered.

## Exact rank formula

Let \(V\in\operatorname{Gr}_{\geq0}(k,n)\), let \(Z\in\mathbb R^{n\times(k+4)}\) have positive ordered maximal minors, and put \(Y=VZ\). For a cyclic interval \(J\subset[n]\) of size \(1\leq q\leq k+4\), define

\[
E_J=\{v\in\mathbb R^n:\operatorname{supp}(v)\subseteq J\},
\qquad L_J=\operatorname{span}\{Z_j:j\in J\}.
\]

Then

\[
\boxed{\dim(Y\cap L_J)
=\max\{q-4,\ \dim(V\cap E_J)\}.}
\tag{1}
\]

The second argument of the maximum is nonnegative, so no separate truncation at zero is needed.

For \(q\leq4\), the formula is exact rank preservation. For \(q=5\), the target intersection has baseline dimension one, and

\[
\dim(Y\cap L_J)\geq2
\quad\Longleftrightarrow\quad
\dim(V\cap E_J)\geq2.
\tag{2}
\]

## Positive pairing lemma

Let \(T\subset\mathbb R^h\) be a totally nonnegative \(r\)-plane and let \(M\) be an \(h\times p\) matrix with positive ordered maximal minors. Then the row-vector map \(t\mapsto tM\) has rank

\[
\operatorname{rank}(M|_T)=\min(r,p).
\tag{3}
\]

The zero-rank cases are immediate. For positive ranks, use \(\operatorname{var}\), which ignores zero entries, and \(\overline{\operatorname{var}}\), which maximizes variation by assigning signs to zeros. The standard statements needed are:

* \(t\in T\setminus\{0\}\) has \(\operatorname{var}(t)\leq r-1\).
* \(u\in T^\perp\setminus\{0\}\) has \(\overline{\operatorname{var}}(u)\geq r\).
* A nonzero vector in the positive \(p\)-plane \(\operatorname{colspan}(M)\) has \(\overline{\operatorname{var}}\leq p-1\).
* A nonzero row vector in \(\ker(M^{\mathsf T})\) has \(\operatorname{var}\geq p\).

The direct statements are [Karp, Theorem 1.1](https://arxiv.org/html/1503.05622v3#Thmtheorem1.1); the orthogonal versions follow from the alternating-sign duality and variation identity in Lemma 1.11 of the same paper.

If \(r\leq p\), the first and fourth bounds show that \(T\) meets the kernel trivially, giving rank \(r\). If \(r\geq p\) and surjectivity failed, there would exist \(0\ne\lambda\in\mathbb R^p\) with \(M\lambda\in T^\perp\). The vector \(M\lambda\) is nonzero, but the second and third bounds would give

\[
r\leq\overline{\operatorname{var}}(M\lambda)\leq p-1,
\]

a contradiction. This proves (3).

## Proof of the incidence formula

First rotate the cyclic interval \(J\) to the prefix \(\{1,\ldots,q\}\). Use the usual twisted cyclic shift: the source columns crossing the cut acquire sign \((-1)^{k-1}\), and the external rows acquire sign \((-1)^{k+3}\). These signs agree because \(m=4\) is even. Applying the same signed permutation to source columns and its inverse to external rows preserves \(CZ\), nonnegativity of \(V\), positivity of \(Z\), and both incidence dimensions.

Let \(C\) represent \(V\), let \(h=n-q\), and let \(r=\operatorname{rank}(C_{J^c})\). The row space \(T\) of the tail \(C_{J^c}\), considered as an \(r\)-plane in \(\mathbb R^h\), is totally nonnegative even if \(r<k\). Here is a direct reason. Choose \(k-r\) prefix columns whose images form a basis modulo the span of the tail columns. Wedge them with any ordered \(r\) tail columns. The resulting determinants are precisely maximal ordered minors of \(C\), up to one common scalar. Consequently the ordered \(r\)-minors of a rank-\(r\) representative of the tail row space all have a common nonnegative sign.

Project the external rows to

\[
Q=\mathbb R^{k+4}/L_J,\qquad p=\dim Q=k+4-q.
\]

The images of the tail rows form an \(h\times p\) matrix \(M\) whose ordered maximal minors are positive after one orientation choice: their determinants are proportional to \(\det(Z_J,Z_R)\), for ordered \(p\)-subsets \(R\subset J^c\). Since \(J\) is a prefix, the ordering sign is constant.

The map from \(V\) to \(Q\) is represented by \(C_{J^c}M\). By (3), its rank is \(\min(r,p)\). The map \(V\to Y\) is injective, as usual for positive external data. Thus

\[
\begin{aligned}
\dim(Y\cap L_J)
&=k-\min(r,p)\\
&=\max(k-r,k-p)\\
&=\max\{\dim(V\cap E_J),q-4\},
\end{aligned}
\]

proving (1). When \(p=0\), the quotient vanishes and the same formula is immediate.

## Source-cell consequence

For every source plane \(V\), with matroid basis set \(\mathcal B(V)\),

\[
\dim(V\cap E_J)=\min_{T\in\mathcal B(V)}|T\cap J|.
\tag{4}
\]

If a prescribed lower bound \(a\) exceeds the baseline \(\max(q-4,0)\), equations (1) and (4) show that

\[
\dim(Y\cap L_J)\geq a
\quad\Longleftrightarrow\quad
|T\cap J|\geq a\quad\text{for every }T\in\mathcal B(V).
\]

Bounds at or below the baseline are automatic. All simultaneous interval-incidence conditions therefore lift to unions of entire positroid cells. Combined with the physical-support rank lemma, they have an exact finite feasibility test: after discarding automatic bounds, a common positive point exists exactly when some \(k\)-subset meets each constrained support in at least the required number of labels. Necessity follows from any source basis; a coordinate source plane gives sufficiency.

In the consecutive-label \(s=3\) configuration of [two-divisor geometry](two-divisor-geometry.md), the common three-plane \(S\) and the union five-plane \(H\) are spanned by nested cyclic intervals. Their component-overlap condition

\[
\dim(Y\cap S)\geq1,\qquad \dim(Y\cap H)\geq2
\]

is therefore exactly the image of the source conditions

\[
\dim(V\cap E_{J_3})\geq1,\qquad
\dim(V\cap E_{J_5})\geq2.
\]

The same reduction handles all higher rank conditions for this flag. This settles source-cell control in that configuration, while leaving the noninterval five-label union as a separate problem.
