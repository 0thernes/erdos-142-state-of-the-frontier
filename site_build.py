"""Export only reader-facing materials to an empty directory for GitHub Pages."""

import shutil
from pathlib import Path

root = Path(__file__).resolve().parent
out = root / "_site"
out.mkdir(exist_ok=False)
for name in (
    "Atlas.html",
    "Lab.html",
    "Report.html",
    "Dossier.html",
    "WhitePaper.pdf",
    "Report.pdf",
    "Dossier.pdf",
    "Evidence.xlsx",
    "Preview.png",
    "SHA256SUMS",
    "LICENSE",
    "NOTICE",
    "THIRD_PARTY_NOTICES.md",
    "VERSION",
    "finite-check/evidence.json",
    "atlas-suite/index.html",
    "atlas-suite/README.md",
):
    dest = out / name
    dest.parent.mkdir(exist_ok=True)
    shutil.copyfile(root / name, dest)
for p in (root / "receipts").glob("*.json"):
    (out / "receipts").mkdir(exist_ok=True)
    shutil.copyfile(p, out / "receipts" / p.name)
# Keep the downloadable atlas byte-identical. The Pages entry point also
# identifies the dated edition and points to the maintained research updates.
atlas = (out / "Atlas.html").read_bytes()
marker = b"12 DEC 2026 &nbsp; / &nbsp; 0THERNES &nbsp; / &nbsp; v1.4.0"
if atlas.count(marker) != 1 or (out / "VERSION").read_text().strip() != "1.4.0":
    raise ValueError("Review the landing page date and source links for this edition")
notice = (
    b'15 Dec 2026 &nbsp; / &nbsp; v1.4.0 &nbsp; / &nbsp; '
    b'<a href="https://github.com/0thernes/erdos-142-state-of-the-frontier'
    b'#research-updates">Research updates</a>'
    b' &nbsp; / &nbsp; <a href="atlas-suite/index.html">Current Triple Crown Atlas</a>'
)
(out / "index.html").write_bytes(atlas.replace(marker, notice))
print("Site files", sum(x.is_file() for x in out.rglob("*")))
