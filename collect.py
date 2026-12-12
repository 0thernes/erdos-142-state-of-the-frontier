"""Rebuild the public corpus index from 3 pinned Git checkouts. No network requests."""

import collections
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

root = Path(__file__).resolve().parent
out = root / "data"
out.mkdir(exist_ok=True)
if sys.flags.optimize:
    raise RuntimeError("Run without Python optimization for evidence checks.")
repos = {
    "atlas": ("erdos-142-atlas", "58561c07aa30982ed1fe9545a3eb8e961358403e"),
    "dossier": (
        "erdos-142-frontier-dossier",
        "9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce",
    ),
    "ten": ("erdos-142-ten-frontiers", "30528345af76f4597fff1fab317832fef6ad5cdd"),
}


def save(name, val):
    (out / (name + ".json")).write_text(
        json.dumps(val, ensure_ascii=False, indent=1) + "\n", encoding="utf8"
    )


def table(name, rows, delimiter=","):
    with (out / (name + ".csv")).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter=delimiter)
        w.writeheader()
        w.writerows(rows)


def digest(b):
    return hashlib.sha256(b).hexdigest()


def main():
    files = []
    studies = []
    stats = {}
    papers = []
    allLab = collections.defaultdict(list)
    manifests = {}
    for key, dirName in zip(repos, sys.argv[1:], strict=True):
        repo, rev = repos[key]
        d = Path(dirName).resolve()

        def git(*args):
            return subprocess.check_output(["git", *args], cwd=d)

        if git("rev-parse", "HEAD").decode().strip() != rev:
            raise ValueError(f"Expected {rev}")
        git("diff", "--quiet", "HEAD")
        url = "https://github.com/0thernes/" + repo + "/blob/" + rev + "/"
        tree = git("ls-tree", "-rz", rev).decode().strip("\0").split("\0")
        tracked = {}
        for row in tree:
            meta, path = row.split("\t", 1)
            mode, kind, blob = meta.split()
            if kind != "blob":
                continue
            tracked[path] = blob

        def raw(f):
            b = git("show", rev + ":" + f)
            if (
                hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()
                != tracked[f]
            ):
                raise ValueError(f)
            return b

        def read(f):
            return raw(f).decode("utf-8-sig", errors="replace")

        ext = collections.Counter()
        labs = collections.defaultdict(list)
        for f, b in tracked.items():
            suff = Path(f).suffix.lower()
            ext[suff] += 1
            link = url + quote(f)
            item = dict(repository=key, path=f, git_blob=b, url=link)
            files.append(item)
            if suff == ".pdf":
                papers.append(dict(title=Path(f).stem, **item))
            if f.startswith("lab/") and f.count("/") >= 2:
                group = f.split("/")[1]
                labs[group].append(f)
                allLab[group].append(key)
        for group, fs in sorted(labs.items()):
            readme = "lab/" + group + "/README.md"
            if readme in fs:
                txt = read(readme)
                title = next(
                    (x[2:].strip() for x in txt.splitlines() if x.startswith("# ")),
                    group,
                )
                title = re.sub(r"\[([^\]]+)\]\(.+?\)", r"\1", title)
            else:
                title = group.replace("_", " ")
            pdfs = [p for p in fs if p.endswith(".pdf")]
            studies.append(
                dict(
                    title=title,
                    repository=key,
                    folder=group,
                    guide=readme in fs,
                    files=len(fs),
                    lean=sum(p.endswith(".lean") for p in fs),
                    papers=len(pdfs),
                    url=(url + quote(readme))
                    if readme in fs
                    else url.replace("/blob/", "/tree/") + quote("lab/" + group),
                    pdfs=" | ".join(url + quote(f) for f in pdfs),
                )
            )
        for n in ("LICENSE", "NOTICE", "THIRD_PARTY_NOTICES.md"):
            if n in tracked:
                (out / (key + "-" + n)).write_bytes(raw(n))
        stats[key] = dict(
            repository=repo,
            commit=rev,
            date=git("log", "-1", "--format=%cI").decode().strip(),
            tree=git("rev-parse", "HEAD^{tree}").decode().strip(),
            url=url.replace("/blob/", "/tree/")[:-1],
            files=len(tracked),
            unique_blobs=len(set(tracked.values())),
            lab_directories=len(labs),
            guides=sum("lab/" + k + "/README.md" in fs for k, fs in labs.items()),
            **{
                x: ext["." + x]
                for x in [
                    "pdf",
                    "lean",
                    "tex",
                    "md",
                    "py",
                    "rs",
                    "cpp",
                    "lrat",
                    "cnf",
                    "json",
                ]
            },
        )
        for fname in (
            "CHECKSUMS.sha256",
            "white-paper/MANIFEST.sha256",
            "MANIFEST.sha256",
        ):
            if fname not in tracked:
                continue
            results = collections.Counter()
            diff = []
            for line in read(fname).splitlines():
                m = re.match(r"^([0-9a-fA-F]{64})\s+\*?(.+?)\s*$", line)
                if not m:
                    continue
                sha, path = m.groups()
                path = path.removeprefix("./")
                if fname.startswith("white-paper/") and not path.startswith(
                    "white-paper/"
                ):
                    path = "white-paper/" + path
                if path not in tracked:
                    state = "missing"
                else:
                    data = (d / path).read_bytes()
                    if digest(data) == sha.lower():
                        state = "match"
                    elif digest(data.replace(b"\r\n", b"\n")) == sha.lower():
                        state = "normalized_LF"
                    else:
                        state = (
                            "git_match"
                            if digest(raw(path)) == sha.lower()
                            else "mismatch"
                        )
                results[state] += 1
                if state in ("missing", "mismatch"):
                    diff.append(path)
            manifests[key + "/" + fname] = dict(counts=dict(results), exceptions=diff)
        if key == "atlas":
            for name, fn, sep in [
                ("findings", "FINDINGS.tsv", "\t"),
                ("bounds", "BOUND_ZOO.csv", ","),
            ]:
                buf = raw(fn)
                (out / fn).write_bytes(buf)
                rows = list(
                    csv.DictReader(buf.decode("utf-8-sig").splitlines(), delimiter=sep)
                )
                if any(None in r for r in rows):
                    raise ValueError(name)
                stats[key][name] = dict(
                    records=len(rows),
                    id_count=len(set(r["id"] for r in rows)),
                    sha256=digest(buf),
                    labels=dict(collections.Counter(r["label"] for r in rows)),
                )
                save(
                    name,
                    [
                        dict(**r, url=url + fn + "#L" + str(i))
                        for i, r in enumerate(rows, 2)
                    ],
                )
        print(key, stats[key], flush=True)
    stats["combined"] = dict(
        paths=len(files),
        unique_blobs=len(set(x["git_blob"] for x in files)),
        pdf_paths=len(papers),
        pdf_unique=len(set(x["git_blob"] for x in papers)),
        lean_paths=sum(x["path"].endswith(".lean") for x in files),
        lean_unique=len(
            set(x["git_blob"] for x in files if x["path"].endswith(".lean"))
        ),
        labs=len(allLab),
        lab_shared=sum(len(set(x)) > 1 for x in allLab.values()),
    )
    print(stats["combined"])
    print({k: v["counts"] for k, v in manifests.items()})
    save("corpus", stats)
    save("manifest-audit", manifests)
    table("paths", files)
    table("studies", studies)
    table("papers", papers)
    save("studies", studies)
    save("papers", papers)
    if any(x["exceptions"] for x in manifests.values()):
        raise ValueError("Source manifest discrepancy")


if __name__ == "__main__":
    main()
