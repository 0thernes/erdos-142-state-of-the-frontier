"""Build the report, evidence workbook, and self-contained HTML atlas from the frozen records."""

import csv
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import markdown
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None
from pypdf import PdfReader, PdfWriter

from prepare import VERSION, get, out, root, write
from readiness import build_checks


def load_records():
    data = {
        k: get(k)
        for k in (
            "roadmap",
            "comparisons",
            "publicmap",
            "tiers",
            "studies",
            "cutoffs",
            "bounds",
            "findings",
            "papers",
            "subproblems",
            "claims",
            "gaps",
            "conflicts",
            "replays",
            "issues",
            "runs",
            "zenodo",
            "ratios",
            "corrections",
            "inputs",
        )
    }
    data["paths"] = list(csv.DictReader((out / "paths.csv").open(encoding="utf-8-sig")))
    for file, (u, v), kind in [
        ("portfolio", ("portfolio", "repos"), "Archive result"),
        ("catalog", ("math", "mega"), "Mathematics Atlas"),
    ]:
        d = json.loads((root / (file + ".json")).read_text(encoding="utf8"))
        data[u] = [x for x in d if x["kind"] == kind]
        data[v] = [x for x in d if x["kind"] != kind]
    return data


def atlas(data):
    payload = (
        json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )
    web = root / "web"
    css = (
        (web / "bootstrap-flex.css").read_text(encoding="utf8")
        + "\n"
        + (web / "atlas.css").read_text(encoding="utf8")
    )
    lab = json.dumps(
        dict(
            words=[c["word"] for c in data["cutoffs"] if c["k"] == 3],
            ratios=data["ratios"],
            version=VERSION,
        )
    ).replace("<", r"\u003c")
    for name, file, records in [
        ("Atlas", root / "atlas-template.html", payload),
        ("Lab", web / "lab.html", lab),
    ]:
        template = file.read_text(encoding="utf8")
        javascript = (web / (name.lower() + ".js")).read_text(encoding="utf8")
        write(
            name + ".html",
            template.replace("__CSS__", css)
            .replace("__VERSION__", VERSION)
            .replace("__JS__", javascript)
            .replace("__DATA__", records),
        )


def book(data):
    wb = Workbook()
    wb.remove(wb.active)
    wb.properties.creator = "0thernes research collaboration"
    wb.properties.title = "Erdős 142 · Evidence · " + VERSION

    def sheet(name, rows):
        ws = wb.create_sheet(name)
        names = list(dict.fromkeys(n for r in rows for n in r))
        ws.append(names)
        for i, r in enumerate(rows, 2):
            mx = 1
            for col, key in enumerate(names, 1):
                v = r.get(key, "")
                if isinstance(v, (list, dict)):
                    v = json.dumps(v, ensure_ascii=False)
                if not isinstance(v, (str, int, float)):
                    v = str(v or "")
                if isinstance(v, str) and len(v) > 32767:
                    raise ValueError(key)
                cell = ws.cell(i, col, value=v)
                if type(v) == str:
                    cell.data_type = "s"
                cell.alignment = Alignment(wrap_text=True, vertical="top")
                if key in ("url", "source_url", "link", "html_url") and str(
                    v
                ).startswith("https://"):
                    cell.hyperlink = v
                    cell.font = Font(color="066754", underline="single", size=10)
                if i % 2 == 0:
                    cell.fill = PatternFill("solid", fgColor="EEF4EF")
                mx = max(mx, len(str(v)) // 47 + 1)
            ws.row_dimensions[i].height = min(280, 18 * mx + 10)
        for c in ws[1]:
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor="103843")
            k = c.value
            ws.column_dimensions[get_column_letter(c.column)].width = (
                17
                if k
                in (
                    "k",
                    "D",
                    "id",
                    "number",
                    "period",
                    "tier",
                    "lean",
                    "repository",
                    "label",
                    "class",
                    "exit",
                    "status",
                )
                else (
                    68
                    if k
                    in (
                        "title",
                        "finding",
                        "summary",
                        "observation",
                        "goal",
                        "scope",
                        "path",
                        "url",
                        "bound",
                        "source_url",
                        "sources",
                        "evidence",
                        "next",
                    )
                    else 45
                )
            )
        ws.row_dimensions[1].height = 27
        ws.freeze_panes = "B2"
        ws.auto_filter.ref = ws.dimensions
        ws.sheet_view.showGridLines = False
        ws.sheet_view.zoomScale = 80
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0

    guidance = [
        ("Erdős 142", "Evidence workbook · 12 December 2026 · release " + VERSION),
        (
            "Reading",
            "Use the roadmap first. Source labels elsewhere can be historical. Open the adjacent source link before relying on an entry.",
        ),
        (
            "Credit",
            "Alexander Stephen Donahue and collaborators · comparative edition prepared with AI assistance. See THIRD_PARTY_NOTICES.md.",
        ),
    ]
    for name, rows in data.items():
        guidance.append(
            (
                name,
                str(len(rows))
                + " source records or assessments. Use filters and the formula bar to inspect long cells.",
            )
        )
    guidance.append(
        (
            "Checklist",
            "90 standards mapped. Presence only tests the single listed path, never the quality of the implementation.",
        )
    )
    sheet("Read first", [{"title": k, "observation": v} for k, v in guidance])
    for k, v in data.items():
        sheet(k.capitalize(), v)
    sheet("Checklist", build_checks())
    for t in ("release-review", "citations"):
        sheet(t.title(), get(t))
    for i, ws in enumerate(wb.worksheets):
        ws.sheet_properties.tabColor = ["123948", "14755B", "AD592A", "305D90"][i % 4]
        if i:
            c = wb.worksheets[0].cell(i + 4, 1)
            c.value = ws.title
            from openpyxl.worksheet.hyperlink import Hyperlink

            c.hyperlink = Hyperlink(
                ref=c.coordinate, location="'" + ws.title + "'!A1", display=ws.title
            )
            c.font = Font(color="066754", underline="single")
    ws = wb.worksheets[0]
    ws.column_dimensions["A"].width = 24
    ws.column_dimensions["B"].width = 91
    for row, n in (
        (len(data) + 6, "43 publication checks with their scope and evidence."),
        (
            len(data) + 7,
            "Report URLs and observations. A responding server does not establish correctness.",
        ),
    ):
        ws.cell(row, 2, n)
        ws.row_dimensions[row].height = 45
    ws.auto_filter.ref = ws.dimensions
    wb.save(root / "Evidence.xlsx")


