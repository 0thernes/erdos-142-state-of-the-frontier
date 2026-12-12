"""Local entry point for reading, verification and publication builds."""

import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
commands = {
    "setup": [
        [
            "-c",
            "import sys, pathlib, csv, json, hashlib; sys.exit(0 if sys.version_info >= (3,12) else 'Python 3.12 or later is required')",
        ]
    ],
    "reproduce": [["verify.py"]],
    "test": [["verify.py"]],
    "full": [["verify.py", "--full"]],
    "build": [["prepare.py"], ["build.py"], ["paper/build.py"]],
    "lean": [["formal/replay.py"]],
    "examples": [["examples/ratios.py"]],
    "audit": [["tests/contracts.py"], ["release.py", "--check"]],
    "site": [["site_build.py"]],
    "lint": [["-m", "compileall", "-q", "-x", r"(\.venv|build|_site)", "."]],
    "archive": [["release.py", "--zip"]],
}
if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        print("python -B tasks.py [" + " | ".join(commands) + "]")
        raise SystemExit(0 if len(sys.argv) == 1 else 2)
    for args in commands[sys.argv[1]]:
        subprocess.run([sys.executable, "-B", *args], cwd=root, check=True)
