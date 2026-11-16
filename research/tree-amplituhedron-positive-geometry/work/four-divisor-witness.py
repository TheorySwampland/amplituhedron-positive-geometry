"""Exact generic transversality witnesses for one four-divisor arrangement.

Run: uv run --with sympy==1.14.0 work/four-divisor-witness.py
No numerical rank thresholds or old enumeration are used.
"""

from pathlib import Path
import argparse
import json
import sympy as sp


parser = argparse.ArgumentParser()
parser.add_argument('--rank', type=int, choices=(4, 5), default=4)
rank = parser.parse_args().rank
dimension = rank + 4
e = [sp.eye(dimension).row(i) for i in range(dimension)]
z = e + [sum(e, sp.zeros(1, dimension))] if rank == 4 else e
supports = {"A": (1, 2, 5, 6), "B": (1, 2, 8, 9),
            "C": (2, 3, 4, 5), "D": (5, 6, 7, 8)}
spaces = {name: sp.Matrix.vstack(*(z[i - 1] for i in indices))
          for name, indices in supports.items()}
free_vectors = [
    sp.Matrix([[1, 2, 3, 5, 7, 11, 13, 17, 19][:dimension]]),
    sp.Matrix([[2, 5, 11, 17, 23, 31, 41, 47, 59][:dimension]]),
    sp.Matrix([[3, 7, 13, 19, 29, 37, 43, 53, 61][:dimension]]),
]
cases = {
    "pair_AB": [e[0] + e[1], e[1] + 2*e[2] + 3*e[3] + 5*e[4],
                e[4] + 2*e[5] + 3*e[6] + 5*e[7], *free_vectors[:rank-3]],
    "pair_AC": [e[1] + e[4], z[0] + 2*z[1] + 3*z[7] + 5*z[8],
                e[4] + 2*e[5] + 3*e[6] + 5*e[7], *free_vectors[:rank-3]],
    "pair_AD": [e[4] + e[5], z[0] + 2*z[1] + 3*z[7] + 5*z[8],
                e[1] + 2*e[2] + 3*e[3] + 5*e[4], *free_vectors[:rank-3]],
    "circuit_ABD": [e[0] + e[1] + e[4] + e[5],
                    -e[0] - e[1] + e[7],
                    e[1] + 2*e[2] + 3*e[3] + e[4], *free_vectors[:rank-3]],
    "common_ABC": [e[1], e[4] + 2*e[5] + 3*e[6] + 5*e[7],
                    *free_vectors[:rank-2]],
    "common_ACD": [e[4], z[0] + 2*z[1] + 3*z[7] + 5*z[8],
                    *free_vectors[:rank-2]],
}

records = []
for name, rows in cases.items():
    y = sp.Matrix.vstack(*rows)
    assert y.rank() == rank
    tensors = []
    lines = {}
    annihilators = {}
    for label, a in spaces.items():
        complement = sp.Matrix.hstack(*a.nullspace())
        line = (y * complement).T.nullspace()
        normal = y.col_join(a).nullspace()
        assert len(line) == len(normal) == 1, (name, label)
        u, alpha = line[0], normal[0]
        lines[label] = list(u)
        annihilators[label] = list(alpha)
        tensors.append(sp.Matrix(1, rank*dimension, [u[i] * alpha[j] for i in range(rank) for j in range(dimension)]))
    conormal = sp.Matrix.vstack(*tensors)
    assert conormal.rank() == 4, name
    pivots = conormal.rref()[1]
    minor = conormal[:, list(pivots[:4])].det()
    assert minor != 0
    records.append({
        "stratum": name, "target_matrix": [list(y.row(i)) for i in range(rank)],
        "witness_coordinates": lines, "annihilator": annihilators,
        "conormal_minor_columns": [i + 1 for i in pivots[:4]],
        "nonzero_conormal_minor": minor,
    })
path = Path(__file__).with_suffix(".json") if rank == 4 else Path(__file__).with_name('four-divisor-witness-five.json')
path.write_text(json.dumps({"status": "exact new transversality witnesses; independent review pending",
                            "external_rows": [list(row) for row in z],
                            "support": supports, "witness": records},
                           default=str, indent=2) + "\n")
print(json.dumps({"rank": rank, "verified_strata": len(records), "output": str(path)}, indent=2))