chapters = [
    (
        "Assessment",
        "The state of Erdős 142",
        "The verdict, strongest comparisons and scale of the record.",
    ),
    (
        "Literature",
        "Where the interval bounds stand",
        "A like-for-like comparison for k = 3 through 16, including earlier work.",
    ),
    (
        "Case-studies",
        "What changed in the mathematics",
        "Interval maxima, tower geometry, relaxation results and the missing limits.",
    ),
    (
        "Finite",
        "Finite frontiers and what actually moved",
        "The 70-point exclusion, prime thresholds, periodic witnesses and interval data.",
    ),
    (
        "Portfolio",
        "The wider 0thernes mathematics portfolio",
        "127 results, 89 projects and two overlapping problem catalogues.",
    ),
    (
        "Audit",
        "The forensic record",
        "Scope, direct rechecks, archival discrepancies and falsification tests.",
    ),
    (
        "Corrections",
        "The older paper revisited",
        "All 23 objections compared against the supplied rendering and later evidence.",
    ),
    (
        "Dossier",
        "The 28 decisions and public questions",
        "The December 8 plan assessed item by item, with linked evidence and CI runs.",
    ),
]


def cover(dossier):
    dots = []
    for z, m in enumerate([4415744, 32209826, 16686040, 12450520, 32209826]):
        for i in range(25):
            on = m >> i & 1
            dots.append(
                f'<circle cx="{12 + z * 123 + 21 * (i % 5)}" cy="{15 + i // 5 * 21}" r="{7.5 if on else 5.4}" fill="{"#aae3c2" if on else "#315962"}"/>'
            )
        dots.append(
            f'<text x="{z * 123 + 2}" y="135" font-family="Consolas" font-size="13" fill="#c0ded8">z = {z} / {m.bit_count()}</text>'
        )
    return f"""<div class="cover"><div class="folio">0THERNES &nbsp; / &nbsp; RESEARCH REVIEW &nbsp; / &nbsp; 12 DECEMBER 2026</div>
 <div><div class="bigid">ERDŐS &nbsp; 142 &nbsp; · &nbsp; {"DOSSIER" if dossier else "FRONTIER REPORT"}</div>
 <h1>{"28 questions,<br>28 verdicts" if dossier else "Where the<br>frontier moved"}</h1>
 <p>{"A source-by-source assessment of the December research campaign" if dossier else "Progression-free sets, finite records and the distance to an asymptotic formula"}</p></div>
 <div><svg role="img" aria-label="The five planes of a line-free set of 70 points" viewBox="0 0 593 142">{"".join(dots)}</svg><div class="legend">A 70-point witness in affine three-space over the field of five elements. Each square is one plane. Filled positions follow Elsholtz et al., Figure 4.</div></div>
 <div><strong>Alexander Stephen Donahue and collaborators</strong><br>Independent research program · 0thernes<br><small>AI-assisted comparative edition {VERSION} &nbsp; / &nbsp; Unrefereed &nbsp; / &nbsp; Problem open</small></div></div>"""


