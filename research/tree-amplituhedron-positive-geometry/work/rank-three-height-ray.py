"""Exact positivity certificate for four rank-three height-cone families.

Run with:
    uv run --with sympy==1.14.0 work/rank-three-height-ray.py

Positive column weights u_i factor out of every minor, so they are set to one.
All remaining slope parameters are symbolic positive consecutive gaps.
"""

import sympy as sp


def certify_endpoint_type(a: int) -> list[int]:
    """Certify all maximal minors for each five-of-six quotient-ray choice."""
    support_size = a + 4
    gaps = sp.symbols(f"d1:{6 - a}", positive=True)
    distinct_slopes = [sp.Integer(0)]
    for gap in gaps:
        distinct_slopes.append(distinct_slopes[-1] + gap)
    slopes = (
        [distinct_slopes[0]] * a
        + distinct_slopes[1:-1]
        + [distinct_slopes[-1]] * a
    )
    assert len(slopes) == support_size
    supported_rows = sp.Matrix(
        [
            [1] * support_size + [0] * (8 - support_size),
            slopes + [0] * (8 - support_size),
        ]
    )

    rays = []
    for prefix_size in range(1, a):
        rays.append(
            [int(i < prefix_size) for i in range(support_size)]
            + [0] * (8 - support_size)
        )
    for knot_index in range(a, 4):
        rays.append(
            [
                sp.Integer(0)
                if i <= knot_index
                else sp.expand(slopes[i] - slopes[knot_index])
                for i in range(support_size)
            ]
            + [0] * (8 - support_size)
        )
    for suffix_start in range(5, support_size):
        rays.append(
            [int(i >= suffix_start) for i in range(support_size)]
            + [0] * (8 - support_size)
        )
    for exterior_index in range(support_size, 8):
        rays.append([int(i == exterior_index) for i in range(8)])
    assert len(rays) == 6

    nonzero_counts = []
    for omitted_ray in range(6):
        coefficient_matrix = supported_rows.col_join(
            sp.Matrix(
                [ray for index, ray in enumerate(rays) if index != omitted_ray]
            )
        )
        nonzero_count = 0
        for omitted_column in range(8):
            minor = sp.expand(
                coefficient_matrix[
                    :, [index for index in range(8) if index != omitted_column]
                ].det()
            )
            if minor == 0:
                continue
            coefficients = sp.Poly(minor, *gaps).coeffs()
            assert all(coefficient > 0 for coefficient in coefficients), (
                a,
                omitted_ray,
                omitted_column,
                minor,
            )
            nonzero_count += 1
        assert nonzero_count > 0
        nonzero_counts.append(nonzero_count)
    return nonzero_counts


if __name__ == "__main__":
    for endpoint_size in range(1, 5):
        counts = certify_endpoint_type(endpoint_size)
        print(
            f"a={endpoint_size}: all coefficient minors nonnegative; "
            f"nonzero counts={counts}"
        )
