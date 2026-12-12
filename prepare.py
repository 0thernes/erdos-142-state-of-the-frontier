"""Package public source metadata, the roadmap assessments, and the historical target crosswalk."""

import csv
import json
from pathlib import Path
from urllib.parse import quote

from collect import digest, out, repos, root, save, table

VERSION = (root / "VERSION").read_text().strip()
import sys
from collections import Counter
from fractions import Fraction as Q


def get(s):
    return json.loads((out / (s + ".json")).read_text(encoding="utf8"))


paths = {k: set() for k in repos}
for x in csv.DictReader((out / "paths.csv").open(encoding="utf-8-sig")):
    paths[x["repository"]].add(x["path"])


def link(loc):
    if loc.startswith("https://"):
        return loc
    short, fn = loc.split(":", 1)
    key = {"a": "atlas", "d": "dossier", "t": "ten"}[short]
    repo, rev = repos[key]
    if fn in paths[key]:
        kind = "blob"
    else:
        assert any(s.startswith(fn + "/") for s in paths[key]), fn
        kind = "tree"
    return (
        "https://github.com/0thernes/" + repo + "/" + kind + "/" + rev + "/" + quote(fn)
    )


def links(s):
    vals = s.split()
    return " · ".join(
        "["
        + (
            "External"
            if v.startswith("http")
            else v[2:].removeprefix("lab/").removesuffix("/README.md").replace("_", " ")
        )
        + "]("
        + link(v)
        + ")"
        for v in vals
    )


def write(f, s):
    (root / f).write_text(s.strip() + "\n", encoding="utf8")


