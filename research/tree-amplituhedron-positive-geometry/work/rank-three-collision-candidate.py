"""Exact generic orders of the ten parity residues at an adjacent collision.

The row-factor bounds are symbolic. One exact rational specialization certifies
that each proposed leading coefficient is a nonzero polynomial, which proves
the generic valuations without expanding the candidate rational function.

Run from the unit:
    uv run --with sympy==1.14.0 work/rank-three-collision-candidate.py
"""

import importlib.util
import json
from pathlib import Path

import sympy as sp


def load_model():
    path = Path(__file__).with_name("rank-three-form.py")
    spec = importlib.util.spec_from_file_location("rank_three_form", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    module = load_model()
    variables, _, rows = module.model()
    epsilon = sp.symbols("epsilon")
    last = [variables[3], variables[7], variables[11]]
    collision = rows.subs({x: epsilon * x for x in last}, simultaneous=True)
    scaled = collision.copy()
    for row in (5, 6):
        scaled[row, :] = scaled[row, :].applyfunc(lambda x: sp.cancel(x / epsilon))
    assert all(sp.Poly(x, epsilon).degree() <= 1 for x in scaled)
    assert all(scaled[i, 0] == 0 for i in (5, 6, 7))
    assert scaled[4, 0].subs(epsilon, 0) == 0
    assert all(not scaled[i, :].has(epsilon) for i in (0, 1, 2, 3, 5, 6, 7))

    values = (2, 7, 19, 31, 3, 11, 23, 37, 5, 13, 29, 41)
    witness = scaled.subs(dict(zip(variables, values)))
    triples = module.parity_triples()
    quadruples = sorted({tuple(sorted((*j, i))) for j in triples for i in range(1, 9) if i not in j})
    normal_leading = {}
    affine_leading = {}
    affine_order = {}
    for j in triples:
        polynomial = sp.Poly(witness[[i - 1 for i in j], 1:].det(), epsilon)
        value = polynomial.eval(0)
        assert value != 0, ("normal leading coefficient", j)
        normal_leading["".join(map(str, j))] = str(value)
    for q in quadruples:
        polynomial = sp.Poly(witness[[i - 1 for i in q], :].det(), epsilon)
        order = min(power[0] for power, coefficient in polynomial.terms() if coefficient != 0)
        assert order == (1 if q == (5, 6, 7, 8) else 0), (q, polynomial)
        affine_order[q] = order
        affine_leading["".join(map(str, q))] = {
            "order_after_row_scaling": order,
            "leading_coefficient": str(polynomial.coeff_monomial(epsilon**order)),
        }
    result = []
    for j in triples:
        normal_order = sum(i in (6, 7) for i in j)
        denominator_order = sum(
            sum(t in (6, 7) for t in (*j, i)) + affine_order[tuple(sorted((*j, i)))]
            for i in range(1, 9) if i not in j
        )
        coefficient_order = 4 * normal_order - denominator_order
        expected = -3 if j == (6, 7, 8) else -2
        assert coefficient_order == expected
        result.append({"triple": j, "coefficient_order": coefficient_order, "form_order_after_jacobian": coefficient_order + 3})
    data = {
        "status": "exact generic valuation certificate for a rational candidate; canonical-form identification separate",
        "witness_values": dict(zip(map(str, variables), values)),
        "normal_leading_coefficient": normal_leading,
        "affine_leading_coefficient": affine_leading,
        "residue_order": result,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({"normal_determinants": len(triples), "affine_determinants": len(quadruples), "residue_order": result, "output": str(output)}, indent=2))


if __name__ == "__main__":
    main()
