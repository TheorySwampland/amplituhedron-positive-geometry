"""Check bilingual source, final TeX logs, PDF metadata and selected layout signals.

Run after latexmk. This program neither invokes TeX nor touches a Lean build.
With --stage it copies only the four successfully checked PDFs to output/pdf.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import json
import re
from shutil import copyfile
from subprocess import check_output
from xml.etree import ElementTree

BASE = Path(__file__).resolve().parents[1]
AUX = BASE / ".aux"
PDF = BASE / "output" / "pdf"
ITEMS = ("paper-en", "paper-zh", "significance-en", "significance-zh")
DISPLAY = re.compile(r"\\begin\{equation\}.*?\\end\{equation\}|\\\[.*?\\\]", re.S)
FORBIDDEN = re.compile(
    r"/(?:Users|home|private|tmp)/|[A-Z]:\\Users\\|file://|localhost|"
    r"\b(?:codex\d*|owner|lacia|t[0-9]{2}[a-z0-9]|paper-6)\b|"
    r"\.lock\b|\.synctex|@{2}|\.{2}/|(?:TODO|FIXME|TBD)\b", re.I)
BAD_LOG = re.compile(r"Warning:|Error:|Overfull |Underfull |Missing character:|"
                     r"^! |undefined references|undefined citations|Rerun to get", re.M)


def require(test, message):
    if not test:
        raise ValueError(message)


def source(name):
    files = [name]
    if name.startswith("paper-"):
        files += ["scope-" + name[-2:], "divisor-" + name[-2:]]
    else:
        files += ["brief-scope-" + name[-2:]]
    return "\n".join((BASE / (s + ".tex")).read_text() for s in files)


def structure(text):
    labels = re.findall(r"\\label\{([^}]+)\}", text)
    refs = re.findall(r"\\(?:eq)?ref\{([^}]+)\}", text)
    citations = re.findall(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}", text)
    keys = [key for item in citations for key in item.split(",")]
    require(len(set(labels)) == len(labels), "Duplicated label")
    require(not set(refs).difference(labels), "Undefined internal reference")
    require(not FORBIDDEN.search(text), "Source needs an anonymity or placeholder review")
    return labels, sorted(refs), sorted(keys), DISPLAY.findall(text)


def sources():
    bib = (BASE / "reference.tex").read_text()
    for genre in ("paper", "significance"):
        en, zh = (structure(source(genre + "-" + language)) for language in ("en", "zh"))
        for item, a, b in zip(("labels", "references", "citations", "displays"), en, zh, strict=True):
            require(a == b, f"Check bilingual {genre} {item}")
        chosen = re.sub(r"\\ifbrief\\else(.*?)\\fi", r"\1" if genre == "paper" else "", bib, flags=re.S)
        keys = re.findall(r"\\bibitem\{([^}]+)\}", chosen)
        require(len(keys) == len(set(keys)), f"Repeated key in {genre}")
        require(set(keys) == set(en[2]), f"Check {genre} bibliography: {set(keys) ^ set(en[2])}")
        print(f"{genre}: {len(en[0])} labels, {len(en[3])} matched displays, {len(keys)} references")


def read(*command):
    return check_output(command, text=True, encoding="utf-8")


def dependencies(name):
    deps = [name, "format", "reference"]
    if name.startswith("paper-"):
        deps += ["scope-" + name[-2:], "divisor-" + name[-2:]]
    else:
        deps += ["brief-scope-" + name[-2:]]
    return [BASE / (dep + ".tex") for dep in deps]


def fingerprint(path):
    return sha256(path.read_bytes()).hexdigest()


def staged_record():
    return {name: {"file": fingerprint(PDF / (name + ".pdf")),
                   "input": {p.name: fingerprint(p) for p in dependencies(name)}}
            for name in ITEMS}


def numbering(name):
    data = (AUX / (name + ".aux")).read_text()
    numbered = dict(re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}", data, re.M))
    bibliography = dict(re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", data, re.M))
    labels, _, citations, _ = structure(source(name))
    require(set(labels) == set(numbered), f"{name}: check numbered labels")
    require(set(citations) == set(bibliography), f"{name}: check numbered bibliography")
    if name.startswith("paper-"):
        # These references are also used by the independent proof map.
        cited = {"thm:main": "1.1", "lem:flag": "2.2", "sec:fraction": "6.3",
                 "sec:twoframes": "7.1", "thm:test": "7.1", "sec:scope": "7.3",
                 "sec:planes": "7.4", "thm:planes": "7.2",
                 "sec:normaltest": "7.5", "thm:normaltest": "7.3",
                 "thm:divisor": "A.1", "eq:rec": "2", "eq:sample": "30",
                 "eq:frames": "31", "eq:graph": "32", "eq:samplegram": "33",
                 "eq:poly": "34", "eq:rank": "35", "eq:necessary": "36",
                 "eq:failure": "37"}
        require(cited.items() <= numbered.items(), f"{name}: check proof map numbering")
    return numbered, bibliography


def inspect(name):
    pdf = AUX / (name + ".pdf")
    log = (AUX / (name + ".log")).read_text()
    for dep in dependencies(name):
        require(pdf.stat().st_mtime_ns >= dep.stat().st_mtime_ns,
                f"Recompile {name} after {dep.name}")
    errors = BAD_LOG.findall(log)
    require(not errors and "Output written on" in log, f"{name}: inspect TeX log {errors}")
    info = read("pdfinfo", pdf)
    meta = read("pdfinfo", "-meta", pdf)
    urls = set(re.findall(r"Annotation\s+(\S+)", read("pdfinfo", "-url", pdf)))
    require(not any("theoretical-physics-research-atlas" in url.lower() for url in urls),
            f"{name}: use the versioned Atlas citation without a private URL")
    body = read("pdftotext", "-layout", pdf, "-")
    require(not re.search(r"^Author:\s*\S+", info, re.M), f"{name}: author field")
    require(not FORBIDDEN.search(info + meta + body + "\n".join(urls)), f"{name}: unexpected private text")
    require("??" not in body and "\ufffd" not in body, f"{name}: text extraction")
    require(all(url.startswith("https://") for url in urls) and len(urls) >= 10,
            f"{name}: expected public bibliographic URLs")
    fonts = read("pdffonts", pdf).splitlines()[2:]
    require(fonts and all(row.split()[-5] == "yes" for row in fonts if row.strip()),
            f"{name}: unembedded font")
    xml = ElementTree.fromstring(read("pdftotext", "-bbox", pdf, "-"))
    pages = xml.findall(".//{*}page")
    require(pages, f"{name}: no pages")
    counts = []
    for i, page in enumerate(pages, 1):
        width, height = float(page.get("width")), float(page.get("height"))
        words = page.findall("{*}word")
        counts.append(sum(len(w.text or "") for w in words))
        for w in words:
            require(50 < float(w.get("xMin")) <= float(w.get("xMax")) < width - 50
                    and 10 < float(w.get("yMin")) < float(w.get("yMax")) < height - 10,
                    f"{name} p. {i}: review extents of {w.text!r}")
    require(min(counts) > 100, f"{name}: sparse page, check {counts}")
    shortest = counts.index(min(counts)) + 1
    print(f"{name}: {len(pages)} pages, {len(fonts)} embedded fonts, {len(urls)} links, "
          f"shortest text p. {shortest}, SHA-256 {sha256(pdf.read_bytes()).hexdigest()}")
    return urls


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--stage", action="store_true", help="copy checked PDFs to output/pdf")
    parser.add_argument("--source-only", action="store_true", help="skip PDF checks")
    args = parser.parse_args()
    require(not (args.source_only and args.stage), "Staging requires PDF checks")
    sources()
    if not args.source_only:
        links = [inspect(name) for name in ITEMS]
        require(links[0] == links[1] and links[2] == links[3], "Bilingual URL sets differ")
        for genre in ("paper", "significance"):
            require(numbering(genre + "-en") == numbering(genre + "-zh"),
                    f"{genre}: numbering differs by language")
        if args.stage:
            PDF.mkdir(parents=True, exist_ok=True)
            for name in ITEMS:
                copyfile(AUX / (name + ".pdf"), PDF / (name + ".pdf"))
            (PDF.parent / "review.json").write_text(json.dumps(staged_record(), indent=2) + "\n")