def plot(data):
    s = '<div class="plate"><h3>Where fresh cutoff checks reach</h3><p>Count of consecutive exact entries starting at D = 1, by progression length. Bar length is proportional to the number of cells.</p>'
    for k in range(3, 11):
        items = [x for x in data["cutoffs"] if x["k"] == k]
        b = sum(x["method"] == "Prefix" for x in items)
        s += f'<div class="legendrow"><span>k = {k}</span><div class="track"><i style="width:{b / 84 * 100}%"></i><i class="tan" style="width:{(len(items) - b) / 84 * 100}%"></i></div><b>{b} / {len(items)}</b></div>'
    return (
        s
        + "<p>Green counts the 179 original upper checks. Bronze shows the 47 additional checks. Every cell also has a periodic lower witness. Segments show counts only.</p></div>"
    )


def documents(data):
    css = (root / "report.css").read_text(encoding="utf8")
    for standalone in [False, True]:
        title = "Dossier" if standalone else "Report"
        chapters_here = (
            chapters[-1:]
            if standalone
            else chapters
            + [
                (
                    "docs/INTERVAL_AUDIT",
                    "Who leads on intervals?",
                    "External bounds, credit and recent construction claims.",
                ),
                (
                    "docs/FINITE_AUDIT",
                    "Finite records and priority",
                    "Dates, source attribution and what each example establishes.",
                ),
                (
                    "docs/FORMAL_LANDSCAPE",
                    "Proofs, platforms and AI",
                    "Formal targets, accepted artifacts and statement mismatches.",
                ),
                (
                    "docs/PUBLIC_MAP",
                    "Public repository index",
                    "Thirty-one GitHub records, their contributions and their limits.",
                ),
            ]
        )
        parts = []
        raw = []
        toc = ""
        for i, (name, headline, blurb) in enumerate(chapters_here, 1):
            source = (root / (name + ".md")).read_text(encoding="utf8").strip()

            # Source chapters live in two directories. A PDF produced from file://
            # would freeze the publisher's machine path into every relative link.
            def public_reference(match):
                target = ((root / name).parent / match[1]).resolve()
                if not target.is_file() or not target.is_relative_to(root):
                    raise ValueError((name, match[1]))
                path = target.relative_to(root).as_posix()
                return (
                    "](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v"
                    + VERSION
                    + "/"
                    + path
                    + ")"
                )

            source = re.sub(r"\]\(((?!https?:|#)[^()\s]+)\)", public_reference, source)
            raw.append(source)
            toc += f'<a href="#ch{i}"><b>{i:02}</b>{headline}<span>{blurb}</span></a>'

            def render(md):
                return markdown.markdown(
                    md, extensions=["tables", "sane_lists", "fenced_code"]
                ).replace("<table>", '<table tabindex="0">')

            if name == "Dossier":
                intro, rest = source.split("## 01 ·", 1)
                core, tail = rest.split("# Public questions", 1)
                content = render(intro)
                for piece in re.split(r"(?m)(?=^## \d\d · )", "## 01 ·" + core):
                    if piece.strip():
                        content += (
                            '<div class="decision" id="item-'
                            + str(int(piece[3:5]))
                            + '">'
                            + render(piece)
                            + "</div>"
                        )
                content += (
                    '<section class="chapter">'
                    + render("# Public questions" + tail)
                    + "</section>"
                )
            else:
                content = render(source)
            if name == "Finite":
                content = content.replace(
                    "<h3>What the independent checker found",
                    plot(data) + "<h3>What the independent checker found",
                )
            parts.append(
                f'<section class="chapter" id="ch{i}"><div class="kicker">ERDŐS 142 &nbsp; / &nbsp; {i:02} &nbsp; / &nbsp; {name.split("/")[-1].replace("-", " ").replace("_", " ")}</div>{content}</section>'
            )
        if not standalone:
            write("Report.md", "\n\n".join(raw))
        contents = (
            ""
            if standalone
            else '<section class="toc"><div class="kicker">READING MAP &nbsp; / &nbsp; '
            + VERSION
            + "</div><h2>Inside this review</h2>"
            + toc
            + '<p class="plate">Links in green lead to the original evidence. Open Atlas.html for live filtering, the geometry witness and all 226 cutoff cells. Evidence.xlsx carries the claim registers. The snapshot date applies to this audit, regardless of later edits on GitHub.</p></section>'
        )
        write(
            title + ".html",
            f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Erdős 142 · {title} · 12 December 2026</title><style>{css}</style></head><body><nav><a href="Atlas.html">Atlas</a><a href="Lab.html">Lab</a><a href="WhitePaper.pdf">Paper</a><a href="Report.html">Report</a><a href="Dossier.html">Dossier</a><a href="{title}.pdf">PDF</a></nav><main>'
            + cover(standalone)
            + contents
            + "".join(parts)
            + "</main></body></html>",
        )


