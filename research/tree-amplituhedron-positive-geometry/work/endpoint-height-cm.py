"""Exact affine-chart CM certificate for frozen endpoint-height image models.

Run from the research unit, keeping concurrent process memory within budget:
    uv run sage -python work/endpoint-height-cm.py --case 7604
    uv run sage -python work/endpoint-height-cm.py --case 7488 6794

The shared JSON is atomically updated under a file lock after each stage.  A
restart reuses completed charts and saved elimination generators.  All source
equations come from the full eight-label positroid basis mask; no torus-weight
determinant surrogate is used.
"""

import argparse
import fcntl
import hashlib
import itertools
import json
import os
import re
import tempfile
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

from sage.all import QQ, PolynomialRing, matrix, vector
from sage.env import SAGE_VERSION


PIVOTS = list(itertools.combinations(range(1, 8), 3))
TRIPLES = list(itertools.combinations(range(1, 9), 3))
TRIPLE_INDEX = {triple: index for index, triple in enumerate(TRIPLES)}
RESOLUTION_COMMAND = {
    "heuristic": "minres(res(std(module),0))",
    "standard": "minres(nres(module,0))",
}


def timestamp():
    return datetime.now(timezone.utc).isoformat()


def read_json(path):
    return json.loads(path.read_text()) if path.exists() else {}


def persist(path, case, result):
    """Merge only this process's model, preserving another live model."""
    key = hashlib.sha256(str(path.resolve()).encode()).hexdigest()[:20]
    lock_path = Path(tempfile.gettempdir()) / f"endpoint-height-cm-{key}.lock"
    with lock_path.open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        output = read_json(path)
        output.setdefault("schema", "endpoint-height-affine-cm-v1")
        output.setdefault("case", {})[str(case)] = result
        output["updated_utc"] = timestamp()
        temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
        temporary.write_text(json.dumps(output, indent=2) + "\n")
        os.replace(temporary, path)


def image_ring(pivot):
    nonpivot = [column for column in range(1, 8) if column not in pivot]
    names = [f"y{row}{column}" for column in nonpivot for row in range(1, 4)]
    return PolynomialRing(QQ, names=names, order="degrevlex"), nonpivot, names


def source_automorphisms(mask):
    """Exhaustively verify basis bijections fixing the eliminated label eight."""
    nonbases = [triple for index, triple in enumerate(TRIPLES) if not (mask >> index) & 1]
    result = []
    for first_seven in itertools.permutations(range(1, 8)):
        permutation = first_seven + (8,)
        if all(
            not (mask >> TRIPLE_INDEX[tuple(sorted(permutation[label - 1] for label in triple))]) & 1
            for triple in nonbases
        ):
            # A permutation injects the finite nonbasis set into itself, so it
            # preserves nonbases and their complementary basis set bijectively.
            result.append(permutation)
    return result


def transported_certificate(pivot, completed, automorphisms):
    """Transport an actual computed resolution by a verified source symmetry."""
    for representative in completed:
        if representative.get("certificate_method") == "source_automorphism_transport":
            continue
        if not representative.get("cm_certified"):
            continue
        old_pivot = representative["pivot"]
        for permutation in automorphisms:
            if sorted(permutation[label - 1] for label in old_pivot) != list(pivot):
                continue
            row_image = [list(pivot).index(permutation[label - 1]) + 1 for label in old_pivot]

            def variable_image(match):
                row, column = map(int, match.groups())
                return f"y{row_image[row - 1]}{permutation[column - 1]}"

            _, _, names = image_ring(pivot)
            record = {
                "pivot": list(pivot), "variables": names, "ambient_dimension": 12,
                "stage": "complete", "empty": representative["empty"],
                "cm_certified": True,
                "certificate_method": "source_automorphism_transport",
                "generators": [re.sub(r"y([123])([1-7])", variable_image, polynomial)
                               for polynomial in representative["generators"]],
                "transport": {
                    "representative_pivot": old_pivot,
                    "source_label_permutation": list(permutation),
                    "fixes_label_eight": True,
                    "verified_basis_bijection": True,
                    "pivot_row_image": row_image,
                    "variable_image": {
                        name: re.sub(r"y([123])([1-7])", variable_image, name)
                        for name in representative["variables"]
                    },
                },
                "completed_utc": timestamp(),
            }
            for key in ("dimension", "codimension", "resolution_length", "resolution_ranks"):
                if key in representative:
                    record[key] = representative[key]
            return record
    return None


