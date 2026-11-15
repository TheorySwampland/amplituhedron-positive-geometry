# Positroid pole center and birational projection

Research date: 2026-11-15. The argument below proves that every divisorial pole of a positroid canonical form has a positroid variety as its center on the original source. It consequently rules out new divisorial poles created over the indeterminacy locus of a birational amplituhedron projection. The deduction uses established characteristic-positive theorems; it has not received an independent review. It does not settle the full image positive-geometry conjecture.

## Source theorem

Write $\Pi\subset\operatorname{Gr}_{\mathbb C}(k,n)$ for a positive-dimensional positroid variety and $D_\Pi$ for the reduced union of its codimension-one positroid boundaries.

The relevant established inputs are:

* Knutson–Lam–Speyer, [*Projections of Richardson Varieties*, arXiv:1008.3939v2](https://arxiv.org/html/1008.3939v2): Corollary 4.7 gives normality; Lemma 5.4 gives $\omega_\Pi\simeq\mathcal O_\Pi(-D_\Pi)$; Theorem 5.1 classifies the subvarieties compatibly split by the standard splitting of $G/P$ as projected Richardson varieties. In a Grassmannian these are positroid varieties. The splitting restricts to each such variety. Lemma 5.2 identifies its splitting divisor as $(p-1)D_\Pi$.
* Kumar–Schwede, [*Richardson Varieties Have Kawamata Log Terminal Singularities*, arXiv:1203.6126v2](https://arxiv.org/html/1203.6126v2): the general Proposition 5.5 makes a normal variety with compatibly split reduced boundary a sharply $F$-pure pair. Theorem 5.7, quoting Hara–Watanabe, passes from these reductions to log canonicity in characteristic zero. Their main KLT theorem uses a different boundary with coefficients below one; that main theorem is not being substituted for the reduced-boundary assertion.
* Schwede, [*Centers of F-purity*, arXiv:0807.1654v4](https://arxiv.org/html/0807.1654v4): Theorem 6.8 says that a characteristic-zero center of log canonicity for a pair with $K_X+\Delta$ rationally Cartier reduces generically to a uniformly $(X_p,\Delta_p)$-compatible ideal. This is the needed direction of the comparison. No conjectural converse from log canonicity to dense $F$-pure type is used.

The pair $(\Pi,D_\Pi)$ satisfies the Cartier hypothesis: choose a nonzero rational top form $\Omega_\Pi$ with divisor $-D_\Pi$, so $K_\Pi+D_\Pi=0$ as an actual Cartier divisor. The positive-Grassmannian canonical form is such a form. Indeed, its simple boundary poles and lack of other poles put it in

$$
H^0\bigl(\Pi,\omega_\Pi(D_\Pi)\bigr)
\simeq H^0(\Pi,\mathcal O_\Pi)=\mathbb C,
$$

where divisorial twists are understood reflexively. Thus any nonzero canonical form spans this space and has no zero divisor. Its normalization by oriented residues affects only the scalar.

## Pole center theorem

**Theorem.** Let $v$ be a divisorial valuation of $\mathbb C(\Pi)$, and let $c_\Pi(v)$ be its center on the projective variety $\Pi$. If $\operatorname{ord}_v(\Omega_\Pi)<0$, then

$$
\operatorname{ord}_v(\Omega_\Pi)=-1,
\qquad
c_\Pi(v)\text{ is a proper positroid subvariety of }\Pi.
$$

**Proof.** First, the restricted standard splitting compatibly splits the reduced divisor $D_\Pi$ in every positive characteristic. Normality and the cited Proposition 5.5 make these pairs sharply $F$-pure. Since $K_\Pi+D_\Pi=0$, the cited Hara–Watanabe implication proves that $(\Pi,D_\Pi)$ is log canonical over $\mathbb C$.

On any smooth model on which $v$ is represented by a prime divisor $E$, use the pullback of $\Omega_\Pi$ to choose the canonical divisor. Then the discrepancy is

$$
a(E;\Pi,D_\Pi)=\operatorname{ord}_E(\Omega_\Pi),
$$

because the pullback of $K_\Pi+D_\Pi$ is zero. Log canonicity and integrality show that a negative order is exactly $-1$. Its center $W=c_\Pi(v)$ is therefore a log canonical center.

Spread out the varieties, the divisor, and a model extracting $E$ over an integral finitely generated ring $A\subset\mathbb C$. Shrink $\operatorname{Spec}A$ so the relevant fibers of $W$ are geometrically integral and flat. Schwede's Theorem 6.8 says that on a dense open set of reductions, the ideal of $W_s$ is uniformly compatible with the pair $(\Pi_s,D_{\Pi_s})$.

The standard splitting induced on $\Pi_s$ corresponds precisely to that pair. To see why its divisor cannot have an extra component, apply KLS Lemma 5.2: it already compatibly splits the anticanonical divisor $D_{\Pi_s}$, so its section has divisor exactly $(p-1)D_{\Pi_s}$. Uniform pair compatibility therefore implies compatibility with this particular induced splitting.

Compatibility lifts through the quotient defining $\Pi_s$ in the Grassmannian. Explicitly, if $I_\Pi$ is preserved by the ambient splitting $\phi$ and $J/I_\Pi$ is preserved by its induced map, then $\phi(J)\subset J$. Hence $W_s$ is compatibly split by the ambient standard splitting. KLS Theorem 5.1 implies that $W_s$ is a positroid variety.

There are only finitely many positroid varieties for fixed $(k,n)$, all with their standard integral models. The flat projective family $W_A$ defines a morphism to the corresponding Grassmannian Hilbert scheme. On a dense set of closed fibers its Hilbert point lies among the finitely many constant positroid sections. That finite union is closed, so it contains the generic Hilbert point as well. Since the base is integral, the generic fiber is one of those positroid varieties. Base change back to $\mathbb C$ gives $W=\Pi'$ for a positroid subvariety $\Pi'\subsetneq\Pi$.

This proves the theorem. In particular, the classification of the pole center is supplied by Theorem 6.8 together with the splitting classification, not by log canonicity alone.

Only the inclusion “every log canonical center is a positroid” is needed here. A converse identifying every proper positroid as a log canonical center is not asserted or used.

## Projection theorem

**Theorem.** Let $f:\Pi\dashrightarrow Y$ be a birational map to a normal projective variety of the same dimension $d$. Suppose $f$ is defined at the generic point of every positroid subvariety of $\Pi$. Let $\eta$ be the rational top form on $Y$ identified with $\Omega_\Pi$ through the birational function-field isomorphism. Then the prime divisors on which $\eta$ has poles are exactly the closures of the dimension-preserving images of codimension-one positroid boundary varieties of $\Pi$. All these poles are simple. For each such boundary $B$ and image divisor $F$, the map $B\dashrightarrow F$ is birational and identifies

$$
\operatorname{Res}_F\eta
\quad\text{with}\quad
\operatorname{Res}_B\Omega_\Pi=\Omega_B
$$

with the chosen residue convention and induced orientation.

**Proof.** A target prime divisor $F$ determines a divisorial valuation $v_F$ of the common function field. If $\eta$ has a pole there, the pole-center theorem says its source center is a positroid variety $B$. By hypothesis $f$ is regular near the generic point of $B$. On a common resolution, the map to $Y$ therefore factors through $B$ at the generic point of the valuation divisor. Its image is dense in $F$, giving

$$
d-1=\dim F\leq\dim B\leq d-1.
$$

Thus $B$ is a codimension-one source boundary, and its image is dense in $F$. Normality makes the local rings at the two generic divisors discrete valuation rings. They have the same fraction field and one dominates the other, hence they are equal. Their residue fields and valuations consequently agree. This proves birationality on the boundary, equality of residues, and simple pole order.

Conversely, if a source boundary divisor $B$ maps dominantly to a target divisor $F$, the same discrete-valuation-ring argument identifies their orders. Since $\Omega_\Pi$ has order $-1$ along $B$, the target form has order $-1$ along $F$.

The proof also excludes a pole arising over the indeterminacy locus: its source center would have to be an entire positroid subvariety contained in that locus, contrary to the hypothesis.

## Application to the amplituhedron map

Let $Z$ have positive ordered maximal minors, and let $\Phi_Z$ be its amplituhedron map. It is defined at every point of $\operatorname{Gr}_{\geq0}(k,n)$. Every positroid variety contains its nonempty positive cell, so no positroid variety is contained in the complex indeterminacy locus. Consequently the generic-definition hypothesis of the projection theorem holds for $\Phi_Z|_\Pi$.

Whenever this restriction is birational onto its image, the theorem applies to the normalization of the image closure. The rational map lifts to the normalization on its domain of definition because that domain is normal and the morphism is dominant. For a full-dimensional birational BCFW cell, the target is the smooth Grassmannian itself. Its candidate form therefore has no poles other than images of noncollapsed source facets, and its first residues are the corresponding source boundary forms through birational identifications.

This is an algebraic no-new-pole statement. It does not identify every recursively regularized real image boundary, establish normality of arbitrary lower image varieties, prove their uniqueness axiom under the prescribed singular-boundary convention, or prove cancellation between different BCFW terms. A source-facet image must still be matched to the appropriate real boundary region before its residue is declared the canonical form of that target boundary pair. Those are the remaining tasks; merely calling the projected form logarithmic would not address them.
