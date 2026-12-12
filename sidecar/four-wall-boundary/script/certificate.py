"""Independent exact checks for the two pencils in section 6 and the sample in section 7.

No CAS, project files, network or floating point. The exterior Gram determinant
uses the ordered basis pz3,...,pz8, so its scale differs from section 5.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations


def check(actual, expected, name):
    if actual != expected:
        raise ArithmeticError(f"{name}: got {actual!r}, expected {expected!r}")


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def transpose(matrix):
    return [list(col) for col in zip(*matrix, strict=True)]


def multiply(left, right):
    columns = transpose(right)
    return [[sum(a * b for a, b in zip(row, col, strict=True)) for col in columns]
            for row in left]


def det(matrix):
    """Exact elimination with row swaps."""
    m = [[Q(a) for a in row] for row in matrix]
    value = Q(1)
    for j in range(len(m)):
        pivot = next((i for i in range(j, len(m)) if m[i][j]), None)
        if pivot is None:
            return Q(0)
        if pivot != j:
            m[pivot], m[j] = m[j], m[pivot]
            value = -value
        value *= m[j][j]
        for i in range(j + 1, len(m)):
            if m[i][j]:
                ratio = m[i][j] / m[j][j]
                for k in range(j + 1, len(m)):
                    m[i][k] -= ratio * m[j][k]
    return value


def inverse2(matrix):
    (a, b), (c, d) = matrix
    p = 1 / det(matrix)
    return [[p * d, -p * b], [-p * c, p * a]]


def select(matrix, labels):
    """Row labels in the article start at one."""
    return [matrix[i - 1] for i in labels]


Z = identity(8) + [[-9, 8, -7, 6, -5, 4, -3, 2],
                   [-8, 7, -6, 5, -4, 3, -2, 1]]
LEAVES = [row[2:] for row in Z[2:]]
WALLS = [(1, 2, 3 + 2*i, 4 + 2*i) for i in range(4)]
OPEN = [[4, 2, 2, 2], [6, 7, 11, 15]]
CLOSED = [[1, 1, 1, 1], [0, 1, 2, 4]]


def source(t):
    c = []
    for i in range(4):
        row = [(-1)**i, (-1)**i * (4-i)] + [0]*8
        row[2+2*i:4+2*i] = [1, 1]
        c.append(row)
    for a, (s, d) in zip(t, [(4, 5), (5, 4), (8, 9), (9, 8)], strict=True):
        for row in c:
            row[d-1] += a * row[s-1]
    return c


def bracket(c, labels):
    return det(multiply(c, Z) + select(Z, labels))


def external_and_wall():
    for i, j in combinations(range(10), 2):
        check(det([r for k, r in enumerate(Z) if k not in (i, j)]),
              j-i, f"external deletion {i+1},{j+1}")
    c = source([0]*4)
    minors = Counter(det(select(transpose(c), t)) for t in combinations(range(1, 11), 4))
    check(minors, {0: 106, 1: 68, 2: 16, 3: 12, 4: 8}, "210 source minors")
    check(bracket(c, (3, 4, 5, 6)), 8, "denominator")
    check([bracket(c, I) for I in WALLS], [0]*4, "closed walls")
    # Along each coordinate axis a single addition makes the determinant affine.
    for i, t in enumerate(identity(4)):
        check([bracket(source(t), I) for I in WALLS], [8*d for d in t], f"axis {i+1}")
    for t in ([2, -3, 5, -7], [1, 2, 3, 4]):
        columns = transpose(source(t))
        witnesses = [(5, 6, 7, 9), (3, 4, 7, 9), (3, 5, 9, 10), (3, 5, 7, 8)]
        check([det(select(columns, I)) for I in witnesses], t, "simultaneous openings")
    print("45 external minors, 210 source minors, denominator 8 and derivative 8 I_4")


def vector(a, x, b, y):
    return [a*u + b*v for u, v in zip(x, y, strict=True)]


def frame(weights, t):
    leaves = [vector(1, a, 1, b) for a, b in zip(LEAVES[::2], LEAVES[1::2], strict=True)]
    leaves[3][5] += t
    return multiply(weights, leaves)


def residual(d, r):
    a = vector(1, LEAVES[6], r, LEAVES[7])
    pairs = list(zip(*[iter(transpose(d))]*2, strict=True))
    R = [vector(a[2*i+1], x, -a[2*i], y) for i, (x, y) in enumerate(pairs)]
    b = [det([x, y]) for x, y in pairs]
    u = det([R[0], R[1]])
    # The third equation is imposed only for closed-wall data.
    k = b[0]*det([R[2], R[1]]) - b[1]*det([R[2], R[0]]) - b[2]*u
    return u, k


def quotient_graphs(d):
    e = multiply(inverse2([row[4:] for row in d]), [row[:4] for row in d])
    projected = []
    for row in LEAVES:
        tail = multiply([row[4:]], e)[0]
        projected.append(vector(1, row[:4], -1, tail))
    check(projected[:4], identity(4), "coordinate factors")
    def graph(k):
        axes = transpose(projected[k:k+2])
        return multiply(axes[2:], inverse2(axes[:2]))
    return graph(4), graph(6)


def gram(t):
    d = frame(OPEN, t)
    pairs = [LEAVES[i:i+2] for i in range(0, 8, 2)]
    return det([[det(d + a + b) for a in pairs] for b in pairs])


def pencils():
    """Recover the graphs from P, Q in section 6, using column vectors."""
    def one_minus(matrix):
        return [vector(1, a, -1, b) for a, b in zip(identity(2), matrix, strict=True)]

    def graphs(q):
        p = [[2, 0], [0, 2]]
        return multiply(q, inverse2(p)), multiply(one_minus(q), inverse2(one_minus(p)))

    m, n = graphs([[3, 0], [0, 4]])
    check(multiply(inverse2(n), m), [[Q(3, 4), 0], [0, Q(2, 3)]], "two eigenlines")
    m, n = graphs([[0, -1], [1, 0]])

    def binary(x):
        # Transposing the two image columns preserves the determinant.
        return det([multiply([x], transpose(matrix))[0] for matrix in (m, n)])

    a, c = binary([1, 0]), binary([0, 1])
    b = binary([1, 1]) - a - c
    check((a, b, c), (Q(1, 2), 0, Q(1, 2)), "central quadratic")
    check(b*b - 4*a*c, -1, "negative square")
    print("Eigenvalues 3/4 and 2/3. Central quadratic (d^2+e^2)/2, discriminant -1.")


def two_frames():
    for weights, t, pivot, tail in [(OPEN, Q(1, 2), 6144, 68), (CLOSED, 0, 384, 16)]:
        check(all(det(pair) > 0 for pair in combinations(transpose(weights), 2)), True, "positive weights")
        d = frame(weights, t)
        check(residual(d, 1)[0], pivot, "residual pivot")
        check(det([row[4:] for row in d]), tail, "last two columns")
    d = frame(OPEN, Q(1, 2))
    check(d, [[-22, 26, -16, 16, -8, 9], [-189, 171, -128, 112, -64, Q(127, 2)]], "open frame")
    A, B = quotient_graphs(d)
    check([[72*x for x in row] for row in A], [[37, -13], [-11, 35]], "third graph")
    check([[171*x for x in row] for row in B], [[67, -24], [-12, 63]], "fourth graph")
    M = multiply(inverse2(B), A)
    check([[1656*x for x in row] for row in M], [[2067, 21], [-293, 2189]], "eigenline matrix")
    disc = (M[0][0] + M[1][1])**2 - 4*det(M)
    check(disc, Q(-152, 42849), "discriminant")
    # K is at most quadratic. Each Gram entry is affine in t as only column
    # six of the frame varies. Its determinant has degree at most four.
    for r in (-1, 0, 1):
        check(residual(frame(CLOSED, 0), r)[1], 64*(1-r*r), "compatibility polynomial")
    for t in (-2, -1, 0, 1, 2):
        check(gram(t), 2**23*t*(29*t-24), "Gram polynomial")
    check(gram(Q(1, 2)) < 0, True, "negative Gram sign")
    print("Open pivots 6144, 68. Closed pivots 384, 16.")
    print("disc = -152/42849, K(r) = 64(1-r^2), det G(t) = 2^23 t (29t-24)")


if __name__ == "__main__":
    pencils()
    external_and_wall()
    two_frames()
