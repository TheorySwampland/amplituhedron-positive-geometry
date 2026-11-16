# A four-divisor normal complete intersection

Date: 2026-11-15. Status: current intrinsic geometry proof with exact transversality witnesses; independent review pending. The specific four-divisor configuration below is a reduced irreducible normal complete intersection in every rank $k\geq4$. Its canonical sheaf is negative. This resolves the indicated twelve-dimensional rank-four image model; it is not a theorem about all four-divisor intersections.

## Statement

Let $k\geq4$, let $n\geq\max(9,k+4)$, and let Z have all $(k+4)$-row maximal minors nonzero. In the $(k+4)$-dimensional target E put

$$
A=L_{1256},\qquad B=L_{1289},\qquad
C=L_{2345},\qquad D=L_{5678},
$$

and write $D_T=\{Y\in\operatorname{Gr}(k,E):Y\cap T\ne0\}$. Then

$$
X=D_A\cap D_B\cap D_C\cap D_D
\tag{1}
$$

is a reduced irreducible normal local complete intersection of dimension $4k-4$. It is Cohen–Macaulay and Gorenstein, with

$$
\omega_X=\mathcal O_X(-kH),\qquad H^0(X,\omega_X)=0.
\tag{2}
$$

The statement applies in particular to every positive external matrix. No generic restriction beyond the displayed uniform row-rank hypothesis is imposed. Rational singularities and positive geometry of the full real intersection are not asserted.

For $(k,n)=(4,9)$, the source with affine window

$$
[6,8,4,7,11,10,9,14,12]
$$

in [rank-four-third-boundary.md](rank-four-third-boundary.md) has dimension twelve and has exactly these four physical zeroes. Its irreducible image is contained in (1), hence equals X by dimension. Thus this source image is normal and has no regular top forms.

## Fixed subspace data

Any subset of at most $k+4$ external rows is independent. Consequently

$$
\begin{array}{c|rrrrrr}
\text{pair}&AB&AC&AD&BC&BD&CD\\
\hline
\dim(\text{intersection})&2&2&2&1&1&1,
\end{array}
$$

and the respective intersection spaces are

$$
L_{12},\ L_{25},\ L_{56},\ L_2,\ L_8,\ L_5.
\tag{3}
$$

The only nonzero common triple intersections are

$$
A\cap B\cap C=L_2,\qquad
A\cap C\cap D=L_5.
\tag{4}
$$

The fourfold intersection is zero. The triple spans have dimensions $8,7,8,\min(9,k+4)$ for $ABC,ABD,ACD,BCD$, respectively. Their total span has dimension $\min(9,k+4)$.

Every triple therefore satisfies the normal irreducible criterion in [three-divisor-irreducibility.md](three-divisor-irreducibility.md).

## Independent witnesses

Choose one line in each of A,B,C,D. The independent-line locus is an open subset of $(\mathbb P^3)^4$, and its k-plane incidence has dimension

$$
12+\dim\operatorname{Gr}(k-4,k)=4k-4.
\tag{5}
$$

It is irreducible. There is a nonempty open subset on which Y meets each four-space in precisely its chosen line. Modulo any one four-space, the other three projected spaces have dimensions at least two and together span at least four dimensions. They admit three independent representative vectors. These are nonempty open conditions in the irreducible product of line spaces, so they hold simultaneously. For the resulting witness four-plane T, a general $(k-4)$-plane in $E/T$ avoids the three-dimensional images of all four fixed spaces.

Thus the independent-witness incidence is generically one-to-one onto an irreducible image of dimension $4k-4$. At such a point, the four conormals are independent because their witness vectors in Y are independent.

## Witness rank three

A rank-three configuration of four witness lines falls into three types.

* If one pair coincides, its common line has at most one parameter, the other two lines contribute six, and the k-plane containing their three-plane contributes $4(k-3)$. The image dimension is at most $4k-5$. The possible codimension-one cases are exactly the pairs AB, AC, AD; each of the other pairs has a fixed common line and gives dimension at most $4k-6$.
* If exactly three distinct lines are dependent and the fourth is independent of their plane, the triple is parametrized by the projectivized kernel of the sum map from the corresponding three four-spaces. A triple span of dimension s gives at most

    $$
    (11-s)+3+4(k-3)=4k+2-s.
    $$

    Only ABD, with $s=7$, can have dimension $4k-5$.
