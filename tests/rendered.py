"""Check freshly rendered content without attesting to released file digests."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify import browser_test
from browser import run

if __name__ == "__main__":
    browser_test()
    run(Path(__file__).resolve().parents[1].as_uri() + "/")
    print("Rendered content only. Run verify.py on an intact release for hashes.")
