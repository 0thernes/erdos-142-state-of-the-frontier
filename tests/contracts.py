"""Deterministic tests of mathematical examples, finite checks and version contracts."""

import csv
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]


def require(x, why):
    if not x:
        raise ValueError(why)


def data(n):
    return json.loads((root / "data" / (n + ".json")).read_bytes())


def okword(s, k, d):
    return all(
        any(s[(i + j * t) % len(s)] == "0" for j in range(k))
        for i in range(len(s))
        for t in range(1, d + 1)
    )


def oracle(s, k, d):
    full = s * (k * d + 1)
    for step in range(1, d + 1):
        for i in range(len(s)):
            if full[i : i + k * step : step] == "1" * k:
                return False
    return True


def properties():
    rng = random.Random(142)
    for _ in range(1200):
        n = rng.randrange(1, 26)
        k = rng.randrange(3, 9)
        d = rng.randrange(1, 15)
        s = "".join(rng.choice("01") for _ in range(n))
        ref = oracle(s, k, d)
        require(
            ref
            == okword(s, k, d)
            == okword(s[::-1], k, d)
            == okword(s[1:] + s[:1], k, d),
            s,
        )
        if not ref:
            require(not okword(s, k, d + 1), "monotonicity")
    require(not okword("1", 3, 1), "period-one repeated residue")
    cuts = {(r["k"], r["D"]): r for r in data("cutoffs")}
    require(
        len(cuts) == 226
        and all(v["status"] == "Both sides checked" for v in cuts.values()),
        "scope",
    )
    for r in data("ratios"):
        i = r["id"]
        require(
            Q(r["summary"]) == Q(cuts[3, 2 * i]["density"]) / Q(cuts[3, i]["density"]),
            i,
        )
    require(
        len(data("ratios")) == 42 and not okword(cuts[3, 12]["word"], 3, 13), "boundary"
    )
    require(268**2 - 76618 == -4794, "tail")
    require(Q(952, 2475) - Q(8, 21) == Q(64, 17325), "round-three gap")
    require(Q(22829073, 2500000) * 3 + 4 == Q("31.3948876"), "remainder")
    x = math.sqrt(2 * math.log2(69))
    loss = lambda d: math.log(2) * (d - x) ** 2 / d * math.sqrt(math.log(69))
    require(round(x) == 3 and loss(3) > 0.102015 > loss(4), "rounding")
    require(
        math.isclose(6 * math.log2(5 / 3) ** (1 / 3), 5.41959692926, rel_tol=1e-10),
        "coefficient",
    )
    S = {sum(v * 3**i for i, v in enumerate(t)) for t in product(range(2), repeat=3)}
    require(
        all(
            any(2 * y - z == n for z, y in combinations(sorted(S), 2))
            for n in range(14, 27)
        ),
        "index",
    )
    require(all(2 * y - z != 27 for z, y in combinations(sorted(S), 2)), "last point")


