# Obstruction to the mixed-phase eight-row cover

Date: 2026-11-15. Status: exact counterexample and complete positive-fiber calculation; independent review pending. The counterexample concerns a proposed cover by balanced eight-row phase images. It is not a counterexample to positive geometry of the larger phase or amplituhedron.

## Result

The closed mixed rank-three phase with gap ranks $(1,1)$ is **not**, in general, covered by the known eight-row balanced pieces obtained by retaining the four physical support labels and at most two labels from each gap.

The obstruction already occurs at nine points with

$$
I=\{1,2,5,6\},\qquad G=\{3,4\},\qquad H=\{7,8,9\}.
$$

The fixed-target positive fiber in the example below is an interval whose endpoints retain all nine source labels. The endpoints occur on cyclic core-minor boundaries before any gap coefficient can vanish. Thus positivity of the four anchor columns obstructs the proposed sparse-gap selection.

## Exact data

Use the strictly positive Vandermonde external matrix

$$
Z_i=(1,i,i^2,i^3,i^4,i^5,i^6),\qquad i=1,\ldots,9,
$$

and the source

$$
C=\begin{pmatrix}
1&1&1&1&1&1&1&1&1\\
1&2&3&3&4&5&6&6&6\\
1&4&9&9&16&25&36&36&36
\end{pmatrix}.
\tag{1}
$$

Every ordered seven-minor of Z is positive by the Vandermonde formula. The matrix C is obtained by positively splitting the third and sixth columns of the strictly positive moment-curve core on parameters $1,2,3,4,5,6$. Thus it lies in the dense positive mixed source cell with $r(C_{34})=r(C_{789})=1$. Put $Y=CZ$.

The source row combination defined by the quadratic $(t-3)(t-6)$ is supported on I with coefficients $(10,4,-2,-2)$. Consequently $Y\cap L_I$ is a line with all four supported coordinates nonzero. The annihilator of $Y+L_I$ can be normalized as

$$
\eta=\left(1800,-\frac{28620}{7},3370,-\frac{9249}{7},265,-\frac{183}{7},1\right)^\mathsf T.
$$

Its exterior evaluations, in the order $3,4,7,8,9$, are

$$
\left(\frac{216}{7},-\frac{216}{7},-360,-792,1152\right).
\tag{2}
$$

These are all nonzero and have one sign change in each gap, as in [the strict mixed-phase dual classification](rank-three-phase-variation.md#exact-strict-dual-image). The G block must therefore use both labels 3 and 4 with equal positive weights. An H block supported on at most two labels can only use $79$ or $89$: the pair $78$ has evaluations of the same sign, and a singleton cannot annihilate $\eta$.

## Failure of both eight-row choices

Up to positive rescaling, the two possible effective exterior rows are

$$
g=Z_3+Z_4,\qquad
h_{79}=16Z_7+5Z_9,\qquad
h_{89}=16Z_8+11Z_9.
$$

For either choice, the six-row frame

$$
W=(Z_1,Z_2,g,Z_5,Z_6,h)
$$

is independent and spans $Y+L_I$. There is therefore a unique compressed core matrix K satisfying $KW=Y$. Its row space must be nonnegative if an eight-row balanced lift exists, since splitting either gap column uses positive weights.

The two candidate cores have minors of both signs:

| H support | Negative core minor | Positive core minor |
| --- | --- | --- |
| $79$ | $\Delta_{123}(K)=-276/13$ | $\Delta_{124}(K)=612/13$ |
| $89$ | $\Delta_{124}(K)=-324/35$ | $\Delta_{123}(K)=372/35$ |

Here core labels are ordered $(1,2,G,5,6,H)$. A row-orientation change reverses all signs together and cannot remove this obstruction. Therefore neither candidate is a nonnegative core.

This excludes every allowed eight-row balanced piece, including its full closed boundary. Allowing fewer than two nonzero labels in either gap cannot help because every exterior evaluation in (2) is nonzero. An outer rank allocation on such a selected configuration would require a rank-two matrix on a two-label gap to annihilate its nonzero evaluation vector, which is impossible. Thus a different allocation on the same selected eight labels cannot supply the missing point either.

## Complete positive fiber

The full source fiber explains the obstruction more precisely. Normalize the H weights so that their first two coefficients sum to 16. Equation (2) then forces the effective H row to be

$$
h(s)=16(1-s)Z_7+16sZ_8+(5+6s)Z_9,
\qquad 0\leq s\leq1.
\tag{3}
$$

The original source corresponds to $s=1/2$, with $h(1/2)=8(Z_7+Z_8+Z_9)$. The unique compressed core for this frame is

$$
K(s)=\frac{(1-s)A_0+sA_1}{13+22s},
$$

where

$$
A_0=\begin{pmatrix}
12&18&6&48&-36&3\\
7&56&-3&262&-229&18\\
-23&232&-135&1468&-1439&108
\end{pmatrix},
\quad
A_1=\begin{pmatrix}
36&30&42&0&84&3\\
41&40&147&-70&469&18\\
71&-40&567&-700&2639&108
\end{pmatrix}.
$$

All twenty core three-minors are affine functions of s divided by $13+22s$. Their simultaneous nonnegativity is exactly

$$
\boxed{\frac{41}{90}\leq s\leq\frac{49}{90}}.
\tag{4}
$$

The active endpoint minors are

$$
\Delta_{345}(K(s))=\frac{12(90s-41)}{22s+13},\qquad
\Delta_{234}(K(s))=\frac{12(49-90s)}{22s+13}.
$$

All H weights in (3) are strictly positive throughout (4), as are the two G weights. Every core column is nonzero at both endpoints. Thus the entire positive fiber uses all nine labels; its two endpoint source cells are internal core-minor degenerations, not original-loop cells. The putative eight-row choices are $s=0$ and $s=1$, and both lie outside the feasible interval.

Equations (2)–(3) parameterize every possible positive mixed lift of Y: the G ratio is forced, the H weights have the single remaining projective parameter s, and the six-row frame uniquely determines the core. Consequently (4) is the complete positive fiber, rather than a restricted one-parameter search.

## Reproduction and implication

The exact calculation is retained in [rank-three-eight-row-cover.py](rank-three-eight-row-cover.py). Run from the research unit with

~~~sh
uv run --with sympy==1.14.0 work/rank-three-eight-row-cover.py
~~~

It constructs Z, C, Y and $\eta$, solves the frame identity, evaluates all twenty minors, and derives the two endpoints of (4). All arithmetic is rational. The negative and positive witness minors are strict, so this failure persists under small positive perturbations of the source and external data. In particular it is not caused by a zero external minor or an isolated singular specialization.

The example rules out a direct reduction of every larger mixed phase to a union of eight-row balanced pieces based only on gap-weight sparsity. A valid finite decomposition must also allow source sections where core minors vanish, or use another construction that preserves the anchor positivity inequalities.
