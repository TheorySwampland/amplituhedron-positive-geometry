# Three divisor irreducibility

Date: 2026-11-15. Status: current uniform derivation, independent review pending. Three four-plane incidence divisors have a reduced irreducible normal complete intersection under the dimension hypotheses below. A witness-incidence argument proves the depth and the codimension-one regularity directly, without requiring a corank-one image presentation. Rational singularities are not inferred from this argument.

## Criterion

Let $k\geq3$, let $E$ have complex dimension $k+4$, and let $A,B,C\subset E$ have dimension four. Suppose

$$
\dim(A\cap B),\ \dim(A\cap C),\ \dim(B\cap C)\leq2,
\qquad \dim(A\cap B\cap C)\leq1,
\qquad s=\dim(A+B+C)\geq7.
\tag{1}
$$

For $T=A,B,C$, put $D_T=\{Y\in\operatorname{Gr}(k,E):Y\cap T\ne0\}$. Then the scheme intersection

$$
X=D_A\cap D_B\cap D_C
\tag{2}
$$

is reduced, irreducible, normal, and a local complete intersection of dimension $4k-3$. In particular it is Cohen–Macaulay.

If a positroid source under any projection has an image closure of dimension $4k-3$ contained in (2), its image is all of X. The normality conclusion then applies without an external-corank restriction. In the earlier corank-one applications, the [completed-graph image theorem](corank-one-normality-route.md) provides an alternative $R_1$ input.

This is a complex image statement. The actual positive boundary region remains its specified compact source image, not a raw real incidence intersection.

## Independent witness component

Choose lines $a\subset A$, $b\subset B$, and $c\subset C$. On the open set where they are independent, their sum has dimension three. The k-planes containing their sum form $\operatorname{Gr}(k-3,E/(a+b+c))$, of dimension $4(k-3)$. The independent-witness incidence is thus irreducible of dimension

$$
3+3+3+4(k-3)=4k-3.
\tag{3}
$$

There is a nonempty open set on which all three target intersections are exactly the chosen lines. First choose the lines so their three-plane T meets each of A,B,C in dimension one. Modulo A, the images of B and C each have dimension at least two by (1); a generic pair of their lines is independent. This gives $T\cap A=a$. The corresponding conditions for B and C are also nonempty open conditions in the irreducible product of line spaces, so they hold simultaneously.

For such T, each image $(A+T)/T$ has dimension three in the $(k+1)$-space $E/T$. A general $(k-3)$-plane avoids all three of these subspaces, since $(k-3)+3<k+1$. Its inverse image Y therefore has precisely the chosen witness lines. The incidence map is one-to-one on this open set.

Its image closure M is consequently irreducible of dimension $4k-3$.

## Dependent witness locus

Every point of (2) has a triple of witness lines. A dependent triple falls into one of three cases.

If exactly two lines coincide, say $a=b$, put $d_{AB}=\dim(A\cap B)$. The common line has at most $d_{AB}-1$ parameters, the C line at most three, and the k-planes containing their two-plane have dimension $4(k-2)$. The image dimension is at most

$$
(d_{AB}-1)+3+4(k-2)
=4k+d_{AB}-6\leq4k-4.
\tag{4}
$$

The reflected cases have the same bound. An empty line space simply omits that case.

If all three lines coincide, put $t=\dim(A\cap B\cap C)$. The image dimension is at most

$$
(t-1)+4(k-1)=4k+t-5\leq4k-4.
\tag{5}
$$

Finally, three distinct dependent lines span a two-plane. They admit nonzero vector representatives with $a+b+c=0$, so their parameter space is dominated by an open subset of

$$
\mathbb P\ker(A\oplus B\oplus C\longrightarrow E).
$$

The kernel has vector-space dimension $12-s$. Choosing a k-plane containing the associated two-plane therefore gives image dimension at most

$$
(11-s)+4(k-2)=4k+3-s\leq4k-4.
\tag{6}
$$

Only an upper bound is needed; injectivity of the relation parametrization is unnecessary.

