"""Deterministic tests of mathematical examples, finite checks and version contracts."""

import csv
import json
import math
import os
import random
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def require(x, why):
    if not x:
        raise ValueError(why)


def data(n):
    return json.loads((root / "data" / (n + ".json")).read_bytes())


def okword(s, k, d):
    return all(
        any(s[(i + j * t) % len(s)] == "0" for j in range(k))
        for i in range(len(s))
        for t in range(1, d + 1)
    )


def oracle(s, k, d):
    full = s * (k * d + 1)
    for step in range(1, d + 1):
        for i in range(len(s)):
            if full[i : i + k * step : step] == "1" * k:
                return False
    return True


def properties():
    rng = random.Random(142)
    for _ in range(1200):
        n = rng.randrange(1, 26)
        k = rng.randrange(3, 9)
        d = rng.randrange(1, 15)
        s = "".join(rng.choice("01") for _ in range(n))
        ref = oracle(s, k, d)
        require(
            ref
            == okword(s, k, d)
            == okword(s[::-1], k, d)
            == okword(s[1:] + s[:1], k, d),
            s,
        )
        if not ref:
            require(not okword(s, k, d + 1), "monotonicity")
    require(not okword("1", 3, 1), "period-one repeated residue")
    cuts = {(r["k"], r["D"]): r for r in data("cutoffs")}
    require(
        len(cuts) == 226
        and all(v["status"] == "Both sides checked" for v in cuts.values()),
        "scope",
    )
    for r in data("ratios"):
        i = r["id"]
        require(
            Q(r["summary"]) == Q(cuts[3, 2 * i]["density"]) / Q(cuts[3, i]["density"]),
            i,
        )
    require(
        len(data("ratios")) == 42 and not okword(cuts[3, 12]["word"], 3, 13), "boundary"
    )
    require(268**2 - 76618 == -4794, "tail")
    require(Q(952, 2475) - Q(8, 21) == Q(64, 17325), "round-three gap")
    require(Q(22829073, 2500000) * 3 + 4 == Q("31.3948876"), "remainder")
    x = math.sqrt(2 * math.log2(69))
    loss = lambda d: math.log(2) * (d - x) ** 2 / d * math.sqrt(math.log(69))
    require(round(x) == 3 and loss(3) > 0.102015 > loss(4), "rounding")
    require(
        math.isclose(6 * math.log2(5 / 3) ** (1 / 3), 5.41959692926, rel_tol=1e-10),
        "coefficient",
    )
    S = set(sum(v * 3**i for i, v in enumerate(t)) for t in product(range(2), repeat=3))
    require(
        all(
            any(2 * y - z == n for z, y in combinations(sorted(S), 2))
            for n in range(14, 27)
        ),
        "index",
    )
    require(all(2 * y - z != 27 for z, y in combinations(sorted(S), 2)), "last point")


def edition():
    v = (root / "VERSION").read_text().strip()
    for file in [
        "README.md",
        "CITATION.cff",
        "Report.md",
        "CHANGELOG.md",
        "Dossier.md",
        "paper/edition.tex",
        "Lab.html",
        "Atlas.html",
    ]:
        require(v in (root / file).read_text(encoding="utf8"), file)
    tag = os.environ.get("GITHUB_REF", "")
    if tag.startswith("refs/tags/"):
        require(tag == "refs/tags/v" + v, tag)
    for k, n in [
        ("inputs", 14),
        ("corrections", 23),
        ("release-review", 43),
        ("ratios", 42),
    ]:
        records = data(k)
        require(len(records) == len({r["id"] for r in records}) == n, k)
    for badge, word in [("edition", v), ("license", "Apache 2.0")]:
        require(
            word in (root / "docs" / (badge + ".svg")).read_text(encoding="utf8"), badge
        )
    for name, limit in [("Atlas.html", 10 * 1024 * 1024), ("Lab.html", 100 * 1024)]:
        n = (root / name).stat().st_size
        print(
            name,
            n,
            "bytes, advisory budget",
            limit,
            "within" if n <= limit else "above",
        )
    rows = json.loads((root / "repo.yaml").read_bytes())["items"]
    require(len(rows) == 90, "items")
    for k, row in rows.items():
        require((root / row["evidence"]).exists() or row["evidence"] == "SHA256SUMS", k)
    with (root / "data/paths.csv").open(encoding="utf-8-sig") as f:
        paths = list(csv.DictReader(f))
    for suffix in (".lean", ".pdf", ""):
        part = [r for r in paths if r["path"].endswith(suffix)]
        require(
            (len(part), len({r["git_blob"] for r in part}))
            == {".lean": (1435, 1046), ".pdf": (212, 141), "": (6499, 5014)}[suffix],
            suffix,
        )
    comparisons = data("comparisons")
    require(
        len(comparisons) == 22 and len({r["kind"] for r in comparisons}) == 5,
        "field coverage",
    )
    for i, r in enumerate(comparisons, 1):
        require(
            r["id"] == f"F{i:02d}"
            and r["sources"]
            and all(s.startswith("https://") for s in r["sources"]),
            r["id"],
        )
    for n in [
        "findings",
        "bounds",
        "cutoffs",
        "papers",
        "studies",
        "roadmap",
        "claims",
        "gaps",
        "conflicts",
        "replays",
        "ratios",
        "inputs",
        "corrections",
    ]:
        require(len(data(n)) > 0, n)
    print(
        "PASS edition, 1,200 seeded differential tests, reflection, translation and exact boundaries"
    )


if __name__ == "__main__":
    properties()
    edition()
