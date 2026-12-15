"""Maintain the owner's 90 control observations and regenerate the review and schema-compatible manifest."""

import csv
import json

from collect import out, root, table

groups = {}


def record(ids, status, path, note):
    for code in ids.split():
        if code in groups:
            raise ValueError(code)
        groups[code] = dict(status=status, evidence=path, note=note)


record(
    "A01 A03 A04 A05 A42",
    "done",
    "README.md",
    "Purpose, active status, short examples, local opening and the rendered atlas preview.",
)
record(
    "A02 A19",
    "done",
    "README.md",
    "Two local badges and a passing GitHub workflow. About includes the live reading copy and 17 topics.",
)
record(
    "A06",
    "done",
    "LICENSE",
    "Apache-2.0 for original materials. External terms in NOTICE and THIRD_PARTY_NOTICES.md.",
)
record(
    "A07 A41",
    "done",
    "CHANGELOG.md",
    "Version history preserves the first release and explains changes to the evidence schema.",
)
record(
    "A08",
    "done",
    "VERSION",
    "The edition check compares the tag when present, source version, citation, report and paper input.",
)
record(
    "A09",
    "done",
    "verify.py",
    "Default checks use Python 3.12 and include adversarial fixtures. Full mode also inspects rendered outputs.",
)
record(
    "A11 A36",
    "partial",
    ".github/workflows/verify.yml",
    "Read live main, release tag and Pages run records. Source describes the jobs. Deployment status is external.",
)
record(
    "A12",
    "done",
    ".gitignore",
    "Raw checkpoints, local environments and transient builds excluded. Release deliverables are intentional tracked files.",
)
record(
    "A13",
    "partial",
    ".gitattributes",
    "Seven hash-bound native verification kit sources retain mixed line endings to preserve run evidence. Byte-preserving checkout is intentional.",
)
record(
    "A20",
    "partial",
    "docs/ARCHITECTURE.md",
    "The architecture diagram and reader links are available. The file uses uppercase letters while the supplied path is lowercase.",
)
record(
    "A44",
    "partial",
    "docs/glossary.md",
    "See docs/faq.md for five linked questions. The glossary covers core terminology, with no automated test of every term in the README.",
)
for i, p in {
    "14": "CONTRIBUTING.md",
    "15": "CODE_OF_CONDUCT.md",
    "16": "SECURITY.md",
    "17": "SUPPORT.md",
    "21": "docs/adr/README.md",
    "22": "CITATION.cff",
    "29": "ROADMAP.md",
    "31": "tasks.py",
    "32": "AGENTS.md",
    "33": ".env.example",
    "43": "examples/README.md",
}.items():
    record(
        "A" + i,
        "done",
        p,
        "Project-specific instructions or metadata. See the linked file and the verification guide.",
    )