* If all four lines form a minimal circuit, their representatives satisfy one relation with all coefficients nonzero. The projectivized relation space has dimension $15-\dim(A+B+C+D)$. After choosing Y, the image dimension is at most $4k+3-\min(9,k+4)$. It can have codimension one only when $k=4$.

All these dimensions are smaller than (5). In the first two types, the parameter spaces of the possible codimension-one strata are irreducible open subsets of line-incidence bundles or linear-relation spaces. This will be useful for the regularity check.

## Exact rank-two plane locus

Let $\mathcal P$ be the set of two-planes P meeting all four fixed spaces. It has the exact decomposition

$$
\mathcal P=F_2\cup F_5\cup G,
\tag{6}
$$

where

$$
F_2=\{L_2\subset P\subset L_2+D\}\cong\mathbb P^3,
$$

$$
F_5=\{L_5\subset P\subset L_5+B\}\cong\mathbb P^3,
\qquad
G=\operatorname{Gr}(2,L_{258})\cong\mathbb P^2.
$$

To prove this, choose witness lines $b\subset P\cap B$ and $c\subset P\cap C$. If they coincide, they equal $L_2$, so the requirement that P meet D puts it in $F_2$.

Otherwise $P=\langle b,c\rangle$. Since

$$
C\cap(A+B)=L_{25}\subset A,
$$

meeting A forces $b\subset A$ or $c\subset A$. Indeed, choose a witness $a\subset P\cap A$. If $a=b$, the first alternative holds; otherwise P lies in $A+B$, hence c belongs to A.

In the first branch, $b\subset A\cap B=L_{12}$. If $b\ne L_2$, the identities

$$
C+D=L_{2345678},\qquad
L_{12}\cap(C+D)=L_2
$$

give $C\cap(D+b)=L_5$. Thus $c=L_5$, and $P\in F_5$. If $b=L_2$, then $C\cap(D+b)=L_{25}$ and $P=L_{25}$.

In the other branch, $c\subset A\cap C=L_{25}$. If $c=L_5$, again $P\in F_5$. Otherwise $D+c=D+L_2$ and

$$
B\cap(D+c)=L_{28}.
$$

Hence $b\subset L_{28}$ and $P\subset L_{258}$, giving G.

Conversely, every plane in $F_2$ or $F_5$ visibly meets all four spaces. A plane in $L_{258}$ meets each of the two-planes $L_{25},L_{28},L_{58}$, which are respectively its intersections with A and C, with B, and with D. This proves (6).

The rank-two witness image among k-planes therefore has dimension at most

$$
3+4(k-2)=4k-5.
\tag{7}
$$

Only $F_2$ and $F_5$ can produce codimension-one strata; their incidence spaces are irreducible. The G contribution has dimension at most $4k-6$. Rank-one witnesses are impossible because the fourfold intersection is zero.

## Irreducibility and scheme structure

Every point of (1) admits a witness tuple. Equations (5)–(7) show that its unique full-dimensional witness image is the independent-witness component. All dependent-witness images have dimension at most $4k-5$.

The scheme is cut out by four Cartier equations in a smooth $4k$-fold. Every irreducible component has dimension at least $4k-4$, so the lower-dimensional dependent loci cannot supply another component. Thus the support is irreducible and has codimension four. The equations form a regular sequence, making X a Cohen–Macaulay local complete intersection without embedded components.

On the independent-witness open set each individual incidence has rank one, and its conormal is

$$
u_T\otimes\alpha_T\in Y\otimes(E/Y)^*,
\tag{8}
$$

where $u_T$ spans $Y\cap T$ and $\alpha_T$ annihilates $(Y+T)/Y$. The four independent witness vectors make these four conormals independent. X is generically reduced and therefore reduced.

## Intrinsic codimension-one regularity

A point where any individual $D_T$ is singular lies in a triple intersection with that singular locus. The dimension estimate in the three-divisor proof bounds it by $4k-6$. Such points have codimension at least two in X.