## Scheme consequence

The union of all dependent-witness images has dimension at most $4k-4$. Every point outside it belongs to M. The intersection (2) is cut out by three Cartier equations in a smooth $4k$-fold, so every irreducible component has dimension at least $4k-3$. There is no further component supported on the smaller dependent locus.

Thus X has irreducible support M and codimension three. Its three equations form a regular sequence. It is a local complete intersection, with no embedded associated component.

At a smooth point of $D_A$ with $Y\cap A=a$, the nonzero conormal is

$$
a\otimes\alpha_A\in Y\otimes(E/Y)^*,
\tag{7}
$$

where $\alpha_A$ annihilates the three-dimensional image $(A+Y)/Y$. This is the derivative of the determinant defining $D_A$.

On the independent-witness open set, the three vectors a,b,c are independent in Y. Their conormal tensors are independent: apply a functional on Y selecting one witness vector. Hence the three divisors meet transversely there, and X is generically reduced.

A Cohen–Macaulay scheme with no embedded components and generically reduced irreducible support is reduced. This proves the reduced complete-intersection assertion. The next argument supplies $R_1$ intrinsically.

## Codimension-one regularity

Write $d=4k-3=\dim X$. We prove that the singular locus of X has dimension at most $d-2$.

### A singular individual divisor

The singular locus of $D_A$ is $\dim(Y\cap A)\geq2$. Choose a plane $P\subset Y\cap A$ and witness lines $b\subset Y\cap B$, $c\subset Y\cap C$. Their span has dimension two, three, or four.

If it has dimension four, choosing P,b,c gives at most $4+3+3=10$ parameters. The k-planes containing that four-plane have dimension $4(k-4)$, so the image dimension is at most $4k-6$. For $k=3$ this case is empty.

If their span has dimension three and one line, say b, belongs to P, then b is a line in $A\cap B$, with at most one parameter. A two-plane in A containing it has two further parameters, and c has three. Adding the $4(k-3)$ parameters for Y again gives at most $4k-6$.

If both lines lie outside P but the span still has dimension three, choose vector representatives with $b+c=a\in P\subset A$. When $a\ne0$, the pair $(b,c)$ is parametrized projectively by the kernel of $B\oplus C\to E/A$, of dimension $11-s$. A two-plane in A containing a has two parameters. Adding $4(k-3)$ for Y gives at most $4k+1-s\leq4k-6$. When $a=0$, the common projective line lies in $B\cap C$ and has at most one parameter; arbitrary P has four. This gives the smaller bound $4k-7$.

If the span has dimension two, P meets both $A\cap B$ and $A\cap C$. The family of such P in $\operatorname{Gr}(2,A)$ has dimension at most two. If either intersection is a line, P must contain that line. If both are two-planes, they are distinct by the common-intersection hypothesis, and give two distinct irreducible Schubert divisors in $\operatorname{Gr}(2,4)$. Their intersection has dimension two. Adding $4(k-2)$ for Y gives at most $4k-6$.

Thus

$$
\dim\bigl(X\cap\operatorname{Sing}D_A\bigr)\leq4k-6,
\tag{8}
$$

and likewise for B,C. These loci cannot supply a codimension-one singularity of X.

### Coincident pair of witnesses

Away from (8), every witness line and annihilator in (7) is unique. If only $a=b$, with c independent, the three conormals are dependent precisely when $\alpha_A$ and $\alpha_B$ are proportional. This is equivalent to $Y+(A+B)$ lying in a hyperplane.

When $\dim(A\cap B)\leq1$, (4) already bounds the entire locus by $d-2$. The only possible codimension-one case is $\dim(A\cap B)=2$, so $A+B$ has dimension six. The pair-coincidence incidence is irreducible. Since $s\geq7$, a generic C witness lies outside $A+B$. A generic Y containing this line and a generic line of $A\cap B$ satisfies $Y+(A+B)=E$: modulo their two-plane, a general $(k-2)$-plane meets the projected five-space in the minimal dimension one. It can simultaneously avoid the three projected divisor subspaces and thus retain the individual rank-one incidences. These are nonempty open conditions.

