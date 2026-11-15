"""Exact denominator and universal residue-cancellation certificate.

Uses the already computed determinant data. No recursive PG assertion is made.
"""

from collections import defaultdict
from itertools import combinations
import importlib.util
import json
from pathlib import Path

import sympy as sp


directory = Path(__file__).parent
spec = importlib.util.spec_from_file_location("rank_three_form", directory / "rank-three-form.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
variables, target, rows = module.model()
data = json.loads((directory / "rank-three-form.json").read_text())
namespace = {str(v): v for v in variables}


def normalized(poly):
    p = sp.Poly(poly, *variables)
    return str(p.monic().as_expr())


incidence = defaultdict(list)
for triple in module.parity_triples():
    for j in range(1, 9):
        if j not in triple:
            quadruple = tuple(sorted((*triple, j)))
            incidence[quadruple].append({"triple": triple, "added": j, "insertion_sign": (-1) ** sum(i > j for i in triple)})

physical = set()
for i in range(1, 9):
    for j in range(i + 1, 9):
        support = {i, i % 8 + 1, j, j % 8 + 1}
        if len(support) == 4:
            physical.add(tuple(sorted(support)))
assert len(physical) == 20
external = sp.eye(7).col_join(sp.Matrix(1, 7, [(-1) ** (i + 1) for i in range(1, 8)]))
physical_polynomial = {}
constant_physical = []
for support in sorted(physical):
    bracket = sp.expand(target.col_join(external[[i - 1 for i in support], :]).det(method="domain-ge"))
    if sp.Poly(bracket, *variables).total_degree() == 0:
        constant_physical.append(support)
    else:
        physical_polynomial[normalized(bracket)] = support

report = {"status": "exact physical denominator certificate with universal pair cancellation", "internal_quadruple": [], "boundary_quadruple": [], "constant_physical": constant_physical}
for quadruple, terms in sorted(incidence.items()):
    complement = tuple(i for i in range(1, 9) if i not in quadruple)
    if len(terms) == 2:
        assert complement not in physical
        assert sum(term["insertion_sign"] for term in terms) == 0
        report["internal_quadruple"].append({"quadruple": quadruple, "terms": terms})
    else:
        assert len(terms) == 1 and complement in physical
        determinant = sp.sympify(data["quadruple_determinant"]["".join(map(str, quadruple))], locals=namespace)
        scalar, factors = sp.factor_list(determinant)
        images = []
        for factor, power in factors:
            key = normalized(factor)
            assert key in physical_polynomial, (quadruple, factor)
            images.append({"physical_support": physical_polynomial[key], "power": power})
        report["boundary_quadruple"].append({"quadruple": quadruple, "dual_physical_support": complement, "target_factors": images})
assert len(report["internal_quadruple"]) == 15
assert len(report["boundary_quadruple"]) == 20
path = directory / "rank-three-form-pole.json"
path.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"internal_cancellations": 15, "boundary_determinants": 20, "target_physical_polynomials": len(physical_polynomial), "output": str(path)}, indent=2))