record(
    "A18",
    "partial",
    ".github/ISSUE_TEMPLATE/config.yml",
    "Three structured forms. The live issue chooser depends on the default branch.",
)
record(
    "A23",
    "done",
    "CHANGELOG.md",
    "Git history distinguishes the original edition, comparative changes, proof kit and publication.",
)
record(
    "A24 B35",
    "partial",
    "SECURITY.md",
    "Private reporting, repository protections and local screening. No exhaustive third-party security review.",
)
record(
    "A26",
    "partial",
    "Preview.png",
    "Browser rendering and site preview metadata supplied. The repository social preview is a separate setting.",
)
record(
    "A28",
    "n/a",
    "requirements.txt",
    "A static publication with a rendering toolchain. No installable application package.",
)
record(
    "A30",
    "done",
    "docs/labels.tsv",
    "All ten issue classes are present alongside review-specific labels.",
)
record(
    "A34",
    "partial",
    "docs/operations.md",
    "Local verification, recovery and file budgets documented. No continuous monitoring service assumed.",
)
record(
    "A35",
    "done",
    "Audit.md",
    "Archived offsite on Software Heritage at swh:1:snp:124aeb07f9d0a3d58009f6edbae0ae9d192faa92 (request 2763761, accepted/succeeded/full); release checksums in SHA256SUMS.",
)
record(
    "A38",
    "partial",
    "web/atlas.css",
    "Keyboard and viewport checks plus axe-core scans of default views. Translated and assistive technology coverage remains open.",
)
record(
    "A39",
    "partial",
    "THIRD_PARTY_NOTICES.md",
    "Upstream notices retained. Bundled Lean source, public datasets and adapted controls identified.",
)
record(
    "A40 B33",
    "n/a",
    "Audit.md",
    "No trained system or model inference in the distributed application.",
)
record(
    "B01 B02 B03",
    "partial",
    "REPLICATION.md",
    "Pinned source and Python dependencies with reproducible checks. Browser fonts, system packages and TeX bundle can vary.",
)
record(
    "B41 B42",
    "done",
    "CLAIMS.md",
    "Lead comparisons have a precise scope, linked evidence, limits and explicit falsifiers.",
)
record(
    "B08 B12",
    "done",
    "finite-check/supplement.json",
    "Independent finite fixtures, differential checks and negative controls. Receipts preserve original counts separately.",
)
record(
    "B07 B09 B10 B11 B13 B14 B15 B21",
    "partial",
    "tests/contracts.py",
    "Includes generated comparisons, boundary cases, corrupted inputs and metamorphic checks. Limited to named properties.",
)
record(
    "B16 B18 B19 B23 B24 B25",
    "todo",
    "LIMITATIONS.md",
    "No complete qualification at this level is claimed. See the verification boundaries.",
)
record(
    "B17",
    "partial",
    ".github/workflows/verify.yml",
    "Python compilation and local static review cover selected failure modes. Full strict lint remains open.",
)
record(
    "B20",
    "done",
    "tests/contracts.py",
    "Compare integer and rational results exactly. Rounding illustrations use stated tolerances.",
)
record(
    "B22",
    "partial",
    "formal/README.md",
    "Three standalone Lean files, same-kernel replay and six axiom reports. The full geometric exclusion is outside this boundary.",
)
record(
    "B26 B27 B28 B29 B30 B31 B32",
    "n/a",
    "Audit.md",
    "Retrospective mathematical review and exact enumerations. No performance comparison, sampling inference or prospective intervention.",
)
record(
    "B34 B44 B45",
    "partial",
    "docs/PAPER_REVIEW.md",
    "Adversarial examination and alternative implementations in this program. External human review remains open.",
)
record(
    "B36",
    "done",
    "docs/threat-model.md",
    "Assets, entry points and remaining trust assumptions are documented.",
)
record(
    "B37 B39",
    "done",
    "SHA256SUMS",
    "All distributed files except the manifest itself are hashed. The complete ZIP has its own digest.",
)
record(
    "B38",
    "partial",
    ".github/workflows/verify.yml",
    "Attestation is a tag-time service operation. Check its actual subject digest externally.",
)
record(
    "B40",
    "partial",
    "data/replays.json",
    "Selected commands with receipts, plus separately documented finite and portfolio checks.",
)
record(
    "B43",
    "partial",
    "REPLICATION.md",
    "Public clone and cross-platform tests cover the offline suite. Independent full high-cost reproduction remains open.",
)


record(
    "A10 A25 A27",
    "done",
    ".github/workflows/verify.yml",
    "The previous release passed Windows, Ubuntu and deployment checks. See the current release record for results at the final revision.",
)
record(
    "A45",
    "partial",
    "docs/privacy.md",
    "Data fields, handling, local export and removal documented. The browser has no server-side user log to test for redaction.",
)
record(
    "B04 B05",
    "partial",
    "CLAIMS.md",
    "Lead claims have challenge conditions. No exhaustive per-sentence test and mutation mapping.",
)
record(
    "B06",
    "partial",
    "tests/browser.py",
    "Selected invalid residues, numerical domains, search and finite examples are covered. Rejections are not exhaustive.",
)

record(
    "A37",
    "done",
    "docs/operations.md",
    "The portable contract tests publish both uncompressed sizes and advisory limits on each CI run.",
)


def build_checks():
    with (out / "checklist-keys.csv").open(encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    if set(groups) != {r["id"] for r in rows} or len(rows) != 90:
        raise ValueError("standards")
    for r in rows:
        e = groups[r["id"]]
        r.update(edition=e["status"], evidence=e["evidence"], observation=e["note"])
    table("checklist", rows)
    flags = {
        k: k not in ("package", "ai", "service", "perf", "experimental", "ml")
        for k in "public package visual ui native ai personal_data service deployed api perf concurrent numeric experimental ml formal".split()
    }
    config = dict(
        standard="1.2.0",
        name="erdos-142-state-of-the-frontier",
        description="Comparative mathematical review, interactive atlas and verification tools",
        owner="0thernes",
        year=2026,
        project_type="research",
        stack=["python", "c-cpp", "other"],
        flags=flags,
        items=dict(sorted(groups.items())),
    )
    (root / "repo.yaml").write_bytes(
        (json.dumps(config, indent=2, ensure_ascii=False) + "\n").encode()
    )
    return rows


if __name__ == "__main__":
    build_checks()
