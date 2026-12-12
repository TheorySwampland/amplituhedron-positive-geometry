"""Compare a pinned Lean source tree and prepare a local review packet.

This command reads Git objects. It never checks out files, changes a remote,
invokes Lean, publishes a packet, or starts an automated task.
"""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from pathlib import Path, PurePosixPath
from subprocess import check_output
from tempfile import mkdtemp
import json
import re
import tarfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from review import staged_record

BASE = Path(__file__).resolve().parents[1]
REPOSITORY = BASE.parents[1]
PROJECT = "research/recursive-boundary-lean/output/lean"
LOCK = BASE / "lean-source.json"
INDEX = BASE / "lean-index.md"
RELATIVE = "../../" + PROJECT + "/"
CORE = {"lakefile.toml", "lake-manifest.json", "lean-toolchain",
        "PaperLib/LICENSE", "PaperLib/Topology/BorsukUlam/ORIGIN",
        "license/TauCeti-LICENSE"}
PAPERS = ("paper-en", "paper-zh", "significance-en", "significance-zh")
TEX = PAPERS + ("format", "reference", "scope-en", "scope-zh", "brief-scope-en",
                "brief-scope-zh", "divisor-en", "divisor-zh")
MARKDOWN = ("lean-map.md", "lean-index.md", "prior-art.md", "verification.md", "reproduce.md")


def digest(data):
    return sha256(data).hexdigest()


def git(*args):
    return check_output(["git", "-C", REPOSITORY, *args])


def source_at(rev):
    if not re.fullmatch("[0-9a-f]{40}", rev):
        raise ValueError("A full Git commit ID is required")
    tree = rev + ":" + PROJECT
    raw = git("archive", "--format=tar", tree)
    files = {}
    with tarfile.open(fileobj=BytesIO(raw), mode="r:") as archive:
        for member in archive:
            name = member.name
            path = PurePosixPath(name)
            if path.is_absolute() or ".." in path.parts:
                raise ValueError("Unexpected source path")
            if not member.isfile():
                if not member.isdir():
                    raise ValueError("Only regular files and directories are supported")
                continue
            # Keep third-party licenses and modification notices byte for byte.
            lean_file = (name == "Boundary.lean" or
                         (path.parts[0] in ("Boundary", "PaperLib", "audit") and path.suffix == ".lean"))
            audit_printout = path.parts[0] == "audit" and path.suffix == ".txt"
            if name in CORE or path.parts[0] == "license" or lean_file or audit_printout:
                files[name] = archive.extractfile(member).read()
    missing = CORE.difference(files)
    if missing or "Boundary/Basic.lean" not in files or not any(n.startswith("license/") for n in files):
        raise ValueError(f"Missing source or dependency records {missing}")
    return audited_closure(files)


LOCAL_IMPORT = re.compile(
    r"^(?:public )?import\s+(Boundary(?:\.\w+)*|PaperLib(?:\.\w+)*)\s*$", re.M)


def audited_closure(files):
    """Export the local imports of the documented builds and recorded audits."""
    audits = {n.removesuffix(".txt") + ".lean" for n in files
              if n.startswith("audit/") and n.endswith(".txt")}
    expected = {f"audit/{name}.lean" for name in
                ("Kernel", "Result", "Projective", "Global", "Trace", "Normal", "Atlas6")}
    if not expected.issubset(audits):
        raise ValueError(f"Missing transcripts for {sorted(expected.difference(audits))}")
    found = reachable(files, audits | {"Boundary.lean"})
    return {n: files[n] for n in sorted(files) if not n.endswith(".lean") or n in found}


def reachable(files, roots):
    pending = list(roots)
    found = set()
    while pending:
        name = pending.pop()
        if name in found:
            continue
        if name not in files:
            raise ValueError(f"Missing local import or audit source {name}")
        found.add(name)
        pending.extend(m.replace(".", "/") + ".lean"
                       for m in LOCAL_IMPORT.findall(files[name].decode()))
    return found


