"""Independent finite C25 replay. No network, proof execution or floating point."""
from collections import defaultdict
from itertools import combinations, product
from math import prod
from pathlib import Path
import json
import re

ALPHABET = "BNADOHV"
SOURCE = "https://github.com/0thernes/zero-error-torus-frontier/blob/af343aaa1701637e23733ac0abd7a8f9b2e22b60/lean/ZeroErrorFrontier/"
SEPARATION = SOURCE + "SeparationCalculus.lean"
QUOTIENT = SOURCE + "CosetQuotient.lean"
RECORD = SOURCE + "WorldRecords.lean"
WITNESS = Path(__file__).with_name("c25-witness.json")


def require(test, message):
    if not test:
        raise ValueError(message)


def extract_tables(source):
    """Read only the finite letter data from the fixed Lean text, never evaluate it."""
    def words(s, n):
        return ["".join(re.findall(r"[A-Z]", chunk)) for chunk in
                re.findall(r"mk" + str(n) + r"(?:\s+[.][BNADOHV]){" + str(n) + "}", s)]

    out = {}
    for tag in ("T3c", "T3e"):
        body = source.split("def tbl"+tag+" :", 1)[1].split("/--", 1)[0]
        rows = re.findall(r"[|] [.]([BNADOHV]) => \[([^]]*)\]", body)
        require(len(rows) == len(ALPHABET), "missing substitution row")
        out[tag] = {k:words(row, 3) for k,row in rows}
    out["C4b"] = words(source.split("def codeC4b :", 1)[1].split("]", 1)[0], 4)
    return out


def words25():
    """Generate each 4-coordinate constituent via 625 translates of every index pair."""
    points = [(2*(i//3) + int(i%3==2), (8*i+(i+8)//9)%25) for i in range(37)]
    shifted = [((a+1)%25,(b-1)%25) for a,b in points]
    parts = {"B": points[1:], "N": [x for i,x in enumerate(shifted) if i not in (0,34)],
             "A": [shifted[0]], "D": [shifted[34]], "O": [(0,0)], "H": [(24,0)], "V": [(0,0)]}
    return {k:{(u,v,y,(2*u+4*v+z)%25) for y,z in points for u,v in product(range(25), repeat=2)}
            for k,points in parts.items()}


def separate(parts):
    """Infer separation from vertices, including equality as a conflict across classes."""
    require(set(parts)==set(ALPHABET), "base alphabet")
    membership = defaultdict(set)
    for k,words in parts.items():
        for w in words:
            require(len(w)==4 and all(0<=x<25 for x in w), "base vertex range")
            membership[w].add(k)
    offsets = [v for v in product((-1,0,1),repeat=4) if any(v)]
    forbidden = {k:set() for k in parts}
    for (u,v,y,z),own in membership.items():
        hits = set()
        for a,b,c,d in offsets:
            tags = membership.get(((u+a)%25,(v+b)%25,(y+c)%25,(z+d)%25))
            if tags:
                hits.update(tags)
        require(own.isdisjoint(hits), "base internal conflict")
        for k in own:
            forbidden[k].update(own)
            forbidden[k].update(hits)
    sep = {(x,y) for x,y in product(parts,repeat=2) if y not in forbidden[x]}
    require(all((y,x) in sep for x,y in sep), "asymmetric separation")
    return sep, len(membership), len(membership)*len(offsets)


def next_stage(table, weights, sep, width, terminal=False):
    """Each row is a union of pairwise separated Cartesian products.
    Sums are exact since separated products cannot overlap.
    """
    def compare(left,right):
        require(any(pair in sep for pair in zip(left,right,strict=True)), "product conflict")

    require(set(table)==({"final"} if terminal else set(ALPHABET)), "row keys")
    out = {}
    internal = cross = 0
    for k,rows in table.items():
        require(all(len(w)==width and set(w)<=set(ALPHABET) for w in rows), "word alphabet or length")
        for a,b in combinations(rows,2):
            compare(a,b)
            internal += 1
        out[k] = sum(prod(weights[x] for x in w) for w in rows)
    if not terminal:
        for x,y in sorted(sep):
            if x<y:
                for a,b in product(table[x],table[y]):
                    compare(a,b)
                    cross += 1
    return out, {"within":internal,"cross":cross,"weights":out}


def cycle25():
    doc = json.loads(WITNESS.read_text(encoding="utf8"))
    require(doc["source"]==SEPARATION+"#L961-L1013", "table source")
    tables = doc["tables"]
    parts = words25()
    weights = {k:len(v) for k,v in parts.items()}
    require(weights==dict(B=22500,N=21875,A=625,D=625,O=625,H=625,V=625), "base sizes")
    sep,vertices,checks = separate(parts)
    # Use the prescribed subset of independent pairs, after testing them directly.
    requested = "BO BH BV NA ND NO NH NV AD AH DV".split()
    required = {tuple(w) for w in requested+[w[::-1] for w in requested]}
    require(required <= sep, "missing base separation")
    result = {"base_weights":weights,"distinct_base_vertices":vertices,
              "directed_neighbors_checked":checks,"required_pairs":requested,
              "additional_pairs":sorted(a+b for a,b in sep-required if a<b)}
    for stage in ("T3c","T3e"):
        weights,result[stage] = next_stage(tables[stage],weights,required,3)
    final,result["C4b"] = next_stage({"final":tables["C4b"]},weights,required,4,True)
    cardinality = final["final"]
    target = 12344196091426841
    require(target**144<=cardinality*10**2160<(target+1)**144,"C25 decimal floor")
    require(cardinality>23125**36, "C25 baseline")
    result["capacity_lower_bound"] = "12.344196091426841"
    result["power"] = 144
    return result
