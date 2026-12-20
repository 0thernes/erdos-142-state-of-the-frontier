"""Verify three pinned Lean sources and the precise axiom reports for six declarations."""

import argparse
import csv
import hashlib
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOOL = "leanprover/lean4:v4.35.0"
ATLAS = "58561c07aa30982ed1fe9545a3eb8e961358403e"
URL = "https://github.com/0thernes/erdos-142-atlas/blob/" + ATLAS + "/"
BLOBS = {
    "Witness70": "0a21be60ba8383ea64e35935c0f448ccb30912aa",
    "Chart5": "fa745e10ab84f1a6421bb4cb5060bc90d5bdd594",
    "Pencil54": "86cc0ad0df010145629a4f94020c232f26144c27",
}
BASIC = "propext, Quot.sound"
CHOICE = "propext, Classical.choice, Quot.sound"
REPORTS = {
    "Witness70": [("FivePointWitness.lower_bound", BASIC)],
    "Chart5": [("FivePointChart.right_iff_line", BASIC)],
    "Pencil54": [
        ("Pencil54.excludeEight", BASIC),
        ("Pencil54.largePlane", CHOICE),
        ("Pencil54.fromFlags", CHOICE),
        ("Pencil54.fourCases", CHOICE),
    ],
}


def check_rows(rows, name):
    path = "lab/h5_five/" + name + ".lean"
    matches = [
        (row["git_blob"], row["url"])
        for row in rows
        if row["repository"] == "atlas" and row["path"] == path
    ]
    if matches != [(BLOBS[name], URL + path)]:
        raise ValueError(f"{name} needs one matching pinned Atlas row")


def check_report(name, lines):
    expected = [
        f"'{theorem}' depends on axioms: [{axioms}]" for theorem, axioms in REPORTS[name]
    ]
    if lines != expected:
        raise ValueError(f"{name} expected {expected}, received {lines}")


def controls(rows, reports):
    def reject(fn, *args):
        try:
            fn(*args)
        except ValueError:
            return
        raise RuntimeError(f"{fn.__name__} accepted a damaged record")

    name = "Pencil54"
    lines = reports[name]
    reject(check_report, name, lines[:-1] + lines[:1])
    reject(check_report, name, lines[::-1])
    reject(check_report, name, lines[:-1])
    reject(check_report, "Witness70", reports["Chart5"])
    reject(check_report, name, [lines[0].replace(BASIC, CHOICE), *lines[1:]])
    reject(check_report, name, [lines[0].replace(BASIC, "sorryAx"), *lines[1:]])
    reject(check_rows, [], name)
    reject(check_rows, rows + rows, name)
    reject(check_rows, [dict(r, url=URL) for r in rows], name)
    print("PASS nine invalid declaration and provenance records rejected")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--records", action="store_true", help="offline records only")
    args = parser.parse_args()
    if (ROOT / "lean-toolchain").read_text(encoding="utf8").strip() != TOOL:
        raise ValueError(f"Expected {TOOL}")
    with (ROOT.parent / "data/paths.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    reports = {}
    for name, blob in BLOBS.items():
        check_rows(rows, name)
        source = ROOT / (name + ".lean")
        data = source.read_bytes()
        if hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() != blob:
            raise ValueError(f"{source.name} differs from the upstream source")
        reports[name] = source.with_suffix(".txt").read_text(encoding="utf8").splitlines()
        check_report(name, reports[name])
    controls(rows, reports)
    print("PASS three pinned Lean blobs and six saved axiom reports")
    if args.records:
        return

    def lean(*options):
        return subprocess.check_output(
            ["lean", *options], cwd=ROOT, env=dict(os.environ, ELAN_TOOLCHAIN=TOOL),
            timeout=1200, encoding="utf8",
        )

    version = lean("--version").strip()
    if not version.startswith("Lean (version 4.35.0,"):
        raise ValueError(f"Unexpected Lean version {version}")
    print(version, flush=True)
    for name in BLOBS:
        output = lean("-j1", "-M8300", "-s65536", "-DwarningAsError=true", name + ".lean")
        check_report(name, output.splitlines())
        print("PASS fresh Lean execution", name, flush=True)


if __name__ == "__main__":
    main()