def module_index(files):
    """List the actual import routes. Import does not imply use of each result."""
    titles = {
        "Boundary": "Library entry importing " + " and ".join(
            LOCAL_IMPORT.findall(files["Boundary.lean"].decode())),
        "Adjacent": "Signed additions between neighboring columns",
        "AtlasChart": "Leading-row basis and the complete chart image",
        "Basic": "Positive matrices, nonnegative sources and the sample",
        "Bichart": "Rational coordinates on inverse open domains",
        "Bracket": "Bracket expansion and sign constraints",
        "CauchyBinet": "Finite Cauchy–Binet identities adapted from OpenAI",
        "ChartData": "The two graph conditions at the reference point",
        "Factor": "Factorization of the four bracket numerators",
        "Flatten": "Matrices and indexed coordinates",
        "Generic": "Real Zariski open sets and the quantifiers on size",
        "GraphMap": "Rationality of the row map and its inverse",
        "Leaf": "Two-row frames in the six-dimensional quotient",
        "LeafInverse": "Solving the equations for the weight columns",
        "RowEquation": "The two row conditions at the central locus",
        "Shuffle": "The permutation sign for selected external rows",
        "Source": "The strict core and its ten-column expansion",
        "Sparse": "Nonnegativity of the sparse source",
        "Stack": "Brackets of frames with two adjacent label pairs",
        "Witness": "Maximal minors detecting the four openings",
        "Sample": "A strictly positive external matrix of size ten by eight",
        "AntipodalSphere": "Antipodal action and spheres",
        "KuhnParity": "Kuhn triangulation and the parity lemma",
    }
    programs = sorted(n for n in files if n.startswith("audit/") and n.endswith(".lean"))
    imports = {PurePosixPath(n).stem: reachable(files, {n}) for n in programs}
    lines = [
        "# Lean module index", "",
        "The [proof map](lean-map.md) explains hypotheses and the [verification record]"
        "(verification.md) identifies conclusions. The [inventory](lean-source.json) fixes "
        "the file bytes. Each row below links to one included local source.", "",
        "The right column lists audit programs that import the module directly or indirectly. "
        "It does not count a theorem as used merely because the module was imported. "
        "The entry module is listed separately from the audit programs.", "",
        "右栏记录哪些审计入口直接或间接导入了该模块。某个模块出现在导入链中，不能据此断言"
        "其中全部定理都用于主结论。请对照[定理映射](lean-map.md)和[核验记录](verification.md)阅读。", "",
        "## Audit entry", "", "| Program | Printed types and axioms | Local modules imported |",
        "| --- | --- | ---: |",
    ]
    for name in programs:
        key = PurePosixPath(name).stem
        printed = name.removesuffix(".lean") + ".txt"
        lines.append(f"| [{key}]({RELATIVE}{name}) | [{key}.txt]({RELATIVE}{printed}) "
                     f"| {len(imports[key]) - 1} |")
    for folder, label in (("Boundary", "Boundary"), ("PaperLib", "PaperLib")):
        lines += ["", "## " + label, "", "| Source | Subject | Imported by |", "| --- | --- | --- |"]
        for name, data in files.items():
            if not name.endswith(".lean") or not (name.startswith(folder + "/") or name == folder + ".lean"):
                continue
            stem = PurePosixPath(name).stem
            heading = re.search(r"^# (.+)$", data.decode(), re.M)
            title = titles.get(stem, heading[1] if heading else "")
            if not title or "|" in title:
                raise ValueError(f"Check the module description for {name}")
            clients = ", ".join(k for k, paths in imports.items() if name in paths)
            if not clients and name != "Boundary.lean":
                raise ValueError(f"Unmapped module {name}")
            lines.append(f"| [{stem}]({RELATIVE}{name}) | {title} | {clients or 'Library entry'} |")
    return "\n".join(lines) + "\n"


def record(rev, files):
    return {
        "commit": rev,
        "tree": git("rev-parse", rev + ":" + PROJECT).decode().strip(),
        "toolchain": files["lean-toolchain"].decode().strip(),
        "sha256": {name: digest(data) for name, data in files.items()},
    }


def check_printout(files, name):
    """Check the text of an existing Lean audit. This is not a kernel replay."""
    source = files[name.removesuffix(".txt") + ".lean"].decode()
    log = files[name].decode()
    if re.search(r"(?:error:|sorryAx|/Users/|/home/|file://)", log):
        raise ValueError(f"Check failed or nonportable audit {name}")
    requests = re.findall(r"^#print axioms (\S+)", source, re.M)
    pattern = r"^'([^'\n]+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)"
    printed = re.findall(pattern, log, re.M)
    if len(requests) != len(printed) or not requests:
        raise ValueError(f"Incomplete axiom output in {name}")
    combined = set()
    for requested, (full, raw) in zip(requests, printed, strict=True):
        if not (full == requested or full.endswith("." + requested)):
            raise ValueError(f"Unexpected declaration {full} in {name}, expected {requested}")
        ax = {re.sub(r"\.\{[^}]*\}$", "", a.strip()) for a in raw.split(",") if a.strip()}
        combined.update(ax)
    if combined.difference({"propext", "Classical.choice", "Quot.sound"}):
        raise ValueError(f"Inspect the axiom list in {name}: {sorted(combined)}")
    print(f"{name}: {len(printed)} recorded queries, {sorted(combined)}")
    return [full for full, _ in printed]


