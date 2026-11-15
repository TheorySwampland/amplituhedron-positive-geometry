"""Exact affine-chart Cohen--Macaulay certificate for two rank-three images.

Run from the research unit:
    uv run sage -python work/rank-three-two-line-cm.py --case 19073 --kernel ones
    uv run sage -python work/rank-three-two-line-cm.py --case 23094 --kernel ones

The computation uses rational polynomial arithmetic, genuine source nonbasis
equations, elimination, and exact ungraded Singular free resolutions.  It does
not use a matrix of torus weights or a graded Betti-number heuristic.
"""

import argparse
import itertools
import json
import time
from pathlib import Path

from sage.all import QQ, PolynomialRing, matrix, vector
from sage.env import SAGE_VERSION


MODEL = {
    "19073": {
        "parallel_class": [[1], [2], [3, 4], [5, 6], [7, 8]],
        "rank_two_flat": [[1, 2, 3, 4], [3, 4, 5, 6, 7, 8]],
        "central_class": [3, 4],
        # Original ID has central class 78, arms 1,2 | 34,56.
        "original_to_computed_label": [1, 2, 5, 6, 7, 8, 3, 4],
    },
    "23094": {
        "parallel_class": [[1], [2], [3, 4], [5, 6], [7, 8]],
        "rank_two_flat": [[1, 2, 7, 8], [2, 3, 4, 5, 6]],
        "central_class": [2],
        "original_to_computed_label": list(range(1, 9)),
    },
}

RESOLUTION_COMMAND = {
    "heuristic": "minres(res(std(module),0))",
    "standard": "minres(nres(module,0))",
    "minimal": "mres(module,0)",
    "shreyer": "minres(sres(std(module),0))",
}


def source_nonbases(model):
    classes = [set(block) for block in model["parallel_class"]]
    flats = [set(flat) for flat in model["rank_two_flat"]]
    return [
        triple
        for triple in itertools.combinations(range(1, 9), 3)
        if any(len(set(triple) & block) >= 2 for block in classes)
        or any(set(triple) <= flat for flat in flats)
    ]


def chart_certificate(pivot, nonbases, kernel, resolution_algorithm):
    start = time.monotonic()
    nonpivot = [column for column in range(1, 8) if column not in pivot]
    names = [
        f"y{row}{column}"
        for column in nonpivot
        for row in range(1, 4)
    ]
    ring = PolynomialRing(QQ, names=["u1", "u2", "u3"] + names, order="lex")
    generators = ring.gens()
    shift = vector(ring, generators[:3])
    target_columns = {
        column: vector(ring, [int(row == index) for row in range(3)])
        for index, column in enumerate(pivot)
    }
    target_columns.update(
        {
            column: vector(ring, generators[3 + 3 * index:6 + 3 * index])
            for index, column in enumerate(nonpivot)
        }
    )
    source_columns = {
        column: target_columns[column] + kernel[column - 1] * shift
        for column in range(1, 8)
    }
    source_columns[8] = kernel[7] * shift
    source = matrix(
        ring, 3, 8, lambda row, column: source_columns[column + 1][row]
    )
    incidence = ring.ideal(
        [source[:, [label - 1 for label in triple]].det() for triple in nonbases]
    )
    groebner_start = time.monotonic()
    groebner = incidence.groebner_basis(algorithm="singular:slimgb")
    eliminated = [
        polynomial
        for polynomial in groebner
        if not any(polynomial.degree(variable) for variable in generators[:3])
    ]
    elimination_seconds = time.monotonic() - groebner_start
    image_ring = PolynomialRing(QQ, names=names, order="degrevlex")
    image_ideal = image_ring.ideal(
        [image_ring(str(polynomial)) for polynomial in eliminated]
    )
    record = {
        "pivot": list(pivot),
        "variables": names,
        "ambient_dimension": 12,
        "elimination_seconds": elimination_seconds,
        "generators": [str(polynomial) for polynomial in eliminated],
    }
    if image_ideal.is_one():
        record.update(empty=True, seconds=time.monotonic() - start)
        print(f"{pivot}: empty", flush=True)
        return record

    dimension = int(image_ideal.dimension())
    print(
        f"{pivot}: elimination complete, dimension={dimension}, "
        f"generators={len(eliminated)}; computing exact resolution",
        flush=True,
    )
    resolution_start = time.monotonic()
    resolution = image_ideal.free_resolution(algorithm=resolution_algorithm)
    length = len(resolution)
    ranks = [int(resolution[index].rank()) for index in range(length + 1)]
    record.update(
        empty=False,
        dimension=dimension,
        codimension=12 - dimension,
        resolution_length=length,
        resolution_ranks=ranks,
        resolution_seconds=time.monotonic() - resolution_start,
        seconds=time.monotonic() - start,
    )
    assert dimension == 7, record
    assert length == 5, record
    print(
        f"{pivot}: dimension={dimension}, resolution length={length}, "
        f"ranks={ranks}, seconds={record['seconds']:.3f}",
        flush=True,
    )
    return record


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", required=True, choices=MODEL)
    parser.add_argument("--kernel", choices=("ones", "alternating"), default="alternating")
    parser.add_argument("--resolution-algorithm", choices=RESOLUTION_COMMAND, default="heuristic")
    parser.add_argument("--output", type=Path, default=Path("work/rank-three-two-line-cm.json"))
    parser.add_argument("--pivot", nargs=3, type=int)
    args = parser.parse_args()

    kernel = [1] * 8 if args.kernel == "ones" else [-1, 1, -1, 1, -1, 1, -1, 1]
    model = MODEL[args.case]
    nonbases = source_nonbases(model)
    pivots = [tuple(args.pivot)] if args.pivot else list(itertools.combinations(range(1, 8), 3))
    output = json.loads(args.output.read_text()) if args.output.exists() else {}
    result_key = f"{args.case}_{args.kernel}_{args.resolution_algorithm}"
    result = {
        "case": int(args.case),
        "model": model,
        "kernel": kernel,
        "external_matrix": "first seven rows I_7; row eight is minus kernel[0:7]/kernel[7]",
        "base_field": "QQ",
        "sage_version": SAGE_VERSION,
        "source_nonbases": [list(triple) for triple in nonbases],
        "incidence_monomial_order": "lex, u1,u2,u3 before all target variables",
        "groebner_algorithm": "singular:slimgb",
        "image_monomial_order": "degrevlex",
        "resolution_algorithm": args.resolution_algorithm,
        "singular_resolution_command": RESOLUTION_COMMAND[args.resolution_algorithm],
        "complete_standard_chart_cover": False,
        "chart": [],
    }
    output[result_key] = result
    for pivot in pivots:
        result["chart"].append(
            chart_certificate(pivot, nonbases, kernel, args.resolution_algorithm)
        )
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    result["complete_standard_chart_cover"] = (
        len(result["chart"]) == 35
        and sorted(tuple(chart["pivot"]) for chart in result["chart"])
        == list(itertools.combinations(range(1, 8), 3))
    )
    result["nonempty_chart_count"] = sum(not chart["empty"] for chart in result["chart"])
    result["empty_chart_count"] = sum(chart["empty"] for chart in result["chart"])
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        f"Complete: charts={len(result['chart'])}, "
        f"nonempty={result['nonempty_chart_count']}, "
        f"full cover={result['complete_standard_chart_cover']}",
        flush=True,
    )


if __name__ == "__main__":
    main()
