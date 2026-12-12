"""Portable package evidence checks. Default requires Python >=3.12 only. --full adds browser, PDF and workbook tests."""

import collections
import csv
import hashlib
import json
import re
import subprocess
import sys
from fractions import Fraction as Q
from html import unescape
from urllib.parse import unquote, urlsplit

from prepare import VERSION, get, out, paths, repos, root


def ok(condition, detail):
    if not condition:
        raise ValueError(detail)


def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()


def integrity():
    manifest = root / "SHA256SUMS"
    rows = manifest.read_text(encoding="utf8").splitlines()
    labels = set()
    for row in rows:
        val, rel = row.split("  ", 1)
        ok(
            rel not in labels
            and rel != "SHA256SUMS"
            and re.fullmatch(r"[a-f0-9]{64}", val),
            rel,
        )
        labels.add(rel)
        p = (root / rel).resolve()
        ok(p.is_relative_to(root) and p.is_file() and sha(p) == val, rel)
    print("PASS manifest", len(rows))


def browser_test():
    from openpyxl import load_workbook
    from pypdf import PdfReader

    from build import load_records, make_browser, sync_playwright

    data = load_records()
    with sync_playwright() as pw:
        browser = make_browser(pw)
        p = browser.new_page(
            viewport={"width": 1440, "height": 960}, reduced_motion="reduce"
        )
        errors = []
        p.on("pageerror", lambda e: errors.append(str(e)))
        net = []
        p.on(
            "request", lambda r: net.append(r.url) if r.url.startswith("http") else None
        )
        p.goto((root / "Atlas.html").as_uri())
        p.wait_for_selector(".result")
        ok(
            json.loads(p.locator("#payload").text_content()) == data,
            "embedded data differs",
        )
        for width in (1440, 390):
            p.set_viewport_size({"width": width, "height": 900})
            p.click("#ex70")
            ok(
                p.locator(".on").count() == 70 and "775" in p.inner_text("#ptInfo"),
                "point test",
            )
            p.click("#ex42")
            ok(
                p.locator(".on").count() == 42
                and "3 per line" in p.inner_text("#ptTitle"),
                "42-point cap",
            )
            p.click("#showLine")
            ok(p.locator(".marked").count() == 5, "line")
            for k, n in enumerate([84, 34, 24, 11, 48, 10, 9, 6], 3):
                p.select_option("#k", str(k))
                ok(p.locator(".bar").count() == n, ("bar", k))
            p.select_option("#k", "6")
            p.locator("#D").evaluate(
                "e=>{e.value=11;e.dispatchEvent(new Event('input'))}"
            )
            ok("58/89" in p.inner_text("#cuttext"), "period-89 cutoff")
            p.select_option("#metric", "1")
            p.click("#comparison button")
            ok(
                "Three-term coefficient" in p.inner_text("#rows")
                and p.locator(".result").count() == 1,
                "compare",
            )
            p.click("#clear")
            for group, items in data.items():
                if width <= 900:
                    p.select_option("#mobileGroup", group)
                else:
                    p.locator('button[data-key="' + group + '"]').click()
                ok(p.locator(".result").count() == min(8, len(items)), group)
                ok(
                    p.evaluate(
                        "document.documentElement.scrollWidth<=window.innerWidth+1"
                    ),
                    ("overflow", width, group),
                )
            if width <= 900:
                p.select_option("#mobileGroup", "bounds")
            else:
                p.click('[data-key="bounds"]')
            p.select_option("#filter", "retracted")
            ok(
                p.locator(".result").count() == 1 and "B002" in p.inner_text("#rows"),
                "withdrawn bound",
            )
            p.click("#clear")
            if width <= 900:
                p.select_option("#mobileGroup", "portfolio")
            else:
                p.click('[data-key="portfolio"]')
            p.fill("#q", "=R5")
            ok(p.locator(".result").count() == 1, "R5")
            p.click("#clear")
            p.click("#next")
            ok("9–16" in p.inner_text("#count"), "page 2")
            p.click("#prev")
            p.fill("#q", "xxxxzz000zz")
            ok(p.locator(".result").count() == 0, "no hits")
            p.click("#clear")
            if width <= 900:
                p.select_option("#mobileGroup", "roadmap")
            else:
                p.click('[data-key="roadmap"]')
            p.click("article:first-child summary")
            ok(
                p.locator("article:first-child details").get_attribute("open") != None,
                "inspect",
            )
            p.click("#ex70")
        for doc in ("Report", "Dossier"):
            p.goto((root / (doc + ".html")).as_uri())
            ok(p.locator(".decision").count() == 28, doc)
            ok(
                p.evaluate("document.documentElement.scrollWidth<=window.innerWidth+1"),
                ("phone HTML", doc),
            )
            ok(
                p.evaluate(
                    "Array.from(document.querySelectorAll('a[href^=\"#\"]')).every(x=>document.getElementById(x.hash.slice(1)))"
                ),
                "anchors",
            )
            ok(
                p.evaluate(
                    "Array.from(document.querySelectorAll('a')).every(x=>x.href.startsWith('https:')||x.href.startsWith('file:'))"
                ),
                "unsafe link",
            )
            pdf = PdfReader(root / (doc + ".pdf"))
            pages = [s.extract_text() for s in pdf.pages]
            ok(min(map(len, pages)) > 275, "thin page")
            plain = "".join("".join(pages).split())
            for r in data["roadmap"]:
                ok(
                    f"{r['id']:02d}·" + "".join(r["title"].split()) in plain,
                    ("pdf heading", r["id"]),
                )
            uris = {
                str(a.get_object().get("/A", {}).get("/URI", ""))
                for s in pdf.pages
                for a in s.annotations or []
            }
            ok(
                all(not u or u.startswith("https://") for u in uris),
                ("non-public PDF link", doc),
            )
            expected = set(
                p.evaluate(
                    "Array.from(document.links,l=>l.href).filter(x=>x.startsWith('https:'))"
                )
            )
            norm = lambda x: unquote(x).rstrip("/")
            missing = set(map(norm, expected)) - set(map(norm, uris))
            ok(not missing, ("PDF link loss", list(missing)[:4]))
            ok(len(pdf.outline) >= 3, "PDF bookmarks")
            print(
                "PASS",
                doc,
                len(pages),
                "pages, 28 assessments,",
                len(expected),
                "external destinations",
            )
        white = PdfReader(root / "WhitePaper.pdf")
        ok(
            len(white.pages) == 7
            and all(len(s.extract_text()) > 1150 for s in white.pages),
            "paper body",
        )
        ok(
            all(
                "??" not in s.extract_text() and VERSION in s.extract_text()
                for s in white.pages
            ),
            "paper labels",
        )
        for pg in white.pages:
            for a in pg.annotations or []:
                url = str(a.get_object().get("/A", {}).get("/URI", ""))
                ok(not url or url.startswith("https://"), "non-public paper link")
                if f"/blob/v{VERSION}/" in url:
                    ok((root / url.split(f"/blob/v{VERSION}/")[1]).is_file(), url)
        print(
            "PASS short paper",
            len(white.pages),
            "pages, local citation paths and cross-references",
        )
        browser.close()
        ok(not errors, errors)
        ok(not net, net)
        print("PASS desktop and phone interactions, zero external requests")
    wb = load_workbook(root / "Evidence.xlsx", read_only=True)
    for k, records in data.items():
        sheet = wb[k.capitalize()]
        it = sheet.iter_rows()
        keys = [x.value for x in next(it)]
        for record, row in zip(records, it, strict=True):
            for c, field in zip(row, keys, strict=True):
                v = record.get(field)
                if isinstance(v, (dict, list)):
                    v = json.dumps(v, ensure_ascii=False)
                if v == "":
                    v = None
                ok(
                    c.data_type != "f" and c.value == v,
                    (k, field, str(v)[:50], str(c.value)[:50]),
                )
    ok(
        wb["Comparisons"].max_row == 23
        and wb["Tiers"].max_row == 31
        and wb["Checklist"].max_row == 91
        and wb["Release-Review"].max_row == 44
        and len(wb.sheetnames) == len(data) + 4,
        "checklist and review",
    )
    for k in ("release-review", "citations", "checklist"):
        records = (
            get(k)
            if k != "checklist"
            else list(
                csv.DictReader((out / "checklist.csv").open(encoding="utf-8-sig"))
            )
        )
        it = wb[k.title()].iter_rows()
        fields = [c.value for c in next(it)]
        for r, row in zip(records, it, strict=True):
            for key, c in zip(fields, row, strict=True):
                ok(
                    (c.value or "") == (r.get(key) or "") and c.data_type != "f",
                    (k, key),
                )

    print("PASS workbook", len(wb.sheetnames), "sheets and full record parity")
    wb.close()


