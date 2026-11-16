# Hyperplane section through a fixed subspace

Date: 2026-11-15. Status: current general derivation, independent review pending. This note extracts a reusable normality argument from the new incidence models. It does not claim rational singularities or positive geometry from a normal section alone.

## Normality criterion

Let $E$ have dimension $k+4$, let $G=\operatorname{Gr}(k,E)$, and fix a subspace $C\subset E$ of dimension $1\leq c\leq3$. Write

$$
\mathcal P=\operatorname{Gr}(4-c,E/C),\qquad
D_T=\{Y\in G:Y\cap T\ne0\},\quad C\subset T,\ \dim T=4.
$$

Let $M\subset G$ be an integral, normal, Cohen–Macaulay projective variety of dimension $d\geq2$. Assume:

* The base locus $B=\{Y\in M:Y\cap C\ne0\}$ has dimension at most $d-2$.
* $H^1(M,\mathcal O_M(-1))=0$.
* For each $(d-2)$-dimensional component $B_i$ of B, its generic point is smooth on M, and the differential of $D_T|_M$ there is nonzero for general T.

Then a general section $X_T=M\cap D_T$ is integral, normal, and Cohen–Macaulay of dimension $d-1$.

The last hypothesis is vacuous if $\dim B\leq d-3$. Nonvanishing of the indicated differential may be certified by one pair $(Y,T)$ in a dense open subset of each $B_i\times\mathcal P$; it is an open condition. A point on a smaller special stratum does not suffice to certify the generic point of another component.

## Proof away from the base

For $Y\notin B$, the image $\bar Y\subset E/C$ is a k-plane. Its intersection with $T/C$ is the usual Schubert divisor condition in $\mathcal P$. Thus the family has no base point outside B. In particular a general $D_T$ does not contain M, and its restriction is a Cartier divisor. Its scheme is Cohen–Macaulay and pure of dimension $d-1$.

The universal incidence over $M\setminus B$ has the following dimension bounds.

* Over $\operatorname{Sing}(M)\setminus B$, its dimension is at most $(d-2)+(\dim\mathcal P-1)$. A general parameter section therefore meets that locus in dimension at most $d-3$.
* The parameter locus $\dim(\bar Y\cap T/C)\geq2$ has codimension four. When one of the two dimensions is less than two, this locus is empty. Consequently a general section meets it in dimension at most $d-4$.
* Over the smooth locus of M, where the intersection has dimension one, the universal incidence is smooth. Indeed its projection to M is locally the smooth rank-one-kernel stratum of a Schubert divisor, after choosing local frames for $\bar Y$ and its quotient. In characteristic zero its generic fiber over $\mathcal P$ is smooth, and shrinking $\mathcal P$ makes every fiber in this open incidence smooth.

Therefore $X_T$ is smooth outside B except on a set of dimension at most $d-3$. Every component has its generic point outside B, so it is generically reduced. Cohen–Macaulayness excludes embedded associated primes, and hence $X_T$ is reduced.

The components of B with dimension less than $d-2$ do not contain codimension-one points of $X_T$. Along each remaining component, the last hypothesis makes $X_T$ smooth at its generic point. Thus $X_T$ satisfies $R_1$ everywhere. Its Cohen–Macaulay property supplies $S_2$, and it is normal.

Finally, the sequence

$$
0\longrightarrow\mathcal O_M(-1)\longrightarrow\mathcal O_M
\longrightarrow\mathcal O_{X_T}\longrightarrow0
$$

and the stated $H^1$ vanishing give $H^0(X_T,\mathcal O_{X_T})=\mathbb C$: M is integral projective and a negative ample line bundle has no section. Thus $X_T$ is connected. A normal scheme has disjoint irreducible components, so connectedness proves that $X_T$ is integral. This avoids an additional witness-stratum irreducibility calculation when the cohomology hypothesis is available.

## Linked Grassmannian component

There is a uniform source of the required cohomology. Let $k\geq2$, and suppose a reduced complete intersection Z of k Plücker hyperplanes in $G=\operatorname{Gr}(k,k+4)$ decomposes as

$$
Z=R\cup M,\qquad R=\operatorname{Gr}(k,H),\quad \dim H=k+3,
$$

with R and M linked Cohen–Macaulay components. Assume M is integral; normality is needed only for later use of the section criterion. The canonical bundles are

$$
\omega_Z=\mathcal O_Z(-4),\qquad
\omega_R=\mathcal O_R(-(k+3)).
$$

The linkage ideal is therefore $\mathcal I_{M/Z}=\mathcal O_R(-(k-1))$, and

$$
0\longrightarrow\mathcal O_R(-(k-1))
\longrightarrow\mathcal O_Z\longrightarrow\mathcal O_M\longrightarrow0.
\tag{1}
$$

The Grassmannian G has index $k+4$. Its negative Plücker line bundles $\mathcal O_G(-a)$ are acyclic for $1\leq a\leq k+3$. Similarly the index of R is $k+3$, so $\mathcal O_R(-a)$ is acyclic for $1\leq a\leq k+2$. Applying the Koszul resolution of Z and (1), including twists, gives

$$
H^i(M,\mathcal O_M)=0\quad(i>0),\qquad
H^i(M,\mathcal O_M(-j))=0\quad(i\geq0,\ 1\leq j\leq3).
\tag{2}
$$

The numerical bound is exact for this argument: the most negative term of the twisted Koszul resolution is $\mathcal O_G(-(k+j))$, and the term on R is $\mathcal O_R(-(k-1+j))$. Both remain in their acyclic index ranges when $j\leq3$.

If $X\subset M$ is cut out by a regular sequence of $s\leq3$ Plücker hyperplanes and has positive dimension, its Koszul resolution and (2) imply

$$
H^i(X,\mathcal O_X)=0\quad(i>0),\qquad H^0(X,\mathcal O_X)=\mathbb C.
$$

Serre duality for the Cohen–Macaulay scheme X gives $H^0(X,\omega_X)=0$. If X is reduced, the same vanishing holds for each normal Cohen–Macaulay component of the same dimension: its dualizing sheaf identifies with $\operatorname{Hom}_X(\mathcal O_{X_i},\omega_X)$ and injects into $\omega_X$.

The three-cut bound is a sufficient bound from this cohomology calculation. No failure of vanishing for four cuts is inferred.

## Use and scope

The [center-one nine-point model](nine-middle-center-one.md) has $k=3$, a six-span residual M, and a one-dimensional C. Its explicit fixed-base calculation supplies the differential hypothesis above. More generally, the criterion separates three genuinely different requirements: a normal ambient component, sufficient control of the fixed base, and section cohomology. It does not treat a constrained family of incidence hyperplanes as the full Plücker linear system, and it does not use a base-point-free Bertini statement on the fixed base.

The conclusion concerns a nonempty Zariski-open subset of the parameter space. For a source-image application one must additionally prove that the external-data map dominates that parameter space, and identify the irreducible image with the resulting section by containment and dimension. These are separate obligations; positivity alone does not establish that dominance.