def version_fields(v, read):
    require(re.fullmatch(r"\d+\.\d+\.\d+", v), "VERSION")
    release = (
        "https://github.com/0thernes/erdos-142-state-of-the-frontier/releases/tag/v" + v
    )
    cff = read("CITATION.cff")
    require(cff.splitlines()[0] == "cff-version: 1.2.0", "CFF schema")
    # Match the two release fields, never the independent cff-version schema.
    for field, value in (("version", v), ("url", release)):
        matches = re.findall(rf'^( *){field}: "([^"]+)"$', cff, re.MULTILINE)
        require(matches == [("", value), ("  ", value)], ("CITATION.cff", field))
    headings = re.findall(r"^## (.+)$", read("CHANGELOG.md"), re.MULTILINE)
    require(
        len(headings) >= 2
        and headings[0] == "Unreleased"
        and headings[1].split()[0] == v,
        "newest CHANGELOG heading",
    )
    readme = read("README.md")
    require(f"[![Edition {v}](docs/edition.svg)]({release})" in readme, "badge link")
    require(f"Research edition **{v}**" in readme, "README edition")
    require(
        read("paper/edition.tex").strip() == r"\def\edition{" + v + "}", "TeX edition"
    )
    for filename in ("Report.md", "Dossier.md"):
        require(
            re.findall(r"Edition (\d+\.\d+\.\d+)", read(filename).splitlines()[2])
            == [v],
            (filename, "opening edition"),
        )
    for aux in (
        "docs/SCHOLARLY_REVIEW.md",
        "docs/PAPER_REVIEW.md",
        "finite-check/README.md",
        "portfolio-check/README.md",
    ):
        head = "\n".join(read(aux).splitlines()[:5])
        require(f"Edition {v}" in head, (aux, "auxiliary edition header"))
    require(f"EDITION {v}</span>" in read("Lab.html"), "lab heading")
    require(f"&nbsp; v{v}</span>" in read("Atlas.html"), "atlas heading")
    badge = read("docs/edition.svg")
    require(
        f"<title>edition {v}</title>" in badge
        and f">{v}</text>" in badge
        and f'aria-label="edition {v}"' in badge,
        "edition badge",
    )


def tag_check(v):
    tag = os.environ.get("GITHUB_REF", "")
    if tag.startswith("refs/tags/"):
        require(tag == "refs/tags/v" + v, tag)
    # A portable ZIP has no Git metadata. Pre-release checkouts may have a
    # new VERSION staged while HEAD still denotes the preceding tagged release.
    if not (root / ".git").exists() or not shutil.which("git"):
        return

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=root, text=True).strip()

    if git("show", "HEAD:VERSION") != v:
        return
    tags = git("tag", "--points-at", "HEAD", "--list", "v[0-9]*").splitlines()
    if tags:
        require(tags == ["v" + v], ("tags at HEAD", tags))
        latest = git(
            "tag", "--merged", "HEAD", "--sort=-v:refname", "--list", "v[0-9]*"
        )
        require(latest.splitlines()[0] == "v" + v, "latest reachable version tag")


def compare_sources(row):
    sources = row["sources"]
    require(isinstance(sources, list) and sources, (row["id"], "missing sources"))
    require(len(set(sources)) == len(sources), (row["id"], "duplicate source"))
    for url in sources:
        parts = urlsplit(url)
        require(
            parts.scheme == "https"
            and parts.hostname
            and parts.username is None
            and not any(c.isspace() for c in url),
            (row["id"], "invalid source"),
        )


def publication_controls():
    """An internally consistent digest list must not conceal a stale edition."""
    sys.path.insert(0, str(root))
    from release import checked_manifest

    manifest = (root / "SHA256SUMS").read_bytes()
    names = [line.split("  ", 1)[1] for line in manifest.decode("utf8").splitlines()]
    payload = {name: (root / name).read_bytes() for name in names}
    payload["SHA256SUMS"] = manifest
    require(checked_manifest(payload) == manifest, "unmodified publication")
    audit = "data/edition-audit.csv"
    rows = payload[audit].splitlines(keepends=True)
    for name, value, expected in [
        ("README.md", payload["README.md"] + b"\nChanged chapter\n", "Consolidated text"),
        ("llms-full.txt", payload["llms-full.txt"][:-1], "Consolidated text"),
        ("VERSION", b"stale\n", "Stale edition hash"),
        (audit, payload[audit] + rows[1], "Duplicate edition row"),
        ("unlisted.md", b"example\n", "Edition inventory"),
    ]:
        try:
            checked_manifest({**payload, name: value})
        except ValueError as error:
            require(expected in str(error), f"Wrong rejection for {name}: {error}")
        else:
            raise ValueError(f"Accepted altered publication input {name}")
    print("PASS staged publication and five negative controls")


