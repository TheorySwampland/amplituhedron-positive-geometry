# Two phase decomposition of a rank two facet

For $k=2$, a physical facet with two separated adjacent pairs has a simple dense decomposition into consecutive-four facets on smaller external configurations. The two phases need not both have full dimension. This reduces the nonconsecutive-facet question to a closure and gluing question; it does not itself prove positive geometry of their union.

Status: elementary derivation, 2026-11-15; awaiting independent review.

## Setup

After a twisted cyclic rotation, write a physical support as

\[
I=\{1,2,j,j+1\},\qquad 3\leq j\leq n-1.
\]

Let the two complementary gaps be

\[
G=\{3,\ldots,j-1\},\qquad
H=\{j+2,\ldots,n\}.
\]

Write $D_I$ for the corresponding Schubert divisor in $\operatorname{Gr}(2,6)$. Work first at a point of its positive region where $Y\cap L_I$ has dimension one and all four coefficients of this line in the external basis $Z_I$ are nonzero. This is the relevant dense incidence locus of any full-dimensional positive facet component.

By the physical incidence-rank identity, every nonnegative source lift has a row representative

\[
C=\begin{pmatrix}u\\ b\end{pmatrix},
\qquad
u=(u_1,u_2,0,\ldots,0,u_j,u_{j+1},0,\ldots,0),
\]

with all four displayed coefficients nonzero and with outside columns of rank one. Normalize the row orientation so that $u_1>0$.

## Positivity selects one gap

If some $b_s\ne0$ for $s\in G$, positivity of the ordered minors with labels $1,2,j,j+1$ gives

\[
b_s>0,\qquad u_2>0,\qquad u_j<0,\qquad u_{j+1}<0.
\]

For any $t\in H$, the minors with labels 1 and $j$ then force both $b_t\geq0$ and $b_t\leq0$, so $b_t=0$. Thus all source columns in $H$ vanish.

If instead some $b_t\ne0$ for $t\in H$, the same minors give

\[
b_t>0,\qquad u_2>0,\qquad u_j>0,\qquad u_{j+1}>0,
\]

and all columns in $G$ vanish. Since the outside block has rank one, at least one gap has a nonzero coefficient. Therefore exactly one of these two alternatives holds on the dense incidence locus.

## Consecutive configurations

In the $H$-supported phase, delete the zero columns in $G$. The four labels of $I$ become the first four consecutive labels. The resulting external configuration has

\[
n_H=4+|H|=n-j+3
\]

rows, and all its ordered maximal minors are positive whenever $n_H\geq6$. This phase is the dense positive part of its consecutive-four facet.

In the $G$-supported phase, delete the zero columns in $H$ and rotate the cyclic order to start at $j$. Apply the usual signs $(-1)^{k-1}=-1$ to source columns crossing the cut, and the matching signs $(-1)^{k+3}=-1$ to external rows. The four supported coefficients then acquire a common sign, and the support is consecutive. This configuration has

\[
n_G=4+|G|=j+1
\]

rows. It gives the second consecutive-four facet whenever $n_G\geq6$.

The correspondence in either direction is exact on the indicated dense phase: inserting zero columns recovers a nonnegative source lift, while deleting them preserves the ordered nonnegative minors. This is a statement about positive regions and their maps, not just about complex varieties.

## Dimension and regularization

A gap of size at least two supplies a full seven-dimensional phase. Its consecutive-four incidence description has a three-dimensional positive line parameter and a four-dimensional polytope fiber. A gap of size zero or one does not: the surviving source has at most five nonloop columns, and its image has dimension at most six.

Taking closures of the full-dimensional phases therefore gives the actual regularized positive facet on $D_I$. The exceptional loci where a supported coefficient vanishes or the incidence rank rises cannot create another seven-dimensional component. Lower-dimensional positive points can still lie on the ambient hypersurface outside this facet region, as [the noninterval example](boundary-regularization.md) demonstrates.

Consequently:

* For $n=6$, separated supports with gap sizes $(1,1)$ do not give actual facets.
* For $n=7$, a nonconsecutive physical support has gap sizes $(1,2)$, up to rotation. Exactly one phase is full-dimensional; it is a consecutive-four facet with six surviving labels, hence a positroid positive geometry under an ambient isomorphism.
* For $n=8$, the new symmetric case has gap sizes $(2,2)$. Its facet region is the union of two seven-dimensional positive-Grassmannian facet images. The $(1,3)$ case reduces to a consecutive-four facet on seven labels.

These statements concern regularized facet regions; they do not replace them by the whole set $D_I(\mathbb R)\cap\mathcal A$.

## Gluing issue

On the rank-one incidence chart, the two phases have projective supported-line sign patterns

\[
(+,+,+,+),\qquad (+,+,-,-).
\]

Their closed line regions can meet only when one complete adjacent pair of coefficients vanishes. Thus their contact has base dimension at most one rather than three, and target dimension at most five. The higher-incidence locus $Y\subset L_I$ has dimension four. The two seven-dimensional phases therefore do not share a six-dimensional real interior boundary.

This observation does not finish recursive positive geometry. Their induced lower boundary pairs can have the same complex closure, and their orientations and canonical forms must be combined according to the boundary definition. A union of positive geometries only guarantees the appropriate pseudo-positive statement without further control of null components and recursive residues.

The symmetric $n=8$ facet with support $\{1,2,5,6\}$ isolates the orientation and residue question using two known positive-Grassmannian images. The subsequent [eight-point proof](eight-point-facet.md) resolves that case for every positive external matrix, and [the generic strict gluing theorem](rank-two-gluing.md) resolves all larger rank-two facets on a common nonempty Zariski-open set.
