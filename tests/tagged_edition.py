"""Verify the GitHub source ZIP for edition 1.4.0, without extracting it."""

import argparse
import hashlib
from pathlib import Path
from zipfile import ZipFile

REVISION = "1d8dea6122932edf17fc894927bc95086c8d804f"
MANIFEST = "784436f21b9fd4b38f5e5fae72ace843cf2865083a79e2264e0fe4261222babf"


def check(path):
    prefix = f"erdos-142-state-of-the-frontier-{REVISION}/"
    with ZipFile(path) as archive:
        files = [entry for entry in archive.infolist() if not entry.is_dir()]
        names = {entry.filename for entry in files}
        if len(names) != len(files) or len(names) != 231:
            raise ValueError("Expected 231 distinct files")
        raw = archive.read(prefix + "SHA256SUMS")
        if hashlib.sha256(raw).hexdigest() != MANIFEST:
            raise ValueError("The original manifest bytes have changed")
        hashes = {}
        for line in raw.decode("utf8").splitlines():
            digest, name = line.split("  ", 1)
            hashes[prefix + name] = digest
        if len(hashes) != 230 or set(hashes) | {prefix + "SHA256SUMS"} != names:
            raise ValueError("File inventory differs from the pinned edition")
        for name, digest in hashes.items():
            with archive.open(name) as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
                    raise ValueError(f"Content differs: {name}")
    print("PASS original manifest and all 230 listed files at", REVISION)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_zip", type=Path)
    check(parser.parse_args().source_zip)
