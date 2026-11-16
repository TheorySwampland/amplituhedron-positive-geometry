"""Finite Bott certificate for the remaining seven-dimensional middle source.

Run with uv run python work/nine-middle-bott.py from the research unit.
Only integer partition, tableau, and permutation operations are used.
"""

from collections import Counter
from functools import lru_cache
from itertools import permutations
from math import comb
from pathlib import Path
import json


def rectangle_partitions(rows, width):
    def generate(prefix, upper):
        if len(prefix) == rows:
            yield tuple(prefix)
            return
        for value in range(upper, -1, -1):
            yield from generate(prefix + [value], value)
    return tuple(generate([], width))


def transpose(partition):
    return tuple(sum(part >= j for part in partition) for j in range(1, max(partition, default=0) + 1))


def permutation_sign(permutation):
    return (-1) ** sum(permutation[i] > permutation[j] for i in range(len(permutation)) for j in range(i + 1, len(permutation)))


@lru_cache(None)
def schur_weights(shape):
    cells = [(i, j) for i, length in enumerate(shape) for j in range(length)]
    filling = {}
    weights = Counter()

    def fill(position, content):
        if position == len(cells):
            weights[tuple(content)] += 1
            return
        i, j = cells[position]
        minimum = max(filling.get((i, j - 1), 1), filling.get((i - 1, j), 0) + 1)
        for entry in range(minimum, 4):
            filling[i, j] = entry
            content[entry - 1] += 1
            fill(position + 1, content)
            content[entry - 1] -= 1
        filling.pop((i, j), None)

    fill(0, [0, 0, 0])
    return tuple(sorted(weights.items()))


@lru_cache(None)
def lr_product(alpha, beta):
    alpha = tuple(alpha) + (0,) * (3 - len(alpha))
    shifted = tuple(alpha[i] + 2 - i for i in range(3))
    alternating = Counter()
    for permutation in permutations(range(3)):
        exponent = tuple(shifted[permutation[i]] for i in range(3))
        sign = permutation_sign(permutation)
        for weight, multiplicity in schur_weights(tuple(beta)):
            alternating[tuple(exponent[i] + weight[i] for i in range(3))] += sign * multiplicity
    result = {}
    for exponent, coefficient in alternating.items():
        if exponent[0] > exponent[1] > exponent[2] and coefficient:
            mu = tuple(exponent[i] - (2 - i) for i in range(3))
            assert mu[0] >= mu[1] >= mu[2] >= 0
            assert coefficient > 0
            result[mu] = coefficient
    return tuple(sorted(result.items()))


def bott_degree(weight):
    shifted = [value + len(weight) - 1 - i for i, value in enumerate(weight)]
    if len(set(shifted)) != len(shifted):
        return None
    return sum(shifted[i] < shifted[j] for i in range(len(weight)) for j in range(i + 1, len(weight)))


def main():
    roots_r = rectangle_partitions(4, 3)
    roots_h = rectangle_partitions(2, 3)
    assert len(roots_r) == 35 and len(roots_h) == 10
    # Basic identities fix the alternant and tableau conventions.
    assert dict(lr_product((1,), (1,))) == {(2, 0, 0): 1, (1, 1, 0): 1}
    assert dict(lr_product((1, 1), (1, 1))) == {(2, 2, 0): 1, (2, 1, 1): 1}
    surviving = []
    root_pairs = 0
    for m in range(4):
        for lam_r in roots_r:
            j_r = bott_degree((-m, -m, *lam_r))
            if j_r is None:
                continue
            for lam_h in roots_h:
                j_h = bott_degree((0, *lam_h))
                if j_h is None:
                    continue
                root_pairs += 1
                for mu, lr_multiplicity in lr_product(transpose(lam_r), transpose(lam_h)):
                    h = bott_degree((-mu[2], -mu[1], -mu[0], 0, 0))
                    if h is None:
                        continue
                    degree = m + sum(lam_r) + sum(lam_h) - j_r - j_h - h
                    surviving.append({
                        "selected_child_count": m,
                        "child_choice_multiplicity": comb(3, m),
                        "lambda_R": lam_r,
                        "lambda_H": lam_h,
                        "mu": mu,
                        "root_R_cohomology_degree": j_r,
                        "root_H_cohomology_degree": j_h,
                        "central_cohomology_degree": h,
                        "central_LR_multiplicity": lr_multiplicity,
                        "total_exterior_degree": 2 * m + sum(lam_r) + sum(lam_h),
                        "homological_degree": degree,
                    })
    nonpositive = [row for row in surviving if row["homological_degree"] <= 0]
    trivial = {
        "selected_child_count": 0,
        "child_choice_multiplicity": 1,
        "lambda_R": (0, 0, 0, 0),
        "lambda_H": (0, 0),
        "mu": (0, 0, 0),
        "root_R_cohomology_degree": 0,
        "root_H_cohomology_degree": 0,
        "central_cohomology_degree": 0,
        "central_LR_multiplicity": 1,
        "total_exterior_degree": 0,
        "homological_degree": 0,
    }
    obstruction = {
        "selected_child_count": 3,
        "child_choice_multiplicity": 1,
        "lambda_R": (2, 2, 2, 0),
        "lambda_H": (2, 0),
        "mu": (4, 4, 0),
        "root_R_cohomology_degree": 6,
        "root_H_cohomology_degree": 1,
        "central_cohomology_degree": 4,
        "central_LR_multiplicity": 1,
        "total_exterior_degree": 14,
        "homological_degree": 0,
    }
    report = {
        "status": "exact finite Bott enumeration; independent review pending",
        "partition_count_R": len(roots_r),
        "partition_count_H": len(roots_h),
        "selected_child_counts": list(range(4)),
        "nonacyclic_root_pair_count": root_pairs,
        "surviving_summand_count": len(surviving),
        "homological_degree_count": dict(sorted(Counter(row["homological_degree"] for row in surviving).items())),
        "nonpositive_summand": nonpositive,
        "only_trivial_nonpositive": nonpositive == [trivial],
        "expected_obstruction_verified": nonpositive == [trivial, obstruction],
        "surviving_summand": surviving,
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({key: report[key] for key in ["nonacyclic_root_pair_count", "surviving_summand_count", "homological_degree_count", "only_trivial_nonpositive", "expected_obstruction_verified"]}, indent=2))
    assert report["expected_obstruction_verified"], nonpositive


if __name__ == "__main__":
    main()