The pair-coincidence locus is consequently generically transverse. Its nontransverse closed subset has dimension at most $d-2$.

### Three coincident witnesses

The only possible codimension-one case has $A\cap B\cap C$ a fixed line a. Quotient by that line. The three resulting spaces $A',B',C'$ have dimension three and pairwise intersections of dimension at most one in $E'=E/a$, of dimension $k+3$.

There is a rank-four map $q:E'\to\mathbb C^4$ whose restrictions to $A',B',C'$ have rank three, with three independent annihilating row functionals. To construct it, choose

$$
\alpha_A\in(A')^\perp,\quad
\alpha_B\in(B')^\perp,\quad
\alpha_C\in(C')^\perp,
$$

and a fourth arbitrary row $\beta$. Each annihilator space has dimension k, so independence of the first three rows is a nonempty open condition. For example, the restrictions of $(B')^\perp$ and $(C')^\perp$ to $A'$ each have dimension at least two. Their two rows can therefore be chosen independently on $A'$, and $\beta$ completes them to rank three there. The corresponding rank conditions on B' and C' are also nonempty open conditions. Their parameter space is a product of vector spaces and is irreducible, so all these conditions, together with rank four of q, hold simultaneously.

Take $Y/a=\ker q$. This gives a point of the triple-coincidence locus where the three conormals are independent. That locus is an open part of the irreducible Grassmannian of Y containing a; its nontransverse subset has dimension at most $d-2$.

### Three distinct dependent witnesses

Write $c=a+b$ after rescaling. The three tensors in (7) are dependent exactly when all three $\alpha$'s are proportional. Such a covector annihilates $Y+(A+B+C)$.

If $s\geq8$, bound (6) already gives dimension at most $d-2$. If $s=7$, its relation space is an irreducible projective space, and a generic Y containing a given witness two-plane satisfies $Y+(A+B+C)=E$. Indeed, $E/(A+B+C)$ has dimension $k-3$, while the additional part of Y has dimension $k-2$. Surjecting onto that quotient is a nonempty open condition. On any nonempty locus where the witness two-plane meets each four-space in a line, the condition that Y retains those minimal intersections is also open and nonempty. If that locus is empty, it is already covered by (8).

Thus the possible codimension-one distinct-dependent locus is generically transverse as well. Its singular subset has dimension at most $d-2$.

The independent-witness locus is transverse, and all remaining cases have now been covered. X satisfies $R_1$. Since it is Cohen–Macaulay, Serre's criterion proves normality.

## Canonical-form uniqueness

Each of the three incidence equations is a Plücker hyperplane. Adjunction for the complete intersection gives

$$
\omega_X\simeq\mathcal O_X(-(k+1)H),
$$

because the ambient Grassmannian has canonical class $-(k+4)H$. Consequently $H^0(X,\omega_X)=0$. Normality identifies this dualizing sheaf with the reflexive extension of top forms from the regular locus.

Thus every actual boundary pair with complex ambient X has the required uniqueness of a rational top form once its simple poles and residues are prescribed. This conclusion holds in arbitrary external corank and does not require rational singularities. Existence of the form and the full recursive positive boundary structure remain separate questions.

## Rank-four application

Six models in [rank-four-triple-image.md](rank-four-triple-image.md) satisfy (1). Their source images have dimension thirteen, so each is the whole reduced irreducible triple intersection. This proves their normality without an affine-chart depth calculation.

The remaining two models lie on the excluded dimension patterns. Three four-spaces with a common two-plane have an additional Schubert component, handled by [common-core linkage](rank-four-crossing-linkage.md). Three four-spaces spanning only six dimensions have the dual Schubert component, handled in the triple-image note. Those decompositions require separate proofs.

The criterion is uniform in k and the subspace configuration. It does not assert that every triple incidence intersection is irreducible, or that each component of an arbitrary reducible complete intersection is automatically Cohen–Macaulay.