Away from them, every witness and every annihilator in (8) is unique. Independent witnesses give a smooth point. If the four witnesses form a minimal circuit, dependence of the four conormal tensors would force all four $\alpha_T$ to be proportional: expand the circuit relation in a basis of three witness vectors. For $k=4$, the four fixed spaces span all of E, so a nonzero common annihilator is impossible. For $k\geq5$, this whole minimal-circuit locus already has codimension at least two.

There remain six possible codimension-one dependent strata:

$$
AB\text{ coincident},\quad AC\text{ coincident},\quad
AD\text{ coincident},\quad
ABD\text{ a distinct three-line circuit},\quad F_2,\quad F_5.
\tag{9}
$$

Each has the irreducible incidence parameter space described above. One point with all four conormals independent therefore proves generic smoothness of that entire stratum.

### Exact witnesses in ranks four and five

In rank four, normalize the nine external rows to

$$
Z_1=e_1,\ldots,Z_8=e_8,\qquad Z_9=e_1+\cdots+e_8.
\tag{10}
$$

Every uniform nine-row configuration in dimension eight has this form after a target basis change and independent nonzero row rescalings, which leave the fixed subspaces unchanged.

In rank five, normalize the nine independent rows to the standard basis of $\mathbb C^9$. The [exact witness script](four-divisor-witness.py) gives one rational Y for every stratum in (9), checks that each intersection with A,B,C,D has dimension one, and computes a nonzero four-by-four minor of the conormal matrix.

The resulting nonzero minors are:

| Stratum | Rank four | Rank five |
| --- | ---: | ---: |
| AB coincidence | $70/3$ | $152100/343$ |
| AC coincidence | $-35/74$ | $1741160/963$ |
| AD coincidence | $361/365$ | $-82469125/5166$ |
| ABD circuit | $-26$ | $44280/371$ |
| $F_2$ | $-784/3$ | $-102060/31$ |
| $F_5$ | $272/387$ | $15040/17$ |

The full matrices, intersection-line coordinates, annihilators, and selected minor columns are in [the rank-four certificate](four-divisor-witness.json) and [the rank-five certificate](four-divisor-witness-five.json). All arithmetic is rational. A nonzero determinant at one point proves that the corresponding generic conormal determinant on an irreducible incidence parameter space is not identically zero; this is not numerical sampling of a universal assertion.

The rank-four computation was run once. The rank-five extension computed only the new rank-five witnesses. They are reproduced from the research unit by

    uv run --with sympy==1.14.0 work/four-divisor-witness.py
    uv run --with sympy==1.14.0 work/four-divisor-witness.py --rank 5

Thus X is smooth at the generic point of every possible codimension-one stratum in ranks four and five. It satisfies $R_1$; together with its Cohen–Macaulay property this proves normality.

### Higher rank

For $k>5$, let H be the nine-dimensional span of the selected external rows. On the open locus $\dim(Y\cap H)=5$, the map $Y\mapsto Y\cap H$ identifies X with an affine-space bundle over the normal rank-five intersection, of relative dimension $4(k-5)$.

The omitted locus $\dim(Y\cap H)\geq6$ has codimension six in the ambient Grassmannian, hence codimension at least two in X. Therefore X satisfies $R_1$ globally. Its already established complete-intersection property gives $S_2$, proving normality for every $k\geq4$.

## Canonical sheaf and scope

Adjunction for four Plücker hyperplanes gives (2). Hence any actual recursive boundary pair with this complex ambient has uniqueness of its rational top form once the poles and residues are prescribed.

For the rank-four cataloged source, containment and the known twelve-dimensional image identify the ambient exactly with X. Its positive region remains the specified compact source image. This note does not prove that region's lower boundary recursion, nor a general normality theorem for all four physical divisors.

The useful structural mechanism is explicit: independent witness lines give the main component; the plane locus has the finite decomposition (6); the remaining divisorial witness degenerations are irreducible and generically transverse. Other quadruples can have different rank-two plane loci or an additional full-dimensional dependent component, so the triple theorem alone cannot replace these checks.
