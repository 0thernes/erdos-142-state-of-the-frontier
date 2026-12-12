"""Historical source index. Preserve legacy status and point at the exact source rows."""

import csv
import io
import re
import subprocess
import sys
from urllib.parse import quote

from collect import repos, save

repo, pin = repos["atlas"]
folder = "research_notes/Erdős 142 Opus research dossier/"


def get(f):
    s = subprocess.check_output(
        ["git", "show", pin + ":" + folder + f], cwd=sys.argv[1]
    ).decode("utf-8-sig")
    return s, "https://github.com/0thernes/" + repo + "/blob/" + pin + "/" + quote(
        folder + f
    )


for fn, kind, key, title, status in [
    ("93_claims_ledger.csv", "Claims", "global_id", "statement", "verify_status"),
    ("94_gaps_registry.csv", "Gaps", "global_id", "title", "status"),
    ("95_conflicts_register.csv", "Conflicts", "global_id", "topic", "status"),
]:
    s, url = get(fn)
    rows = []
    for n, r in enumerate(csv.DictReader(io.StringIO(s)), 2):
        if not r[key]:
            continue
        rows.append(
            dict(
                id=r[key],
                title=r[title].replace("\n", " ")[:240],
                status=r[status],
                kind=kind,
                url=url,
                source_row=n,
                summary=r.get("claim_tag", r.get("class", r.get("resolution", "")))[
                    :240
                ],
            )
        )
    print(kind, len(rows))
    save(kind.lower(), rows)
s, url = get("91_subproblems_attack_plans.md")
rows = []
for i, line in enumerate(s.splitlines(), 1):
    m = re.match(r"^#### (E142-SP-\d+) · (.*)", line)
    if m:
        rows.append(
            dict(
                id=m[1],
                title=m[2],
                status="Historical question",
                url=url + "#L" + str(i),
            )
        )
print("subproblems", len(rows))
save("subproblems", rows)
