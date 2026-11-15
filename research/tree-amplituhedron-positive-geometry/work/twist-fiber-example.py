"""Exact rank-four example for the positive-twist fiber formula.

Run with uv run --no-project python <path-to-this-file>.
The checks establish the candidate positroid combinatorially; no matrix is sampled.
"""

from itertools import combinations


def main():
    n, k = 9, 4
    all_sets = [frozenset(x) for x in combinations(range(1, n + 1), k)]
    nonbasis = {
        frozenset(x)
        for x in [(1, 2, 3, 4), (3, 4, 5, 6), (5, 6, 7, 8), (1, 7, 8, 9)]
    }
    basis = [x for x in all_sets if x not in nonbasis]

    def rank(indices):
        return max(len(set(indices) & item) for item in basis)

    order_index = []
    necklace = []
    for start in range(1, n + 1):
        order = list(range(start, n + 1)) + list(range(1, start))
        index = {label: position for position, label in enumerate(order)}
        order_index.append(index)
        necklace.append(min(basis, key=lambda item: sorted(index[x] for x in item)))

    for start, item in enumerate(necklace, 1):
        following = necklace[start % n]
        assert item == following if start not in item else item - {start} <= following

    envelope = []
    for candidate in all_sets:
        if all(
            all(x <= y for x, y in zip(
                sorted(index[x] for x in item),
                sorted(index[x] for x in candidate),
            ))
            for index, item in zip(order_index, necklace)
        ):
            envelope.append(candidate)
    assert set(envelope) == set(basis)

    affine_window = []
    for start, item in enumerate(necklace, 1):
        if start not in item:
            affine_window.append(start)
        else:
            new_label = next(iter(necklace[start % n] - (item - {start})))
            affine_window.append(new_label if new_label > start else new_label + n)

    def affine_value(index):
        return affine_window[(index - 1) % n] + n * ((index - 1) // n)

    length = sum(
        affine_value(i) > affine_value(j)
        for i in range(1, n + 1)
        for j in range(i + 1, i + n + 1)
    )
    interval_record = []
    twist_index_union = set()
    for start in range(1, n + 1):
        for size in range(1, n):
            interval = frozenset((start + j - 1) % n + 1 for j in range(size))
            if rank(interval) < min(k, size):
                twist_indices = necklace[start - 1] - interval
                twist_index_union.update(twist_indices)
                interval_record.append((sorted(interval), sorted(twist_indices)))

    print({
        "positroid": True,
        "basis_count": len(basis),
        "affine_permutation": affine_window,
        "source_dimension": k * (n - k) - length,
        "deficient_interval": interval_record,
        "twist_index_union": sorted(twist_index_union),
        "fiber_dimension": k - rank(twist_index_union),
    })


if __name__ == "__main__":
    main()
