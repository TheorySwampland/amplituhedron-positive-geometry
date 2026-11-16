# Cyclic block-product theorem

Date: 2026-11-15. **Current derivation; independent review pending. No novelty or priority claim is made.**

Partition n cyclic labels into k consecutive nonempty blocks $B_i$, with $b_i=|B_i|\leq5$ and $n\geq k+4$. Let $\Pi\subset\operatorname{Gr}(k,n)$ be the direct sum of the k rank-one block sources. For generic positive external data Z, the compact image

$$
Q_Z=\Phi_Z\left(\prod_i\Delta^{b_i-1}\right)
$$

is a positive geometry of dimension $n-k$. The result includes every closed boundary pair and all unit oriented residues. It applies in arbitrary external corank, not just when $n=k+5$.

For example, blocks $4|4|3$ give a rank-three, eleven-point positive geometry. The source has no consecutive parallel block as long as corank plus one, so the earlier single-long-block criterion alone does not cover this example.

## Closed geometry and form

For every positive Z, the source map is injective on the whole compact product. It is locally an isomorphism near its positive points onto the complex image. Thus its positive region has the face structure of the product of simplices. A face chooses a nonempty subset $S_i\subseteq B_i$ in each block; no such face is contracted. There are

$$
\prod_i(2^{b_i}-1)
$$

nonempty labeled faces, including the root. The number of first facets is $\sum_{i:b_i\geq2}b_i$.

Write the recovered supported row on block i as projective coefficients $(a_{i1}:\cdots:a_{ib_i})$. On the rational chart where the last coefficient is nonzero, the canonical form is the transport of

$$
\bigwedge_{i=1}^k\ \bigwedge_{j=1}^{b_i-1}
d\log\frac{a_{ij}}{a_{ib_i}},
$$

with the orientation induced by the ordered source product. The empty factor for a singleton block is one. Each coordinate facet has the corresponding product-face residue with coefficient one.

The supported rows are rationally recovered from Y: they span the kernels of the maps $\mathbb C^{B_i}\to E/Y$. Each kernel has dimension one in a neighborhood of the positive region. Ratios of maximal minors of those maps therefore give explicit rational coordinates for the displayed form.

## Proof and scope

The [interval-span recovery theorem](../work/parallel-block-cover.md) proves injectivity and the closed real statement for every positive Z. Every source face is an exact dual-laminar supported-intersection variety. The [generic shadow theorem](../work/generic-shadow-normality.md) consequently gives normality and rational singularities for all its complex image closures on one common generic external-data set. Birationality to rational products then gives top-form vanishing. The [arbitrary-corank transfer theorem](../work/higher-corank-birational.md) closes the full recursive positive-geometry statement.

The [exact block-fiber calculation](../work/product-block-fiber.md) proves that the bound $b_i\leq5$ is sharp for birationality among these product sources. For arbitrary sizes, the generic fiber dimension is $\sum_i\max(0,b_i-5)$ and the image dimension is $\sum_i\min(b_i-1,4)$. The larger-block positive fibers are products of convex polytopes, and the complex image is smooth near the entire positive region. Full positive geometry of those nonbirational larger-block images remains a separate problem.

This is a uniform family of positroid images. It does not establish the universal positive-geometry assertion for the full amplituhedron.