def negative_controls():
    # These fixtures run without openpyxl, Git metadata, browsers or writes.
    sys.path.insert(0, str(root))
    from verify import check_sheet

    def rejects(fn, *args):
        try:
            fn(*args)
        except ValueError:
            return
        raise ValueError(f"{fn.__name__} accepted a damaged fixture")

    rejects(compare_sources, {"id": "F17", "sources": ["https://example.org"] * 2})
    rejects(compare_sources, {"id": "F17", "sources": ["https://"]})
    v = (root / "VERSION").read_text().strip()
    for file, field in (
        ("CITATION.cff", 'version: "' + v + '"'),
        ("CHANGELOG.md", "## " + v),
    ):

        def altered(name, file=file, field=field):
            text = (root / name).read_text(encoding="utf8")
            return (
                text.replace(field, field.replace(v, "0.0.0"), 1)
                if name == file
                else text
            )

        rejects(version_fields, v, altered)

    def cell(value, kind="s"):
        return SimpleNamespace(value=value, data_type=kind)

    def sheet(header, row):
        return SimpleNamespace(title="Fixture", iter_rows=lambda: iter([header, row]))

    records = [{"id": 1, "flag": False}]
    names = [cell("id"), cell("flag")]
    values = [cell(1, "n"), cell(False, "b")]
    check_sheet(sheet(names, values), records)
    rejects(check_sheet, sheet(names[:1], values[:1]), records)
    rejects(check_sheet, sheet(names[:1] * 2, values[:1] * 2), records)
    rejects(check_sheet, sheet(names, [cell(True, "b"), values[1]]), records)
    rejects(check_sheet, sheet(names, [values[0], cell(0, "n")]), records)
    rejects(check_sheet, sheet(names, [cell("=1", "f"), values[1]]), records)
    print("PASS nine negative controls for sources, release fields and record sheets")


def edition():
    v = (root / "VERSION").read_text().strip()
    version_fields(v, lambda name: (root / name).read_text(encoding="utf8"))
    tag_check(v)
    for k, n in [
        ("inputs", 14),
        ("corrections", 23),
        ("release-review", 43),
        ("ratios", 42),
    ]:
        records = data(k)
        require(len(records) == len({r["id"] for r in records}) == n, k)
    require(
        "Apache 2.0" in (root / "docs/license.svg").read_text(encoding="utf8"),
        "license",
    )
    for name, limit in [("Atlas.html", 10 * 1024 * 1024), ("Lab.html", 100 * 1024)]:
        n = (root / name).stat().st_size
        print(
            name,
            n,
            "bytes, advisory budget",
            limit,
            "within" if n <= limit else "above",
        )
    rows = json.loads((root / "repo.yaml").read_bytes())["items"]
    require(len(rows) == 90, "items")
    for k, row in rows.items():
        require((root / row["evidence"]).exists() or row["evidence"] == "SHA256SUMS", k)
    with (root / "data/paths.csv").open(encoding="utf-8-sig") as f:
        paths = list(csv.DictReader(f))
    for suffix in (".lean", ".pdf", ""):
        part = [r for r in paths if r["path"].endswith(suffix)]
        require(
            (len(part), len({r["git_blob"] for r in part}))
            == {".lean": (1435, 1046), ".pdf": (212, 141), "": (6499, 5014)}[suffix],
            suffix,
        )
    comparisons = data("comparisons")
    require(
        len(comparisons) == 22 and len({r["kind"] for r in comparisons}) == 5,
        "field coverage",
    )
    for i, r in enumerate(comparisons, 1):
        require(r["id"] == f"F{i:02d}", r["id"])
        compare_sources(r)
    for n in [
        "findings",
        "bounds",
        "cutoffs",
        "papers",
        "studies",
        "roadmap",
        "claims",
        "gaps",
        "conflicts",
        "replays",
        "ratios",
        "inputs",
        "corrections",
    ]:
        require(len(data(n)) > 0, n)
    print(
        "PASS edition, 1,200 seeded differential tests, reflection, translation and exact boundaries"
    )


if __name__ == "__main__":
    properties()
    edition()
    negative_controls()
    publication_controls()
