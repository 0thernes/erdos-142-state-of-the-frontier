"""Run selected upstream proofs and certificates in disposable copies. Uses Python 3.12, Node, elan, Git."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

root = Path(__file__).resolve().parent
source = Path(sys.argv[1]).resolve() / "dossier"
pin = "9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce"
if sys.flags.optimize:
    raise RuntimeError("Run without Python optimization")
assert (
    subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=source).decode().strip()
    == pin
)
subprocess.run(["git", "diff", "--quiet", "HEAD", "--", "lab"], cwd=source, check=True)
env = dict(
    os.environ,
    ELAN_TOOLCHAIN="leanprover/lean4:v4.35.0",
    PYTHONUTF8="1",
    PYTHONDONTWRITEBYTECODE="1",
    TEMP=str(source.parent),
    TMP=str(source.parent),
)
tests = [
    ("saturation_powers", "python -B verify.py --lean"),
    ("interval_l2_13", "python -B replay.py"),
    ("capacity32", "python -B verify_walk.py"),
    ("sa3-angle14", "node refined.mjs"),
    ("sa3-angle14", "node symbolic.mjs"),
    ("sa3-angle14", "python -B check_upper.py"),
    ("tower_envelope", "lean -s65536 -j1 -DwarningAsError=true Certificate.lean"),
    ("scale_stability", "python -B check_five.py"),
    ("scale_stability", "python -B check_scales.py"),
    ("sa2_sparse_steps", "python -B verify.py"),
    ("angle23", "python -B verify.py"),
]


def run(test):
    folder, command = test
    with tempfile.TemporaryDirectory(dir=source.parent) as work:
        dest = Path(work) / folder
        shutil.copytree(source / "lab" / folder, dest)
        args = command.split()
        if args[0] == "python":
            args[0] = sys.executable
        p = subprocess.run(
            args,
            cwd=dest,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=1800,
        )
        out = (
            p.stdout.decode("utf8", errors="replace")
            .replace(str(Path(work)), "<temp>")
            .replace(str(source.parent.parent), "<workspace>")
            .replace(os.path.expanduser("~"), "<home>")
            .replace("\r\n", "\n")
        )
        print(folder, command, p.returncode, out[-200:], flush=True)
        row = dict(
            folder=folder, command=command, commit=pin, exit=p.returncode, output=out
        )
        (
            root
            / "receipts"
            / (folder + "-" + command.split()[0] + "-" + command.split()[-1] + ".json")
        ).write_text(json.dumps(row, indent=2, ensure_ascii=False), encoding="utf8")
        return row


(root / "receipts").mkdir(exist_ok=True)
with ThreadPoolExecutor(1) as pool:
    results = list(pool.map(run, tests))
if any(r["exit"] for r in results):
    sys.exit(1)
