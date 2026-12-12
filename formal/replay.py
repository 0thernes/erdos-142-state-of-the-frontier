"""Compare the three upstream Lean files and six dependency statements."""

import csv
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent


def main():
    with (root.parent / "data/paths.csv").open(encoding="utf-8-sig", newline="") as f:
        pins = {
            r["path"]: r["git_blob"]
            for r in csv.DictReader(f)
            if r["repository"] == "atlas"
        }
    tool = (root / "lean-toolchain").read_text().strip()
    env = dict(os.environ, ELAN_TOOLCHAIN=tool)
    count = 0
    for name in ("Witness70", "Chart5", "Pencil54"):
        f = root / (name + ".lean")
        b = f.read_bytes()
        if (
            hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()
            != pins["lab/h5_five/" + f.name]
        ):
            raise ValueError(f.name)
        expected = f.with_suffix(".txt").read_text(encoding="utf8").splitlines()
        for line in expected:
            m = re.fullmatch(r"'([\w.]+)' depends on axioms: \[(.+)\]", line)
            if not m or set(m[2].split(", ")) - {
                "propext",
                "Classical.choice",
                "Quot.sound",
            }:
                raise ValueError(line)
        if "--records" not in sys.argv:
            args = ["lean", "-j1", "-M8300", "-s65536", "-DwarningAsError=true", f.name]
            actual = subprocess.check_output(
                args, cwd=root, env=env, timeout=1200, encoding="utf8"
            )
            if actual.splitlines() != expected:
                raise ValueError(actual)
        count += len(expected)
    if count != 6:
        raise ValueError(count)
    print(
        "PASS three pinned Lean blobs and six axiom lines",
        "saved records" if "--records" in sys.argv else "fresh execution",
    )


if __name__ == "__main__":
    main()
