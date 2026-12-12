"""Optional local Chromium accessibility audit with a separately installed axe-core 4.11.1."""

import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from build import make_browser, sync_playwright


def main(checker):
    violations = []
    source = Path(checker).read_text(encoding="utf8")
    with sync_playwright() as pw:
        browser = make_browser(pw)
        for name in ("Atlas", "Lab", "Report", "Dossier"):
            p = browser.new_page(reduced_motion="reduce")
            p.goto((root / (name + ".html")).as_uri())
            p.evaluate(source)
            if p.evaluate("axe.version") != "4.11.1":
                raise ValueError("Expected axe-core 4.11.1")
            for width in (320, 375, 768, 912, 1024, 1440):
                p.set_viewport_size(dict(width=width, height=960))
                if p.evaluate("document.documentElement.scrollWidth>innerWidth+1"):
                    violations.append((name, width, "horizontal overflow"))
                if width not in (375, 1440):
                    continue
                results = p.evaluate("""async()=>{const result=await axe.run(document,{runOnly:{type:'tag', values:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}});
                return result.violations.map(x=>[x.id,x.impact,x.nodes.length,x.nodes.slice(0,2).map(n=>n.target)])}""")
                violations.extend((name, width, r) for r in results)
                print(name, width, "violations", len(results))
            p.close()
        browser.close()
    if violations:
        raise ValueError(violations)
    print(
        "PASS four default documents, six viewport checks per document and eight axe scans"
    )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Supply the local path to axe.min.js")
    main(sys.argv[1])
