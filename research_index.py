"""Render and check the public-source appendix from the screened records."""

import json
import re
import sys
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parent
INTRO = """# Which public repositories change the comparison?

**GitHub sample · 12 December 2026** · [Search the records](https://0thernes.github.io/erdos-142-state-of-the-frontier/#publicmap) · [Download the data](../data/publicmap.json)

Five public repository searches used “erdos-142”, “Erdos 142”, “Erdős” with “142”, erdos142, and “progression-free” with “Behrend”. The searches returned 21, 20, 16, 7 and 0 results respectively. Deduplicating by repository left G01–G24. Seven further sources came from the literature and project references. The index keeps false matches, forks and our own work visible so that readers can audit the denominator. The dates below belong to commits in UTC. The selections are a snapshot, not a count of mathematicians or independent results.

Read the two halves of each finding together. A repository can advance a proof technique without changing a numerical record. For example, G02 reaches further than our project on formal triple upper estimates. G04 asks a narrower analytic question. Neither gives the unknown asymptotic equivalent."""

GROUPS = [
    ("Screened projects · 01–06", 6),
    ("Reductions, proofs and finite work · 07–14", 14),
    ("Constructions, teaching and tools · 15–23", 23),
    ("One exclusion and seven targeted checks · 24–31", 31),
]

END = """## How to challenge the sample

For a missing result, specify the progression length, ambient group, limiting regime, direction of inequality, logarithm convention and exact source revision. Compare the theorem and its hypotheses with the cited entry. For example, a lower coefficient in natural units can be larger once both coefficients are expressed in base two. A proof harness can also check an implication whose antecedent contains the hard estimate.

Only public metadata and selected documents were inspected for this index. No repository was executed for this comparison. Search ranking, unindexed branches, language, title choice and inaccessible or private sources all affect recall. The linked manuscripts, proof declarations, issue discussions and public platforms in the preceding three chapters are essential additional sources."""


def render(rows):
    if len(rows) != 31 or len({r["title"].casefold() for r in rows}) != 31:
        raise ValueError("Expected 31 distinct repositories")
    sections = [INTRO]
    start = 0
    for title, end in GROUPS:
        sections.append("## " + title)
        table = ["| Source and date | Finding and limit |", "|---|---|"]
        for i, row in enumerate(rows[start:end], start + 1):
            repo, rev, url = row["title"], row["revision"], row["url"]
            base = "https://github.com/" + repo
            if row["id"] != f"G{i:02}" or row["kind"] != (
                "Search result" if i <= 24 else "Targeted source"
            ):
                raise ValueError(row["id"])
            if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
                raise ValueError(repo)
            if i == 1:
                if rev or url != base or row["status"] != "No tip":
                    raise ValueError(repo)
                stamp = "No commit"
            else:
                if not re.fullmatch("[a-f0-9]{40}", rev) or not url.startswith(
                    base + "/blob/" + rev + "/"
                ):
                    raise ValueError(url)
                stamp = row["date"]
                if date.fromisoformat(stamp) > date(2026, 12, 12):
                    raise ValueError(stamp)
            label = row["id"] + " · " + repo
            table.append(
                f"| [{label}]({url}) · {stamp} | **{row['status']}** · {row['summary']} {row['scope']} |"
            )
        sections.append("\n".join(table))
        start = end
    sections.append(END)
    return ("\n\n".join(sections) + "\n").encode("utf8")


if __name__ == "__main__":
    output = render(json.loads((ROOT / "data/publicmap.json").read_bytes()))
    appendix = ROOT / "docs/PUBLIC_MAP.md"
    if sys.argv[1:] == ["--write"]:
        appendix.write_bytes(output)
    if output != appendix.read_bytes():
        raise ValueError("Public source appendix differs from screened records")
    print("PASS public index, 24 search results, 7 targeted checks, 30 pins")