def eliminate(pivot, nonbases):
    _, nonpivot, names = image_ring(pivot)
    ring = PolynomialRing(QQ, names=["u1", "u2", "u3"] + names, order="lex")
    generators = ring.gens()
    shift = vector(ring, generators[:3])
    target_columns = {
        column: vector(ring, [int(row == index) for row in range(3)])
        for index, column in enumerate(pivot)
    }
    target_columns.update({
        column: vector(ring, generators[3 + 3 * index:6 + 3 * index])
        for index, column in enumerate(nonpivot)
    })
    columns = {column: target_columns[column] + shift for column in range(1, 8)}
    columns[8] = shift
    source = matrix(ring, 3, 8, lambda row, column: columns[column + 1][row])
    incidence = ring.ideal([
        source[:, [label - 1 for label in triple]].det() for triple in nonbases
    ])
    basis = incidence.groebner_basis(algorithm="singular:slimgb")
    return [
        str(polynomial) for polynomial in basis
        if not any(polynomial.degree(variable) for variable in generators[:3])
    ]


def chart_certificate(pivot, nonbases, expected_dimension, algorithm, saved, save,
                      reverse_variables=False, row_major_variables=False):
    start = time.monotonic()
    ring, _, names = image_ring(pivot)
    resolution_names = sorted(names) if row_major_variables else names
    if reverse_variables:
        resolution_names = list(reversed(resolution_names))
    if resolution_names != names:
        ring = PolynomialRing(QQ, names=resolution_names, order="degrevlex")
    record = dict(saved or {})
    record.update(pivot=list(pivot), variables=names, ambient_dimension=12,
                  certificate_method="elimination_and_exact_resolution",
                  resolution_variable_order=list(ring.variable_names()),
                  resolution_algorithm=algorithm,
                  singular_resolution_command=RESOLUTION_COMMAND[algorithm])
    if "generators" not in record:
        record.update(stage="elimination", started_utc=timestamp())
        save(record)
        print(f"{pivot}: starting elimination", flush=True)
        elimination_start = time.monotonic()
        record["generators"] = eliminate(pivot, nonbases)
        record["elimination_seconds"] = time.monotonic() - elimination_start
        record["stage"] = "elimination_complete"
        save(record)

    ideal = ring.ideal([ring(polynomial) for polynomial in record["generators"]])
    if ideal.is_one():
        record.update(stage="complete", empty=True, cm_certified=True,
                      seconds_this_run=time.monotonic() - start)
        save(record)
        print(f"{pivot}: empty", flush=True)
        return record

    dimension = int(ideal.dimension())
    record.update(empty=False, dimension=dimension, codimension=12 - dimension)
    if dimension != expected_dimension:
        record.update(stage="dimension_mismatch", cm_certified=False,
                      expected_dimension=expected_dimension)
        save(record)
        print(f"{pivot}: dimension mismatch {dimension} != {expected_dimension}", flush=True)
        return record

    record["stage"] = "resolution"
    save(record)
    print(f"{pivot}: dimension={dimension}, generators={len(record['generators'])}; exact resolution", flush=True)
    resolution_start = time.monotonic()
    resolution = ideal.free_resolution(algorithm=algorithm)
    length = len(resolution)
    ranks = [int(resolution[index].rank()) for index in range(length + 1)]
    record.update(
        stage="complete", resolution_length=length, resolution_ranks=ranks,
        resolution_seconds=time.monotonic() - resolution_start,
        seconds_this_run=time.monotonic() - start,
        cm_certified=(length == 12 - dimension),
        completed_utc=timestamp(),
    )
    save(record)
    print(f"{pivot}: length={length}, ranks={ranks}, CM={record['cm_certified']}", flush=True)
    return record


