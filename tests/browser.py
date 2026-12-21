"""Exercise the interactive lab, deep links and exports in the offline and hosted editions."""

import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from build import VERSION, make_browser, sync_playwright


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def run(base):
    with sync_playwright() as pw:
        browser = make_browser(pw)
        for width in (390, 1440):
            p = browser.new_page(
                viewport={"width": width, "height": 920}, reduced_motion="reduce"
            )
            p.set_default_timeout(12000)
            errors = []
            p.on("pageerror", lambda e: errors.append(str(e)))
            p.on(
                "request",
                lambda r: (
                    errors.append(r.url)
                    if not r.url.startswith((base, "blob:", "data:"))
                    else None
                ),
            )
            p.goto(base + "Lab.html")
            check(p.locator("fieldset").count() == 12, "12 questions")
            check("8/27" in p.inner_text("#periodOut"), "density")
            check("189/260" in p.inner_text("#ratio"), "ratio")
            check(
                "Nearest d = 3" in p.inner_text("#roundOut")
                and "Optimal d = 4" in p.inner_text("#roundOut"),
                "rounding",
            )
            check("-4794" in p.inner_text("#lcOut"), "exact negative control")
            check("31.3948876" in p.inner_text("#excess"), "failed induction")
            check(
                "fails" in p.inner_text("#subOut")
                and "holds here" in p.inner_text("#subOut"),
                "countermodel",
            )
            check("6/13" in p.inner_text("#moment"), "moment")
            p.click("#tamper")
            check("Fails at step 1" in p.inner_text("#periodOut"), "bad word")
            p.click("#restoreSet")
            check("8/27" in p.inner_text("#periodOut"), "reset example")
            p.fill("#set", "1 2 27")
            p.click("#periodic button[type=submit]")
            check("Enter residues" in p.inner_text("#periodOut"), "out of range")
            p.eval_on_selector(
                "#dd", "e=>{e.value=12;e.dispatchEvent(new Event('input'))}"
            )
            p.click("#borrow")
            check("56/177" in p.inner_text("#periodOut"), "borrow")
            p.fill("#pd", "13")
            p.click("#periodic button[type=submit]")
            check("step 13" in p.inner_text("#periodOut"), "cutoff beyond limit")
            p.fill("#center", "1.1")
            p.click("#logconcave button")
            check("nonnegative" in p.inner_text("#lcOut"), "integer format")
            p.fill("#lambda", "0")
            p.click("#convert button")
            check("Require" in p.inner_text("#converted"), "volume input")
            for i, n in enumerate([1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0]):
                p.check(f'input[name=q{i}][value="{n}"]')
            p.click("#quiz button[type=submit]")
            check("12 / 12" in p.inner_text("#score"), "answers")
            with p.expect_download() as result:
                p.click("#download")
            saved = json.loads(result.value.path().read_bytes())
            check(saved["score"] == 12 and saved["edition"] == VERSION, "quiz export")
            check(
                p.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),
                "lab overflow",
            )
            p.goto(base + "Atlas.html#portfolio?q=%3DR127")
            p.wait_for_selector(".result")
            check(
                "Correction E35" in p.inner_text("#rows")
                and p.locator(".result").count() == 1,
                "warning",
            )
            with p.expect_download() as result:
                p.click("#export")
            check(
                [x["id"] for x in json.loads(result.value.path().read_bytes())]
                == ["R127"],
                "filtered export",
            )
            p.goto(base + "Atlas.html#roadmap?q=%3D21")
            p.wait_for_function("document.querySelector('#q').value==='=21'")
            check("Five-term group cap" in p.inner_text("#rows"), "direct decision")
            # Iterate every comparison and verify every source and exact-id link.
            compared = json.loads((root / "data/comparisons.json").read_bytes())
            topics = p.locator("#areas button")
            seen = set()
            for i in range(topics.count()):
                topics.nth(i).click()
                check(p.is_disabled("#fieldBack"), "at first contribution")
                for j in range(p.locator("#people option").count()):
                    key = p.input_value("#people")
                    row = next(r for r in compared if r["id"] == key)
                    check(
                        key not in seen and row["title"] == p.inner_text("#account h3"),
                        key,
                    )
                    seen.add(key)
                    check(
                        p.eval_on_selector_all(
                            "#account a", "els=>els.map(e=>e.getAttribute('href'))"
                        )
                        == row["sources"],
                        key,
                    )
                    check(
                        p.evaluate(
                            "document.documentElement.scrollWidth<=innerWidth+1"
                        ),
                        ("comparison overflow", key),
                    )
                    if j + 1 < p.locator("#people option").count():
                        p.click("#fieldNext")
                check(p.is_disabled("#fieldNext"), "at last contribution")
            check(len(seen) == len(compared) == 22, "comparison coverage")
            p.click("#account button")
            check(
                p.input_value("#q") == "=F22" and p.locator(".result").count() == 1,
                "field lookup",
            )
            p.click("#indexLink")
            p.wait_for_function(
                "document.getElementById('count').textContent.endsWith('of 31')"
            )
            p.fill("#q", "=G08")
            p.wait_for_function(
                "document.getElementById('q').value==='=G08' && document.querySelectorAll('.result').length===1"
            )
            check(
                "ProofMesh" in p.inner_text("#rows")
                and p.locator("#rows a")
                .get_attribute("href")
                .endswith("/erdos142.lean"),
                "proof node scope",
            )
            p.fill("#q", "")
            p.select_option("#filter", "Excluded")
            check(
                "Sundai" in p.inner_text("#rows") and p.locator(".result").count() == 1,
                "classification of numeric collision",
            )
            p.click("#indexLink")
            check("of 31" in p.inner_text("#count"), "repeat index navigation")
            p.click("#reviewLink")
            p.wait_for_function(
                "document.getElementById('count').textContent.endsWith('of 30')"
            )
            p.fill("#q", "=T30")
            p.wait_for_function(
                "document.getElementById('q').value==='=T30' && document.querySelectorAll('.result').length===1"
            )
            p.click("article:first-child summary")
            check("B45" in p.inner_text("#rows"), "review controls")
            p.click("#allDecisions")
            check(
                p.input_value("#q") == "" and "of 28" in p.inner_text("#count"),
                "reset navigation",
            )
            if width < 901:
                check(p.is_visible("#mobileGroup"), "mobile chooser absent")
                p.select_option("#mobileGroup", "cutoffs")
            else:
                p.click('[data-key="cutoffs"]')
            p.fill("#q", "=6/11")
            p.wait_for_function(
                "document.getElementById('q').value==='=6/11' && document.querySelectorAll('.result').length===1"
            )
            check(
                "58/89" in p.inner_text("#rows") and p.locator(".result").count() == 1,
                "cutoff id",
            )
            p.fill("#q", "=undefined")
            p.wait_for_function(
                "document.getElementById('q').value==='=undefined' && document.querySelectorAll('.result').length===0"
            )
            check(p.locator(".result").count() == 0, "missing id leak")
            p.goto(base + "Atlas.html#comparisons?q=&page=9999&status=missing")
            p.wait_for_function(
                "document.getElementById('count').textContent.includes('17–22')"
            )
            check(
                p.input_value("#filter") == "" and p.is_disabled("#next"),
                "bad saved filter",
            )
            p.goto(base + "Atlas.html#comparisons?q=%3DF09")
            p.wait_for_function("document.getElementById('q').value==='=F09'")
            check("Deldor14" in p.inner_text("#rows"), "credit missing")
            p.locator("#clear").focus()
            p.keyboard.press("Enter")
            check(p.input_value("#q") == "", "keyboard clear")
            check(not errors, errors)
            p.close()
        browser.close()
    print(
        "PASS 31-source navigation, 22 comparisons, 30-tier navigation, quiz, witnesses, keyboard, deep links and exports at 390 and 1440"
    )


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else root.as_uri() + "/")