def _find_browser_exe():
    for f in [
        os.environ.get("CHROME", ""),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]:
        if f and Path(f).is_file():
            return f
    return None


def make_browser(p):
    options = dict(
        headless=True, args=["--disable-background-networking", "--disable-sync"]
    )
    exe = _find_browser_exe()
    if exe:
        return p.chromium.launch(executable_path=exe, **options)
    return p.chromium.launch(**options)


def _add_pdf_outline(dest, headings):
    reader = PdfReader(dest)
    if len(reader.outline) >= 3:
        return
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    page_texts = [p.extract_text() or "" for p in reader.pages]
    added = 0
    for title in headings:
        idx = 0
        for i, txt in enumerate(page_texts):
            if title in txt:
                idx = i
                break
        writer.add_outline_item(title=title, page_number=idx)
        added += 1
    if added < 3:
        for i in range(min(3, len(reader.pages))):
            writer.add_outline_item(title=f"Section {i + 1}", page_number=i)
    tmp = dest.with_suffix(".outline.tmp.pdf")
    with tmp.open("wb") as handle:
        writer.write(handle)
    tmp.replace(dest)


def pdfs():
    if sync_playwright is not None:
        with sync_playwright() as p:
            browser = make_browser(p)
            page = browser.new_page(viewport={"width": 1440, "height": 960})
            for name in ["Report", "Dossier"]:
                page.goto((root / (name + ".html")).as_uri())
                page.evaluate("document.fonts.ready")
                footer = (
                    '<div style="width:100%;margin:0 17mm;font:9px Arial;color:#4b6770;border-top:1px solid #b4c5c6;padding-top:6px;display:flex;justify-content:space-between"><span>ERDŐS 142 &nbsp; / &nbsp; '
                    + name.upper()
                    + ' &nbsp; · &nbsp; 15 DEC 2026</span><span><span class="pageNumber"></span> &nbsp; / &nbsp; <span class="totalPages"></span></span></div>'
                )
                dest = root / (name + ".pdf")
                page.pdf(
                    path=str(dest),
                    print_background=True,
                    prefer_css_page_size=True,
                    display_header_footer=True,
                    header_template="<div></div>",
                    footer_template=footer,
                    outline=True,
                    tagged=True,
                )
                doc = PdfReader(dest)
                sizes = [len(x.extract_text()) for x in doc.pages]
                print(
                    name,
                    len(sizes),
                    sum(sizes),
                    len(doc.outline),
                    "short pages",
                    [(i + 1, l) for i, l in enumerate(sizes) if l < 390],
                )
            page.goto((root / "Atlas.html").as_uri())
            page.wait_for_selector(".result")
            page.screenshot(path=str(root / "Preview.png"))
            browser.close()
        return

    exe = _find_browser_exe()
    if not exe:
        raise RuntimeError("Neither playwright nor Chrome/Edge is available to render PDFs.")
    headings_map = {
        "Report": [h for _, h, _ in chapters]
        + [
            "Who leads on intervals?",
            "Finite records and priority",
            "Proofs, platforms and AI",
            "Public repository index",
        ],
        "Dossier": [
            "Dossier · 28 decisions against the original plan",
            "01 · Palomar registration",
            "08 · End-to-end Behrend transfer",
            "21 · Five-term group cap",
            "Public questions",
        ],
    }
    for name in ["Report", "Dossier"]:
        dest = root / (name + ".pdf")
        subprocess.run(
            [
                exe,
                "--headless=new",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={dest}",
                (root / (name + ".html")).as_uri(),
            ],
            check=True,
        )
        _add_pdf_outline(dest, headings_map[name])
        doc = PdfReader(dest)
        sizes = [len(x.extract_text()) for x in doc.pages]
        print(
            name,
            len(sizes),
            sum(sizes),
            len(doc.outline),
            "short pages",
            [(i + 1, l) for i, l in enumerate(sizes) if l < 390],
        )
    subprocess.run(
        [
            exe,
            "--headless=new",
            "--disable-gpu",
            "--window-size=1440,960",
            "--virtual-time-budget=5000",
            f"--screenshot={root / 'Preview.png'}",
            (root / "Atlas.html").as_uri(),
        ],
        check=True,
    )


if __name__ == "__main__":
    from review import write as rebuild_tiers

    rebuild_tiers()
    data = load_records()
    if "docs" not in sys.argv:
        book(data)
    atlas(data)
    documents(data)
    pdfs()
