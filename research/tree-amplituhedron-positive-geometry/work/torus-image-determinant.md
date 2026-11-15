# An excess component in the torus image determinant

Date: 2026-11-15. Status: a failed shortcut with an explicit dimension obstruction; independent review pending. This concerns a possible normality approach for the remaining seven-dimensional rank-three images. It does not contradict their normality.

## Proposed determinant

Let $A$ be a fixed real $3\times8$ matrix whose row space has a connected rank-three positroid, and suppose its positroid variety $\Pi$ is the closure of its diagonal-torus orbit. Then $\dim\Pi=7$. The five-direction configuration with two three-point lines is a relevant example: its projective realization has no moduli.

Fix a full-support kernel line $K\subset\mathbb C^8$, and identify a target $Y\in\operatorname{Gr}(3,7)$ with its four-dimensional inverse image $H_Y\subset\mathbb C^8$. On an affine Grassmann chart choose a matrix $N_Y$ whose four columns span $H_Y^\perp$. The condition

$$
\operatorname{rowspan}(A\operatorname{diag}(w))\subset H_Y
$$

is the homogeneous linear system

$$
A\operatorname{diag}(w)N_Y=0.
\tag{1}
$$

Flattening (1) gives a $12\times8$ coefficient matrix $M(Y)$ in the eight unknowns $w_i$. On the dense coordinate torus, its solutions describe the desired image. If that image is birational, it has dimension seven in the twelve-dimensional target Grassmannian.

One might therefore try to use the maximal minors of $M(Y)$ and the expected codimension $12-8+1=5$ to prove that the image is Cohen–Macaulay. The unsaturated determinant does not have that expected codimension.

## Explicit excess locus

Fix any original label $i$. If

$$
Y\supset\mathbb C Z_i,
$$

then $e_i\in H_Y$. Taking $w=e_i$ in (1) gives a nonzero solution: every row of $A\operatorname{diag}(e_i)$ is a multiple of $e_i$. These rank-one matrices do not represent points of $\operatorname{Gr}(3,8)$, but the linear system alone does not exclude them.

Consequently the maximal-minor zero set contains

$$
\{Y:Z_i\in Y\}\cong\operatorname{Gr}(2,6),
$$

which has dimension eight. This is already larger than the seven-dimensional torus image. The determinant ideal therefore has codimension at most four, rather than the expected five. In particular its entire zero set cannot be identified with the desired image, and the expected-height determinantal resolution cannot be applied to it as written.

Parallel blocks yield further degenerate-weight loci of the same kind. A valid approach must retain the main torus component, using an appropriate saturation or an incidence resolution that controls these rank-deficient weight solutions, and must establish depth for that actual component. The normality of the source toric variety does not perform this elimination automatically.

The [completed-graph theorem](corank-one-normality-route.md) already supplies $R_1$ for the genuine image. The unsolved requirement remains $S_2$ for its main component; the calculation above explains why the most immediate maximal-minor shortcut does not supply it.