def inspect_sources(files):
    modules = set()
    imports = set()
    for name, data in files.items():
        if not name.endswith(".lean"):
            continue
        modules.add(name.removesuffix(".lean").replace("/", "."))
        code = data.decode()
        imports.update(LOCAL_IMPORT.findall(code))
    if not imports.issubset(modules):
        raise ValueError(f"Missing local imports {sorted(imports - modules)}")
    print(f"{len(files)} pinned files, {len(modules)} Lean files, {len(imports)} local import targets")
    declarations = []
    for name in files:
        if name.startswith("audit/") and name.endswith(".txt"):
            declarations.extend(check_printout(files, name))
    print(f"{len(declarations)} queries on {len(set(declarations))} distinct declaration names")


def local_archive(output, scratch):
    """Make a portable ZIP with stable entry metadata and verify its bytes."""
    buffer = BytesIO()
    root = "four-wall-boundary/"
    with ZipFile(buffer, "w") as packet:
        for name, data in sorted(output.items()):
            entry = ZipInfo(root + name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            packet.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=6)
    data = buffer.getvalue()
    checksum = digest(data)
    location = scratch / f"four-wall-boundary-{checksum[:12]}.zip"
    if location.is_symlink():
        raise ValueError("Refusing a redirected packet path")
    if not location.exists():
        with location.open("xb") as target:
            target.write(data)
    if digest(location.read_bytes()) != checksum:
        raise ValueError("A different archive is already present")
    with ZipFile(location) as packet:
        if sorted(packet.namelist()) != [root + n for n in sorted(output)]:
            raise ValueError("Unexpected ZIP inventory")
        for name, file_data in output.items():
            if packet.read(root + name) != file_data:
                raise ValueError(f"Archive differs at {name}")
    print(f"Local ZIP: {location.relative_to(BASE)}")
    print(f"ZIP SHA-256: {checksum}")


def write_local(files):
    # Deliberately no Git history, hidden files, caches, submission utilities or private work notes.
    receipt = BASE / "output" / "review.json"
    if json.loads(receipt.read_text()) != staged_record():
        raise ValueError("TeX or PDF changed after staging. Rebuild affected documents and run review.py --stage")
    output = {f"lean/{name}": data for name, data in files.items()}
    for name in TEX:
        output[name + ".tex"] = (BASE / (name + ".tex")).read_bytes()
    for name in PAPERS:
        local = "output/pdf/" + name + ".pdf"
        output[local] = (BASE / local).read_bytes()
    for name in MARKDOWN:
        text = (BASE / name).read_text().replace(RELATIVE, "lean/")
        output[name] = text.encode()
    for name in ("script/certificate.py", "script/review.py", "lean-source.json", "output/review.json"):
        output[name] = (BASE / name).read_bytes()
    output["README.md"] = output["reproduce.md"]
    for name, data in output.items():
        if name.endswith(".md"):
            for target in re.findall(r"\]\(([^)]+)\)", data.decode()):
                if target.startswith("https://") or target.startswith("#"):
                    continue
                if target == "lean/":
                    continue
                local, _, anchor = target.partition("#")
                if local not in output:
                    raise ValueError(f"Unresolved packet link in {name}: {target}")
                if anchor.startswith("L"):
                    span = re.fullmatch(r"L(\d+)(?:-L(\d+))?", anchor)
                    if not span:
                        raise ValueError(f"Invalid line range {target}")
                    first = int(span.group(1))
                    last = int(span.group(2) or first)
                    if not 1 <= first <= last <= len(output[local].splitlines()):
                        raise ValueError(f"Out-of-range link in {name}: {target}")
    output["SHA256SUMS"] = "".join(
        f"{digest(data)}  {name}\n" for name, data in sorted(output.items())).encode()
    scratch = BASE / "tmp"
    scratch.mkdir(exist_ok=True)
    if scratch.is_symlink():
        raise ValueError("Do not follow a redirected scratch folder")
    directory = Path(mkdtemp(prefix="review-", dir=scratch))
    for name, data in output.items():
        file = directory / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(data)
        if file.read_bytes() != data:
            raise OSError(name)
    print(f"Local packet only: {directory.relative_to(BASE)}")
    local_archive(output, scratch)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--pin", metavar="COMMIT", help="write a new source inventory in this sidecar")
    action.add_argument("--assemble", action="store_true", help="prepare a local copy and checked ZIP under tmp")
    args = parser.parse_args()
    saved = None if args.pin else json.loads(LOCK.read_text())
    rev = args.pin or saved["commit"]
    tracked = source_at(rev)
    inventory = record(rev, tracked)
    inspect_sources(tracked)
    index = module_index(tracked)
    if args.pin:
        LOCK.write_text(json.dumps(inventory, indent=2, ensure_ascii=False) + "\n")
        INDEX.write_text(index)
    elif inventory != saved or index != INDEX.read_text():
        raise ValueError("Inventory or module index differs from the pinned Git object")
    print(f"Lean source commit {rev}")
    if args.assemble:
        write_local(tracked)