def verify():
    ok((root / "SHA256SUMS").is_file(), "Missing SHA256SUMS. Check a complete release.")
    integrity()
    d = get("roadmap")
    ok([r["id"] for r in d] == list(range(1, 29)), "roadmap numbering")
    counts = collections.Counter(r["status"] for r in d[7:])
    ok(
        counts
        == {
            "Met": 3,
            "Refuted target": 1,
            "Partial": 9,
            "Open": 4,
            "Conditional": 2,
            "Draft": 2,
        },
        counts,
    )
    ok(len(get("replays")) == 21, "replay count")
    for row in get("replays"):
        f = root / "receipts" / row["record"]
        ok(
            row["sha256"] == sha(f)
            and json.loads(f.read_text(encoding="utf8"))["exit"] == 0,
            f,
        )
    for k, ext, n in (
        ("findings", "FINDINGS.tsv", 873),
        ("bounds", "BOUND_ZOO.csv", 321),
    ):
        raw = list(
            csv.DictReader(
                (out / ext).open(encoding="utf-8-sig", newline=""),
                delimiter="\t" if ext.endswith("tsv") else ",",
            )
        )
        rows = get(k)
        ok(
            len(rows) == len({r["id"] for r in rows}) == n
            and raw == [{key: v for key, v in r.items() if key != "url"} for r in rows],
            k,
        )
        ok(sha(out / ext) == get("corpus")["atlas"][k]["sha256"], ext)
    for k, n in [
        ("studies", 247),
        ("subproblems", 57),
        ("claims", 1722),
        ("gaps", 1767),
        ("conflicts", 570),
        ("papers", 212),
        ("cutoffs", 226),
        ("zenodo", 35),
    ]:
        ok(len(get(k)) == n, k)
    ok(len(set((r["k"], r["D"]) for r in get("cutoffs"))) == 226, "cutoff uniqueness")
    for r in get("cutoffs"):
        w = r["word"]
        ok(Q(w.count("1"), len(w)) == Q(r["density"]), r["title"])
        ok(
            all(
                any(w[(x + i * d) % len(w)] == "0" for i in range(r["k"]))
                for d in range(1, r["D"] + 1)
                for x in range(len(w))
            ),
            r["title"],
        )
    text = (root / "Report.html").read_text(encoding="utf8")
    urls = set(unescape(s) for s in re.findall('href="(https:.+?)"', text))
    checked = 0
    for url in urls:
        v = unquote(urlsplit(url).path).split("/")
        for key, (name, sha1) in repos.items():
            if len(v) >= 5 and v[1:3] == ["0thernes", name] and v[4] == sha1:
                path = "/".join(v[5:])
                ok(
                    path in paths[key]
                    or not path
                    or any(s.startswith(path + "/") for s in paths[key]),
                    path,
                )
                checked += 1
    ok(checked >= 80, checked)
    for link in urls:
        prefix = f"https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v{VERSION}/"
        if link.startswith(prefix):
            dest = (root / unquote(link[len(prefix) :])).resolve()
            ok(dest.is_relative_to(root) and dest.is_file(), link)
    if (out / "citations.json").exists():
        ok(urls == {r["url"] for r in get("citations")}, "citation coverage")
    ok(
        len({r["id"] for r in get("roadmap")}) == 28 and len(get("issues")) == 21,
        "count",
    )
    ok(
        len(list(csv.DictReader((out / "checklist.csv").open(encoding="utf-8-sig"))))
        == 90,
        "90 rows",
    )
    ok(
        len(
            {
                r["git_blob"]
                for r in csv.DictReader((out / "paths.csv").open(encoding="utf-8-sig"))
            }
        )
        == 5014,
        "tree count",
    )
    print("PASS registers, periodic witnesses and", checked, "pinned local links")
    for cmd in [
        ["edition.py"],
        ["review.py"],
        ["tests/contracts.py"],
        ["formal/replay.py", "--records"],
        ["examples/ratios.py"],
        ["finite-check/audit.py"],
        ["portfolio-check/verify.py", "--check"],
        ["portfolio-check/catalog_audit.py"],
    ]:
        subprocess.run([sys.executable, "-B", *cmd], cwd=root, check=True)
    for f in [
        "Atlas.html",
        "Dossier.pdf",
        "Report.pdf",
        "Evidence.xlsx",
        "Preview.png",
        "Dossier.md",
        "Report.md",
    ]:
        ok((root / f).stat().st_size > 2000, f)
    if "--full" in sys.argv:
        browser_test()
        subprocess.run([sys.executable, "-B", "tests/browser.py"], cwd=root, check=True)


if __name__ == "__main__":
    verify()
