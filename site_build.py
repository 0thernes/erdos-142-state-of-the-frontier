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
):
    dest = out / name
    dest.parent.mkdir(exist_ok=True)
    shutil.copyfile(root / name, dest)
for p in (root / "receipts").glob("*.json"):
    (out / "receipts").mkdir(exist_ok=True)
    shutil.copyfile(p, out / "receipts" / p.name)
shutil.copyfile(out / "Atlas.html", out / "index.html")
print("Site files", sum(x.is_file() for x in out.rglob("*")))
