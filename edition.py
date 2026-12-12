"""Build the version comparison from Git, or check it on an offline extraction."""

import csv
import hashlib
import io
import subprocess
import sys
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent
audit = "data/edition-audit.csv"
combined = "llms-full.txt"
special = {audit, "SHA256SUMS"}
chapters = (
    "README.md",
    "CLAIMS.md",
    "LIMITATIONS.md",
    "ERRATA.md",
    "REPLICATION.md",
    "AGENTS.md",
)
baseline = "5345e3ef5e8d303a6d01286c7199482490962a18"


def require(x, reason):
    if not x:
        raise ValueError(reason)


def guide():
    return (
        "\n\n---\n\n".join(
            (root / f).read_text(encoding="utf8").strip() for f in chapters
        ).encode()
        + b"\n"
    )


def git(*args):
    return (
        subprocess.check_output(["git", *args], cwd=root)
        .decode()
        .rstrip("\0")
        .split("\0")
    )


def role(path):
    if path in special:
        return "Integrity record generated at release"
    if path == "LICENSE.md":
        return "Replaced by LICENSE, NOTICE and external attribution"
    if path.startswith("receipts/"):
        return "Historical command evidence and interpretation"
    if path.startswith("data/"):
        return "Source register, observation or review record"
    if path.startswith("finite-check/"):
        return "Computational evidence and replay"
    if path.startswith("portfolio-check/") or path in (
        "catalog.json",
        "portfolio.json",
    ):
        return "Cross-project catalogue and examples"
    if path.startswith("formal/"):
        return "Pinned Lean evidence and dependency reports"
    if path.startswith(("paper/", "WhitePaper.")):
        return "Short paper and editable inputs"
    if path.startswith(("web/", "atlas-template", "report.css")):
        return "Browser presentation source"
    if path.startswith((".", "repo.yaml")):
        return "Repository settings or contribution process"
    if path.endswith((".pdf", ".html", ".xlsx", ".png")):
        return "Reader edition output"
    if path.endswith(".py"):
        return "Reproduction, publication or tests"
    return "Exposition, attribution or operating documentation"


def record(path, old, current):
    digest = ""
    if path not in current:
        change = "retired"
    elif path in special:
        change = "generated"
    else:
        raw = (root / path).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        blob = hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
        change = ("preserved" if old == blob else "revised") if old else "added"
    return [path, old, change, digest, role(path)]


def write():
    require(git("rev-parse", "v1.0.0^{commit}")[0].strip() == baseline, "baseline")
    old = {}
    for line in git("ls-tree", "-rz", "v1.0.0"):
        meta, name = line.split("\t", 1)
        old[name] = meta.split()[2]
    current = set(git("ls-files", "-z")) | special | {combined}
    (root / combined).write_bytes(guide())
    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["path", "v1_0_0_blob", "change", "edition_sha256", "role"])
    for path in sorted(set(old) | current):
        writer.writerow(record(path, old.get(path, ""), current))
    (root / audit).write_bytes(out.getvalue().encode())


def check():
    require((root / combined).read_bytes() == guide(), "Consolidated text differs")
    with (root / audit).open(encoding="utf8", newline="") as f:
        rows = list(csv.reader(f))[1:]
    current = {r[0] for r in rows if r[2] != "retired"}
    require(
        len(rows) == len(set(r[0] for r in rows))
        and sum(bool(r[1]) for r in rows) == 121,
        "File counts",
    )
    for r in rows:
        path = (root / r[0]).resolve()
        require(
            path.is_relative_to(root) and (r[2] == "retired" or path.is_file()), r[0]
        )
        require(record(r[0], r[1], current) == r, r[0])
    if (root / "SHA256SUMS").exists():
        listed = [
            r.split("  ", 1)[1]
            for r in (root / "SHA256SUMS").read_text(encoding="utf8").splitlines()
        ]
        require(
            len(listed) == len(set(listed)) and set(listed) | {"SHA256SUMS"} == current,
            "Manifest scope",
        )
    print(
        "PASS file inventory",
        len(current),
        "current",
        dict(Counter(r[2] for r in rows)),
    )


if __name__ == "__main__":
    if sys.argv[1:] == ["--write"]:
        write()
    elif len(sys.argv) == 1:
        check()
    else:
        raise SystemExit("Use edition.py [--write]")
