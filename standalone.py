"""Second reproduction run, isolated standard-library Lean checks plus the cutoff table."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from collect import repos, root

source = Path(sys.argv[1]).resolve() / "atlas"
pin = repos["atlas"][1]
if (
    subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=source).decode().strip()
    != pin
):
    raise ValueError(pin)
subprocess.run(["git", "diff", "--quiet", "HEAD", "--", "lab"], cwd=source, check=True)
env = dict(
    os.environ,
    ELAN_TOOLCHAIN="leanprover/lean4:v4.35.0",
    PYTHONUTF8="1",
    PYTHONDONTWRITEBYTECODE="1",
    TMP=str(source.parent),
    TEMP=str(source.parent),
)
commands = {
    "p9": ["AlmostPeriod.lean", "Scale.lean", "verify.py"],
    "interval_growth": ["IntervalGrowth.lean", "check.py"],
    "five_blocks": ["Lower.lean", "check_five.py"],
    "sa2_step_budget": ["StepBudget.lean", "check.py"],
    "angle23": ["check_doubling.py --atlas ../out/beta_decay.json"],
}
(root / "receipts").mkdir(exist_ok=True)
failed = False
for folder, cmds in commands.items():
    with tempfile.TemporaryDirectory(dir=source.parent) as td:
        dest = Path(td) / folder
        shutil.copytree(source / "lab" / folder, dest)
        if folder == "angle23":
            (dest.parent / "out").mkdir()
            shutil.copy(source / "lab/out/beta_decay.json", dest.parent / "out")
        for arg in cmds:
            cmd = (
                "lean -s65536 -j1 -DwarningAsError=true "
                if arg.endswith(".lean")
                else "python -B "
            ) + arg
            args = cmd.split()
            if args[0] == "python":
                args[0] = sys.executable
            p = subprocess.run(
                args, cwd=dest, env=env, capture_output=True, timeout=600
            )
            out = (
                (p.stdout + p.stderr)
                .decode("utf8", errors="replace")
                .replace(str(Path(td)), "<temp>")
                .replace(str(source.parent.parent), "<workspace>")
                .replace(os.path.expanduser("~"), "<home>")
                .replace("\r\n", "\n")
            )
            failed |= p.returncode != 0
            row = dict(
                folder=folder, commit=pin, command=cmd, exit=p.returncode, output=out
            )
            print(folder, arg, p.returncode, out[-135:], flush=True)
            (
                root / "receipts" / ("atlas-" + folder + "-" + arg.split()[0] + ".json")
            ).write_text(json.dumps(row, indent=2, ensure_ascii=False), encoding="utf8")

if failed:
    raise SystemExit(1)
