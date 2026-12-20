"""Create a manifest from staged bytes or check and archive a clean edition."""

import hashlib
import subprocess
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parent
manifest = root / "SHA256SUMS"
version = (root / "VERSION").read_text().strip()
stem = "Erdos142-Frontier-v" + version


def git(*args):
    return subprocess.check_output(["git", *args], cwd=root)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def files():
    listed = git("ls-files", "-z").decode("utf8").strip("\0").split("\0")
    if not listed or "Report.pdf" not in listed or len(listed) != len(set(listed)):
        raise ValueError("Stage a complete edition first.")
    for name in sorted(listed):
        path = root / name
        if (
            not path.is_file()
            or path.is_symlink()
            or not path.resolve().is_relative_to(root)
        ):
            raise ValueError(name)
        yield name, path.read_bytes()


def checked_manifest(payload):
    """Validate the chapter export and edition inventory before sealing either."""
    import csv
    import io

    from edition import audit, chapters, combined, special

    expected = "\n\n---\n\n".join(
        payload[k].decode("utf8").replace("\r\n", "\n").strip() for k in chapters
    ).encode("utf8") + b"\n"
    if payload[combined] != expected:
        raise ValueError(
            "Consolidated text differs. Review the chapter edits, then regenerate "
            "the guide and audit with python -B edition.py --write."
        )
    rows = csv.DictReader(io.StringIO(payload[audit].decode("utf8"), newline=""))
    seen, current = set(), set()
    for row in rows:
        path = row["path"]
        if path in seen:
            raise ValueError(f"Duplicate edition row for {path}")
        seen.add(path)
        if row["change"] == "retired":
            continue
        current.add(path)
        if path not in payload:
            raise ValueError(f"Missing edition file {path}")
        if path not in special and row["edition_sha256"] != digest(payload[path]):
            raise ValueError(f"Stale edition hash for {path}. Review the change and rerun edition.py --write.")
    if current != set(payload):
        raise ValueError("Edition inventory differs from tracked paths. Review data/README.md.")
    return "".join(
        digest(payload[k]) + "  " + k + "\n" for k in sorted(payload) if k != manifest.name
    ).encode("utf8")


def main(option):
    if option not in ("--manifest", "--check", "--zip"):
        raise SystemExit("Use --manifest, --check or --zip")
    if option != "--manifest" and git(
        "ls-files", "--others", "--exclude-standard", "-z"
    ):
        raise ValueError("Unexpected untracked file. Use a clean checkout.")
    git("diff", "--exit-code", "--quiet")
    payload = dict(files())
    sums = checked_manifest(payload)
    if option == "--manifest":
        manifest.write_bytes(sums)
        print("Wrote SHA256SUMS. Stage it separately before checking.")
        return
    if payload.get(manifest.name) != sums:
        raise ValueError("SHA256SUMS differs from the tracked file set or file bytes.")
    print("PASS tracked file set and hashes", len(payload) - 1)
    if option == "--zip":
        git("diff", "--exit-code", "--quiet", "HEAD")
        target = root.parent / (stem + ".zip")
        with ZipFile(target, "x") as bundle:
            for name, content in payload.items():
                info = ZipInfo(stem + "/" + name, (2026, 12, 12, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                bundle.writestr(
                    info, content, compress_type=ZIP_DEFLATED, compresslevel=9
                )
        with ZipFile(target) as bundle:
            if bundle.testzip() is not None or len(bundle.infolist()) != len(payload):
                raise ValueError("Damaged ZIP")
            for k, b in payload.items():
                if bundle.read(stem + "/" + k) != b:
                    raise ValueError(k)
        line = digest(target.read_bytes()) + "  " + target.name + "\n"
        target.with_suffix(".zip.sha256").write_bytes(line.encode())
        print(line.strip())


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) == 2 else None)
