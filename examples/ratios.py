"""A standalone example of exact arithmetic on the frozen panel."""

import json
from fractions import Fraction
from pathlib import Path

cells = json.loads(
    (Path(__file__).resolve().parents[1] / "data/cutoffs.json").read_bytes()
)
beta = {r["D"]: Fraction(r["density"]) for r in cells if r["k"] == 3}
for d, expected in ((26, "189/260"), (42, "13/15")):
    q = beta[2 * d] / beta[d]
    if str(q) != expected:
        raise ValueError(d)
    print(d, q)