def build():
    if len(sys.argv) > 1:
        src = Path(sys.argv[1])
        for scope in ["issues", "runs"]:
            rows = [
                dict(repository=k, **r)
                for k, (rep, sha) in repos.items()
                for r in json.loads(
                    (src / (rep + "-" + scope + ".json")).read_text(
                        encoding="utf-8-sig"
                    )
                )
            ]
            save(scope, rows)
        inv = json.loads((src / "local-inventory.json").read_text(encoding="utf8"))
        save(
            "local-summary",
            dict(
                loose=inv["loose"],
                directories=len(inv["groups"]),
                worktrees=sum(bool(r["head"]) for r in inv["groups"]),
                **{
                    k: sum(r[k] for r in inv["groups"])
                    for k in "files bytes pdf lean md zip tex py".split()
                },
            ),
        )
    rows = []
    for l in (root / "roadmap.txt").read_text(encoding="utf8").splitlines():
        n, field, title, status, goal, fact, lim, proof = l.split(" | ")
        urls = [link(s) for s in proof.split()]
        rows.append(
            dict(
                id=int(n),
                field=field,
                title=title,
                status=status,
                goal=goal,
                summary=fact,
                scope=lim,
                url=urls[0],
                sources=urls,
                ref=proof,
            )
        )
    assert [x["id"] for x in rows] == list(range(1, 29))
    save("roadmap", rows)
    table("roadmap", [{**r, "sources": " | ".join(r["sources"])} for r in rows])
    print(Counter(x["status"] for x in rows[7:]))
    txt = """# Dossier · 28 decisions against the original plan

**Edition @VER@ · 12 December 2026.** The first seven items concern verification and dissemination. Items 8–28 are the 21 research targets in the December 8 plan. Status refers to the stated target. Each entry distinguishes the strongest located result from what would still have to be established. The thresholds are intentionally strict. A conjunction needs both parts. For alternatives, a single demonstrated branch can suffice. A preprint with a claimed proof receives a draft label if its central argument is still at manuscript level.

**How to read the decisions.** Met means the specified milestone has supporting evidence at the level described. Partial means the work established a component or reached a weaker scope. Conditional means a comparison depends on a transfer beyond the demonstrated checks. Draft identifies an affirmative argument in a paper. Refuted target records negative evidence against the proposed answer. Open means the central choice remains undecided. Unconfirmed denotes a missing external confirmation.

| Item | Question | Assessment |
|---:|---|---|
"""
    txt += "\n".join("| {id} | {title} | {status} |".format(**row) for row in rows)
    for r in rows:
        txt += (
            "\n\n## {id:02d} · {title}\n\n**{status}** · {field}\n\n*Original test* — {goal}\n\n{summary}\n\n**Boundary** — {scope}\n\n".format(
                **r
            )
            + links(r["ref"])
        )
    txt += """

### What the verdict totals mean

The 21 research items yielded three met milestones (20, 21, 23), one refuted target (14), two conditional comparisons (9, 10), two draft arguments (12, 15), four open targets (18, 22, 25, 26) and nine partial results (8, 11, 13, 16, 17, 19, 24, 27, 28). The first seven items concern dissemination and verification and stay outside that denominator.

A target can have a meaningful negative result. The 8/21 guess fails for intervals. A target can also combine an exact answer with an open component. At 17 sites the order-two result is exact, but its asymptotic value is unknown. The assessment therefore keeps item 13 partial.

### What the quantities count

| Symbol | Meaning |
|---|---|
| rₖ(N) | Largest subset of an interval of N integers without k-term progressions of positive step |
| βₖ(D) | Limiting density when only positive steps at most D are forbidden |
| sₖ(N) | Size of the smallest inclusion-maximal progression-free subset |
| L and SA | Moment and linear relaxations under the conventions of the linked proofs |
| Λ | Exponential growth rate for cap sets in powers of the field of three elements |

This dossier accompanies the comparative review by the 0thernes research program, directed by Alexander Stephen Donahue. AI assistance was used to collate, check and write the review. The evidence links identify the individual authors and prior contributions. Unrefereed, 12 December 2026.
"""
    txt += "\n\n# Public questions and source runs\n\nThese are time-stamped observations of the pinned repositories. A closed issue is a workflow state. It can record a handoff, a bounded result, or a resolved question. An open issue can contain stronger information than a completed build.\n\n"
    for k in ["atlas", "dossier"]:
        txt += "## " + repos[k][0] + "\n\n"
        for j in get("issues"):
            if j["repository"] == k:
                txt += f"- [{j['state'].title()} · {j['number']}]({j['html_url']}) — {j['title']}\n"
        txt += "\n"
    txt += "## Workflow observations\n\nThe rows below use only the three commits in the corpus index. Multiple triggers may run the same workflow.\n\n| Repository | Run | Observed state |\n|---|---|---|\n"
    for j in get("runs"):
        txt += f"| {j['repository']} | [{j['name']} · {j['id']}]({j['html_url']}) | {j['conclusion'] or j['status']} |\n"
    write("Dossier.md", txt.replace("@VER@", VERSION))
    rows = []
    for f in sorted((root / "receipts").glob("*.json")):
        j = json.loads(f.read_text(encoding="utf8"))
        rep = "atlas" if f.name.startswith("atlas-") else "dossier"
        ref = ("a" if rep == "atlas" else "d") + ":lab/" + j["folder"]
        rows.append(
            dict(
                title=j["folder"],
                status="Passed" if j["exit"] == 0 else "Failed",
                summary=j["command"],
                url=link(ref),
                commit=j["commit"],
                record=f.name,
                sha256=digest(f.read_bytes()),
            )
        )
    save("replays", rows)
    print("replays", len(rows))
    data = json.loads((root / "finite-check/evidence.json").read_text(encoding="utf8"))
    extra = json.loads(
        (root / "finite-check/supplement.json").read_text(encoding="utf8")
    )["cutoffs"]
    additions = {
        (b["k"], i): b for b in extra["ranges"] for i in range(b["D"][0], b["D"][1] + 1)
    }
    if len(additions) != 47:
        raise ValueError("Supplement coverage")
    cells = []
    for c in data["cutoffs"]:
        for d in range(c["start"], c["end"] + 1):
            k = c["k"]
            b = additions.get((k, d))
            if b and Q(b["p"], b["q"]) != Q(c["density"]):
                raise ValueError((k, d))
            method = ("State search" if k == 7 else "Checkpoint") if b else "Prefix"
            cells.append(
                dict(
                    title=f"k = {k} · D = {d}",
                    k=k,
                    D=d,
                    density=c["density"],
                    status="Both sides checked",
                    method=method,
                    summary=c["density"] + " · " + c["bound"],
                    period=len(c["word"]),
                    word=c["word"],
                    source=c["source"],
                    url=link("a:" + c["source"])
                    if not c["source"].startswith("local/")
                    else "finite-check/evidence.json",
                )
            )
    save("cutoffs", cells)
    table("cutoffs", cells)
    triple = {r["D"]: Q(r["density"]) for r in cells if r["k"] == 3}
    ratios = [
        dict(
            id=d,
            title=f"Doubling at D = {d}",
            density=str(triple[d]),
            doubled=str(triple[2 * d]),
            summary=str(triple[2 * d] / triple[d]),
            status="Exact",
            url=link("a:lab/angle23/doubling.csv")
            if d >= 26
            else link("a:lab/angle23/README.md"),
        )
        for d in range(1, 43)
    ]
    save("ratios", ratios)
    table("ratios", ratios)
    print("cutoffs", len(cells), Counter(r["status"] for r in cells))
    meta = get("corpus")
    assert meta["combined"]["paths"] == sum(len(s) for s in paths.values())


if __name__ == "__main__":
    build()
