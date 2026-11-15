"""Exact coefficient valuations in the adjacent external-row collision.

Run: uv run --with sympy==1.14.0 work/rank-two-collision.py
"""

import importlib.util
from pathlib import Path

import sympy as sp

path = Path(__file__).with_name("rank-two-form.py")
spec = importlib.util.spec_from_file_location("rank_two_form", path)
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)

epsilon, direction_d, direction_h = sp.symbols("epsilon D H")
substitution = {model.d: epsilon * direction_d, model.h: epsilon * direction_h}


def valuation(polynomial):
    return min(
        power[0]
        for power, coefficient in sp.Poly(polynomial, epsilon).terms()
        if coefficient != 0
    )


for pair in model.pair:
    numerator, denominator = sp.fraction(model.term(*pair))
    numerator = sp.expand(numerator.subs(substitution, simultaneous=True))
    denominator = sp.expand(denominator.subs(substitution, simultaneous=True))
    order = valuation(numerator) - valuation(denominator)
    print(pair, order, flush=True)
