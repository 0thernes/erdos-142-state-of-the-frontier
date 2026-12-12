"""Group all 90 applicable and out-of-scope observations into 30 reader questions."""

import csv
import json
from pathlib import Path

from readiness import build_checks

ROOT = Path(__file__).resolve().parent
# The letters and numbers are the IDs in the supplied Build Standard.
GROUPS = [
    ("Can a new reader start here?", "A01 A03 A04"),
    ("Do public previews tell the truth?", "A02 A05 A26"),
    ("Are reuse and authorship clear?", "A06 A22 A39"),
    ("Can we identify a stable version?", "A07 A08 A11"),
    ("Do the portable tests run on both systems?", "A09 A10 A25"),
    ("Are checkouts and history faithful?", "A12 A13 A23"),
    ("Can a reader contribute responsibly?", "A14 A15 A17"),
    ("Can readers report problems safely?", "A16 A18 A30"),
    ("Can readers reach the right edition?", "A19 A27 A42"),
    ("Are structure and decisions documented?", "A20 A21 A44"),
    ("Are deployment inputs and data handled safely?", "A24 A33 A45"),
    ("How are upgrades communicated?", "A28 A29 A41"),
    ("Are reproduction routes discoverable?", "A31 A32 A43"),
    ("Can a maintainer diagnose and recover?", "A34 A35 A36"),
    ("Does the reader meet delivery constraints?", "A37 A38 A40"),
    ("Can another machine rebuild the artifacts?", "B01 B02 B03"),
    ("Could each headline claim be refuted?", "B04 B05 B42"),
    ("Are failures reproducible?", "B06 B07 B21"),
    ("Does output obey the expected contract?", "B08 B09 B20"),
    ("Can independent implementations disagree?", "B10 B11 B12"),
    ("Do perturbations expose faulty assumptions?", "B13 B14 B15"),
    ("How much code is checked before execution?", "B16 B17 B18"),
    ("Are concurrency and search bounds verified?", "B19 B23 B25"),
    ("How far do formal proofs reach?", "B22 B24 B34"),
    ("Are performance or ML claims applicable?", "B26 B27 B33"),
    ("Would statistical comparisons be justified?", "B28 B29 B30"),
    ("Are selection effects and limitations explicit?", "B31 B32 B41"),
    ("What protects shipped materials?", "B35 B36 B37"),
    ("Can the evidence be traced to its source?", "B38 B39 B40"),
    ("What has been reproduced independently?", "B43 B44 B45"),
]


def make(rows):
    controls = {r["id"]: r for r in rows}
    keys = [k for _, s in GROUPS for k in s.split()]
    required = {f"{prefix}{i:02d}" for prefix in "AB" for i in range(1, 46)}
    if (
        len(rows) != 90
        or len(GROUPS) != 30
        or any(len(s.split()) != 3 for _, s in GROUPS)
        or set(keys) != required
        or set(controls) != required
    ):
        raise ValueError("Every source control must occur exactly once")
    order = ["todo", "partial", "done", "n/a"]
    for r in rows:
        if r["edition"] not in order:
            raise ValueError(f"Unknown disposition for {r['id']}")
    result = []
    for i, (q, ids) in enumerate(GROUPS, 1):
        unit = [controls[k] for k in ids.split()]
        statuses = {r["edition"] for r in unit}
        status = next(v for v in order if v in statuses)
        result.append(
            {
                "id": f"T{i:02d}",
                "title": q,
                "status": status,
                "kind": "Repository review",
                "summary": " · ".join(
                    f"{r['id']} {r['title']} [{r['edition']}]" for r in unit
                ),
                "scope": " ".join(dict.fromkeys(r["observation"] for r in unit)),
                "checks": [
                    {
                        "id": r["id"],
                        "criterion": r["check"],
                        "disposition": r["edition"],
                        "evidence": r["evidence"],
                    }
                    for r in unit
                ],
                "sources": list(
                    dict.fromkeys(
                        "https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v"
                        + (ROOT / "VERSION").read_text().strip()
                        + "/"
                        + r["evidence"]
                        for r in unit
                    )
                ),
            }
        )
    return result


def markdown(output):
    lines = [
        "# Thirty questions for a repository review",
        "",
        "This edition groups [the 90 supplied controls](data/checklist.csv) into 30 questions. Each control occurs once. These groups are editorial and carry no accreditation. A group takes the least complete applicable status, with todo before partial before done. When all three checks are outside scope the group is n/a. Later service results belong to the [release record](https://github.com/0thernes/erdos-142-state-of-the-frontier/releases/latest).",
        "",
        "Open **Repository review** in the [atlas](https://0thernes.github.io/erdos-142-state-of-the-frontier/Atlas.html#tiers) to filter, inspect the criteria and export matches. In the [workbook](Evidence.xlsx), use Tiers for questions and Checklist for control-level evidence.",
        "",
        "| ID | Review question | Controls | Status | Evidence and remaining limits |",
        "|---|---|---|---|---|",
    ]
    for row in output:
        refs = " · ".join(f"[{r['id']}]({r['evidence']})" for r in row["checks"])
        lines.append(
            f"| {row['id']} | {row['title']} | {refs} | {row['status']} | {row['scope']} |"
        )
    return ("\n".join(lines) + "\n").encode()


def write():
    output = make(build_checks())
    (ROOT / "data/tiers.json").write_bytes(
        (json.dumps(output, indent=2, ensure_ascii=False) + "\n").encode()
    )
    (ROOT / "REVIEW.md").write_bytes(markdown(output))


def read_rows(filename, fields):
    with (ROOT / "data" / filename).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if reader.fieldnames != fields:
            raise ValueError(f"Unexpected columns in {filename}")
        rows = list(reader)
    if any(None in r or None in r.values() for r in rows):
        raise ValueError(f"Unexpected row width in {filename}")
    return rows


def check():
    fields = ["id", "title", "tier", "applies", "check"]
    source = read_rows("checklist-keys.csv", fields)
    rows = read_rows("checklist.csv", fields + ["edition", "evidence", "observation"])
    if [{k: r[k] for k in fields} for r in rows] != source:
        raise ValueError("Checklist criteria or order differ from checklist-keys.csv")
    output = make(rows)
    if output != json.loads((ROOT / "data/tiers.json").read_bytes()):
        raise ValueError("Tier drift from source controls")
    if markdown(output) != (ROOT / "REVIEW.md").read_bytes():
        raise ValueError("REVIEW.md differs from the 30 review groups")
    manifest = json.loads((ROOT / "repo.yaml").read_bytes())["items"]
    if set(manifest) != {r["id"] for r in rows}:
        raise ValueError("Unexpected inventory IDs")
    for r in rows:
        path = (ROOT / r["evidence"]).resolve()
        if not path.is_relative_to(ROOT) or not path.exists():
            raise ValueError(f"Missing local evidence for {r['id']}")
        m = manifest[r["id"]]
        if (m["status"], m["evidence"], m["note"]) != (
            r["edition"],
            r["evidence"],
            r["observation"],
        ):
            raise ValueError(r["id"])
    print("PASS 90 original controls, inventory, 30 review groups and REVIEW.md")


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["--write"]:
        write()
    check()
