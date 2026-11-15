"""Reproduce the finite Bott table for rank-three source ID 23092.

Run with:
    uv run python research/tree-amplituhedron-positive-geometry/work/five-direction-bott.py

This enumerates the graded bundle factors derived in five-direction-model.md.
It does not discover the geometric model or replace its proof.
"""

from itertools import combinations


def bott_degree(weight: tuple[int, int, int, int]) -> int | None:
    shifted = tuple(value + rho for value, rho in zip(weight, (3, 2, 1, 0)))
    if len(set(shifted)) < 4:
        return None
    return sum(shifted[a] < shifted[b] for a, b in combinations(range(4), 2))


def central_weight(r: int, d: int, branch: str, h: int) -> tuple[int, int, int, int]:
    if d == 0:
        return (0, r, r, h)
    if d == 2 and branch == "a":
        return (0, r + 1, r + 1, h)
    if d == 2 and branch == "b":
        return (0, r + 1, r, h + 1)
    if d == 3:
        return (0, r + 1, r + 1, h + 1)
    raise ValueError((r, d, branch, h))


nontrivial_nonpositive = []
zero_terms = []
print("r d branch | (h, flag cohomology degree, free-complex degree)")
for r in range(3):
    for d, branch in ((0, "-"), (2, "a"), (2, "b"), (3, "-")):
        row = []
        for h in range(6):
            degree = bott_degree(central_weight(r, d, branch, h))
            if degree is None:
                continue
            exterior_degree = h + 2 * r + d
            leaf_degree = r + int(d > 0)
            free_degree = exterior_degree - leaf_degree - degree
            row.append((h, degree, free_degree))
            if exterior_degree and free_degree <= 0:
                nontrivial_nonpositive.append((r, d, branch, h, degree, free_degree))
            if free_degree == 0:
                zero_terms.append((r, d, branch, h, exterior_degree))
        print(r, d, branch, "|", row)

assert not nontrivial_nonpositive, nontrivial_nonpositive
assert zero_terms == [(0, 0, "-", 0, 0)], zero_terms
print("Only the trivial exterior factor contributes to degree zero; no negative-degree term.")
