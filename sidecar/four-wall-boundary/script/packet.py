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

BASE = Path(__file__).resolve().parents[1]
REPOSITORY = BASE.parents[1]
PROJECT = "research/recursive-boundary-lean/output/lean"
LOCK = BASE / "lean-source.json"
RELATIVE = "../../" + PROJECT + "/"
CORE = {"lakefile.toml", "lake-manifest.json", "lean-toolchain",
        "PaperLib/LICENSE", "PaperLib/Topology/BorsukUlam/ORIGIN"}
PAPERS = ("paper-en", "paper-zh", "significance-en", "significance-zh")
TEX = PAPERS + ("format", "reference", "scope-en", "scope-zh", "brief-scope-en",
                "brief-scope-zh", "divisor-en", "divisor-zh")
MARKDOWN = ("lean-map.md", "prior-art.md", "verification.md", "reproduce.md")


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
            if name in CORE or path.parts[0] == "license" or lean_file:
                files[name] = archive.extractfile(member).read()
    missing = CORE.difference(files)
    if missing or "Boundary/Basic.lean" not in files or not any(n.startswith("license/") for n in files):
        raise ValueError(f"Missing source or dependency records {missing}")
    return dict(sorted(files.items()))


def record(rev, files):
    return {
        "commit": rev,
        "tree": git("rev-parse", rev + ":" + PROJECT).decode().strip(),
        "toolchain": files["lean-toolchain"].decode().strip(),
        "sha256": {name: digest(data) for name, data in files.items()},
    }


def inspect_sources(files):
    modules = set()
    imports = set()
    for name, data in files.items():
        if not name.endswith(".lean"):
            continue
        modules.add(name.removesuffix(".lean").replace("/", "."))
        code = data.decode()
        for m in re.finditer(r"^(?:public )?import\s+(Boundary(?:\.\w+)*|PaperLib(?:\.\w+)*)\s*$",
                             code, re.M):
            imports.add(m.group(1))
    if not imports.issubset(modules):
        raise ValueError(f"Missing local imports {sorted(imports - modules)}")
    print(f"{len(files)} pinned files, {len(modules)} Lean files, {len(imports)} local import targets")


def write_local(files):
    # Deliberately no Git history, hidden files, caches, submission utilities or private work notes.
    output = {f"lean/{name}": data for name, data in files.items()}
    for name in TEX:
        output[name + ".tex"] = (BASE / (name + ".tex")).read_bytes()
    for name in PAPERS:
        local = "output/pdf/" + name + ".pdf"
        output[local] = (BASE / local).read_bytes()
    for name in MARKDOWN:
        text = (BASE / name).read_text().replace(RELATIVE, "lean/")
        output[name] = text.encode()
    for name in ("script/certificate.py", "script/review.py", "lean-source.json"):
        output[name] = (BASE / name).read_bytes()
    output["README.md"] = output["reproduce.md"]
    for name, data in output.items():
        if name.endswith(".md"):
            for target in re.findall(r"\]\(([^)]+)\)", data.decode()):
                if target.startswith("https://") or target.startswith("#"):
                    continue
                if target == "lean/":
                    continue
                if target.split("#", 1)[0] not in output:
                    raise ValueError(f"Unresolved packet link in {name}: {target}")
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


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--pin", metavar="COMMIT", help="write a new source inventory in this sidecar")
    action.add_argument("--assemble", action="store_true", help="prepare a fresh local copy under tmp")
    args = parser.parse_args()
    saved = None if args.pin else json.loads(LOCK.read_text())
    rev = args.pin or saved["commit"]
    tracked = source_at(rev)
    inventory = record(rev, tracked)
    inspect_sources(tracked)
    if args.pin:
        LOCK.write_text(json.dumps(inventory, indent=2, ensure_ascii=False) + "\n")
    elif inventory != saved:
        raise ValueError("Inventory differs from the pinned Git object")
    print(f"Lean source commit {rev}")
    if args.assemble:
        write_local(tracked)
