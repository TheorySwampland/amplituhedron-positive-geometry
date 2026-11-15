"""Exact determinant data for the ten-term corank-one parity candidate.

This calculates a rational candidate. Identification with a canonical form is
a separate mathematical argument and is not asserted by the computation.
Run from the unit: uv run --with sympy==1.14.0 work/rank-three-form.py
"""

from itertools import combinations
import json
from pathlib import Path

import sympy as sp


def model():
    variables = sp.symbols("a1:5 b1:5 c1:5")
    target = sp.eye(3).row_join(sp.Matrix(3, 4, variables))
    kernel = sp.Matrix(1, 8, [(-1) ** (8 - i) for i in range(1, 9)])
    u = sp.symbols("u1:4")
    source = target.row_join(sp.zeros(3, 1)) + sp.Matrix(u) * kernel
    rows = []
    for i in range(8):
        indices = [(i + j) % 8 for j in range(3)]
        polynomial = sp.Poly(sp.expand(source[:, indices].det()), *u)
        assert polynomial.total_degree() <= 1
        rows.append([polynomial.coeff_monomial(1)] + [polynomial.coeff_monomial(v) for v in u])
    return variables, target, sp.Matrix(rows)


def parity_triples():
    return tuple(
        tuple(i for i in range(1, 9) if i not in {1, a, a + 1, b, b + 1})
        for a in range(2, 6)
        for b in range(a + 2, 8)
    )


def determinant_data():
    variables, target, rows = model()
    triples = parity_triples()
    quadruples = sorted({tuple(sorted((*triple, j))) for triple in triples for j in range(1, 9) if j not in triple})
    data = {"status": "candidate determinant data; no canonical-form identification asserted", "variables": [str(v) for v in variables], "triples": triples, "coefficient_rows": [[str(x) for x in rows.row(i)] for i in range(8)], "triple_determinant": {}, "quadruple_determinant": {}}
    for triple in triples:
        determinant = sp.factor(rows[[j - 1 for j in triple], 1:].det())
        data["triple_determinant"]["".join(map(str, triple))] = str(determinant)
    for quadruple in quadruples:
        determinant = sp.factor(rows[[j - 1 for j in quadruple], :].det(method="domain-ge"))
        data["quadruple_determinant"]["".join(map(str, quadruple))] = str(determinant)
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({"triples": len(triples), "quadruples": len(quadruples), "output": str(path)}, indent=2))


if __name__ == "__main__":
    determinant_data()
