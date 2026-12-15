"""Regenerate the 70-site diagram from the public Lean file and compile the independent short paper."""

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

paper = Path(__file__).resolve().parent
root = paper.parent


def sources():
    lean = (root / "formal/Witness70.lean").read_text(encoding="utf8")
    slice_block = lean.split("def slice", 1)[1].split("def selected", 1)[0]
    masks = list(map(int, re.findall(r"^\s*\| [0-3_] => (\d+)$", slice_block, re.M)))
    if len(masks) != 5 or sum(m.bit_count() for m in masks) != 70:
        raise ValueError("Unexpected plane encoding")
    rows = [r"\begin{tabular}{ccccc}"]
    for y in reversed(range(5)):
        rows.append(
            "&".join(
                "".join(r"\blk" if m >> (5 * y + x) & 1 else r"\emp" for x in range(5))
                for m in masks
            )
            + r"\\"
        )
    rows.append("&".join(f"$z={i}$" for i in range(5)) + r"\\")
    rows.append(r"\end{tabular}")
    return {
        "planes.tex": "\n".join(rows) + "\n",
        "edition.tex": "\\def\\edition{"
        + (root / "VERSION").read_text().strip()
        + "}\n",
    }


def main():
    for name, txt in sources().items():
        (paper / name).write_bytes(txt.encode())
    with tempfile.TemporaryDirectory(dir=paper) as tmp:
        out = Path(tmp)
        for f in paper.glob("*.tex"):
            shutil.copyfile(f, out / f.name)
        env = dict(os.environ, SOURCE_DATE_EPOCH="1797033600")
        cmd = ["tectonic", "--untrusted", "--keep-logs"]
        if "--cached" in sys.argv:
            cmd.append("--only-cached")
        subprocess.run(cmd + ["Frontier.tex"], env=env, cwd=out, check=True)
        log = (out / "Frontier.log").read_text(encoding="utf8", errors="replace")
        warnings = [
            l
            for l in log.splitlines()
            if re.search(
                r"Overfull|Undefined|undefined|Missing character|LaTeX Warning", l
            )
        ]
        if warnings:
            raise ValueError(warnings[:12])
        shutil.copyfile(out / "Frontier.pdf", root / "WhitePaper.pdf")


if __name__ == "__main__":
    main()