def run_case(args, case, model, catalog_sha):
    mask = int(model["source_basis_mask_hex"], 16)
    nonbases = [triple for index, triple in enumerate(TRIPLES) if not (mask >> index) & 1]
    automorphisms = source_automorphisms(mask)
    dimension = model["image_dimension"]
    assert model["source_dimension"] == dimension and model["projection_degree"] == 1
    previous = read_json(args.output).get("case", {}).get(str(case))
    if previous:
        assert previous["source_basis_mask_hex"] == hex(mask)
        assert previous["expected_dimension"] == dimension
        assert previous["resolution_algorithm"] == args.resolution_algorithm
        result = previous
    else:
        result = {
            "source_id": case, "complex_model_class": model["complex_model_class"],
            "source_basis_mask_hex": hex(mask),
            "basis_mask_convention": "bit i is basis iff set, lex combinations(range(1,9),3)",
            "source_nonbases": [list(triple) for triple in nonbases],
            "source_dimension": model["source_dimension"], "expected_dimension": dimension,
            "model_member_id": model["member_id"],
            "catalog_path": str(args.catalog), "catalog_sha256_at_start": catalog_sha,
            "kernel": [1] * 8,
            "external_matrix": "first seven rows I_7; eighth row (-1,-1,-1,-1,-1,-1,-1)",
            "base_field": "QQ", "sage_version": SAGE_VERSION,
            "incidence_monomial_order": "lex, u1,u2,u3 before all twelve target variables",
            "groebner_algorithm": "singular:slimgb", "image_monomial_order": "degrevlex",
            "resolution_algorithm": args.resolution_algorithm,
            "singular_resolution_command": RESOLUTION_COMMAND[args.resolution_algorithm],
            "complete_standard_chart_cover": False, "all_charts_cm_certified": False,
            "chart": [],
        }
    result.update(pid=os.getpid(), status="running", resumed_utc=timestamp())
    result["exact_symmetry_transport_enabled"] = True
    result["source_automorphisms_fixing_eight"] = [list(permutation) for permutation in automorphisms]
    result["standard_chart_orbit_count"] = len({
        min(tuple(sorted(permutation[label - 1] for label in pivot)) for permutation in automorphisms)
        for pivot in PIVOTS
    })
    persist(args.output, case, result)
    pivots = [tuple(args.pivot)] if args.pivot else PIVOTS

    for pivot in pivots:
        saved = next((record for record in result["chart"] if tuple(record["pivot"]) == pivot), None)
        if saved and saved.get("stage") == "complete":
            continue

        def save(record):
            result["chart"] = [entry for entry in result["chart"] if tuple(entry["pivot"]) != pivot]
            result["chart"].append(record)
            result["chart"].sort(key=lambda entry: entry["pivot"])
            result["live_pivot"] = list(pivot)
            result["live_stage"] = record["stage"]
            persist(args.output, case, result)

        try:
            transported = transported_certificate(
                pivot, [entry for entry in result["chart"] if entry.get("stage") == "complete"],
                automorphisms,
            )
            if transported is not None:
                save(transported)
                print(f"{pivot}: exact transport from {transported['transport']['representative_pivot']}", flush=True)
                continue
            if args.transport_only:
                continue
            chart_certificate(pivot, nonbases, dimension, args.resolution_algorithm, saved, save,
                              args.reverse_resolution_variables, args.row_major_resolution_variables)
        except Exception as error:
            failed = next((entry for entry in result["chart"] if tuple(entry["pivot"]) == pivot), {"pivot": list(pivot)})
            failed.update(stage="failed", cm_certified=False,
                          error=f"{type(error).__name__}: {error}", traceback=traceback.format_exc())
            save(failed)
            print(f"{case} {pivot}: NOT CERTIFIED: {error}", flush=True)

    completed = [entry for entry in result["chart"] if entry.get("stage") == "complete"]
    result["complete_standard_chart_cover"] = sorted(tuple(entry["pivot"]) for entry in completed) == PIVOTS
    result["all_charts_cm_certified"] = result["complete_standard_chart_cover"] and all(entry["cm_certified"] for entry in completed)
    result["nonempty_chart_count"] = sum(not entry["empty"] for entry in completed)
    result["empty_chart_count"] = sum(entry["empty"] for entry in completed)
    result["transported_chart_count"] = sum(entry.get("certificate_method") == "source_automorphism_transport" for entry in completed)
    result["direct_chart_count"] = len(completed) - result["transported_chart_count"]
    completed_pivots = {tuple(entry["pivot"]) for entry in completed}
    unresolved = [pivot for pivot in PIVOTS if pivot not in completed_pivots]
    result["unresolved_standard_chart"] = [list(pivot) for pivot in unresolved]
    result["unresolved_chart_orbit_representative"] = [list(pivot) for pivot in sorted({
        min(tuple(sorted(permutation[label - 1] for label in pivot)) for permutation in automorphisms)
        for pivot in unresolved
    })]
    result["status"] = "certified" if result["all_charts_cm_certified"] else "incomplete_or_not_certified"
    result["finished_utc"] = timestamp()
    result.pop("live_pivot", None)
    result.pop("live_stage", None)
    persist(args.output, case, result)
    print(f"CASE {case}: {result['status']}, completed charts={len(completed)}", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", nargs="+", required=True, type=int)
    parser.add_argument("--catalog", type=Path, default=Path("work/rank-three/endpoint-height-class.json"))
    parser.add_argument("--output", type=Path, default=Path("work/endpoint-height-cm.json"))
    parser.add_argument("--resolution-algorithm", choices=RESOLUTION_COMMAND, default="heuristic")
    parser.add_argument("--pivot", nargs=3, type=int)
    parser.add_argument("--reverse-resolution-variables", action="store_true")
    parser.add_argument("--row-major-resolution-variables", action="store_true")
    parser.add_argument("--transport-only", action="store_true")
    args = parser.parse_args()
    catalog_bytes = args.catalog.read_bytes()
    catalog = json.loads(catalog_bytes)
    models = {entry["representative_source_id"]: entry for entry in catalog["record"]}
    for case in args.case:
        assert case in models and not models[case]["multiplicity_free"]
        run_case(args, case, models[case], hashlib.sha256(catalog_bytes).hexdigest())


if __name__ == "__main__":
    main()
