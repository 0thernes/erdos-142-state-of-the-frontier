"""Rebuild the historical bibliography from 202 public, SHA-256-pinned inputs.

No imports from source repositories. No downloaded code executes. The --sources
flag opts into memory-only reads. Without --output the release stays untouched.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import time
from urllib.request import urlopen

from cycle25 import RECORD, SEPARATION, WITNESS, extract_tables
from verify import C29

HOME = Path(__file__).resolve().parent
ROOT = HOME.parent
BASE = "https://github.com/0thernes/"
ARCHIVE = "0thernes-research-archive"
MATH = "unsolved-mathematics"
MEGA = "unsolved-problems-mega-atlas"
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
MEGA_STEM = "outputs/MegaAtlas_Unsolved_Problems_V2"
LABELS = {"ANSWERS_PUBLISHED_QUESTION":"Literature response", "NEW_THEOREM":"Proposed new result",
          "BOUNDED_CASE":"Bounded or partial", "KNOWN_RESULT_FORMALIZED":"Known result formalized",
          "ENGINEERING_INVARIANTS":"Engineering model"}
REVIEWS = {"AUDITED_MATCH":"Match","AUDITED_NARROWER":"Narrower","NOT_AUDITED":"Statement unaudited"}


def require(test, label):
    if not test:
        raise ValueError(label)


def unique(pairs):
    obj = dict(pairs)
    require(len(pairs)==len(obj), "duplicate JSON key")
    return obj


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def encoded(data):
    # The original three exports have UTF-8 CRLF on disk, even on Unix checkouts.
    return (json.dumps(data,indent=2,ensure_ascii=False,allow_nan=False)+"\n").replace("\n","\r\n").encode()


def check_bytes(raw, item):
    require(len(raw)==item[0] and sha256(raw).hexdigest()==item[1], "pinned length or digest mismatch")
    return raw.decode("utf-8-sig")


def parse_url(url):
    m = re.fullmatch(r"https://github\.com/0thernes/([\w-]+)/blob/([0-9a-f]{40})/([A-Za-z0-9._/-]+)",url)
    require(m is not None and not ({"",".",".."} & set(m[3].split("/"))), "invalid source URL")
    return m.groups()


def download(url,item):
    raw_url = "https://raw.githubusercontent.com/0thernes/" + "/".join(parse_url(url))
    for attempt in range(3):
        try:
            with urlopen(raw_url,timeout=45) as response:
                require(response.geturl()==raw_url, "unexpected redirect")
                return check_bytes(response.read(item[0]+1),item)
        except OSError:
            if attempt==2:
                raise
            time.sleep(1+attempt)


def declaration(lines, name, cited):
    # Locate a declaration line, not a substring in e.g. a print command.
    # This is a lexical check and does not reconstruct a Lean namespace.
    token = r"(?:[\w.']+\.)?"+re.escape(name.split(".")[-1])+r"(?![\w'])"
    pattern = re.compile(r"^\s*(?:@\[[^\]]+\]\s*)*(?:(?:public|private|noncomputable|protected)\s+)*(theorem|def)\s+"+token)
    found = [(i+1,m[1]) for i in range(max(cited-4,0),min(cited+3,len(lines)))
             if (m:=pattern.search(lines[i]))]
    require(len(found)==1, f"ambiguous or missing declaration {name} near {cited}")
    return found[0]


def make_tables(files,obs):
    projects = obs["projects"]
    def link(n,path,rev=None):
        return BASE+n+"/blob/"+(rev or projects[n]["head"])+"/"+path
    def obj(n,path):
        return json.loads(files[link(n,path)])

    bridge = obj(ARCHIVE,"registry/SOLVED_AND_ATLAS_BRIDGE.json")
    relations = {x["archive_id"]:x["related_mega_atlas_ids"] for x in bridge["entries"]}
    repo_rows = obj(ARCHIVE,"registry/LIVE_ECOSYSTEM_MIRROR.json")["repositories"]
    by_repo = {x["slug"]:x for x in repo_rows}
    by_entry = {k:x["slug"] for x in repo_rows for k in x["archive_ids"]}
    require(len(by_repo)==64 and len(by_entry)==71 and set(by_repo)<=set(projects), "archive inventory")
    theory = files[link(ARCHIVE,"THEORY.md")].split("## Historical")[0]
    indexed = set(re.findall(r"^\| \[([^\]]+)\]\(",theory,re.M))
    require(indexed=={k for k,v in projects.items() if v["group"]=="Theory index"}, "theory roster")
    math = obj(MATH,"data/problems.json")["problems"]
    detail = {t["slug"]:t for t in obj(MATH,"data/dossier-status.json")}
    mlinks = {t["slug"]:t["matches"] for t in obj(MATH,"data/external/lefttosolve/crosswalk.json")["problems"]}
    mega_crosswalk = obj(MEGA,"data/external/lefttosolve/atlas_crosswalk.json")
    glinks = {t["atlas_id"]:t["lefttosolve"] for t in mega_crosswalk["matches"]}
    signals = {(x["atlas_id"],x["lts_id"]) for x in mega_crosswalk["external_solved_signals"]}
    raw_flags = {(k,v["id"]):v["relation"] for k,row in glinks.items() for v in row if v["solved"]}
    require(Counter(raw_flags.values())=={"related":5,"primary":27,"variant":30}, "solved flags")
    require({key for key,val in raw_flags.items() if val in ("primary","variant")}==signals and
            len(signals)==len(mega_crosswalk["external_solved_signals"])==57 and
            len({k for k,_ in signals})==36 and len({k for k,_ in raw_flags})==41, "reported signals")
    require(sum(any(x["relation"]=="primary" for x in row) for row in mlinks.values())==102,
            "math primary matches")
    mega = list(csv.DictReader(io.StringIO(files[link(MEGA,MEGA_STEM+".csv")])))
    rows = {}
    for i,line in enumerate(files[link(MEGA,MEGA_STEM+".md")].splitlines(),1):
        if line.startswith("- **"+chr(96)):
            key = line[5:].split(chr(96))[0]
            require(key not in rows, "ambiguous problem heading "+key)
            rows[key] = i
    matches = obs["topic_pairs"]
    require(set(matches)=={x["slug"] for x in math}, "topic inventory")
    rev = {x["id"]:[slug for slug,links in matches.items() if x["id"] in links] for x in mega}
    require(len(rev)==len(mega)==2006 and all(q in rev for links in matches.values() for q in links),
            "catalogue integrity")
    degrees = {k:set() for k in rev}
    catalog = []
    for x in math:
        slug=x["slug"]
        links=matches[slug]
        scope="Related topic, equivalence unchecked." if links else "No direct Mega match selected."
        catalog.append(dict(id=slug,rank=x["rank"],kind="Mathematics Atlas",repository=MATH,
            url=link(MATH,"problems/"+slug+"/README.md"),title=x["title"],summary=x["statement_plain"].strip(),
            status=x["status"],field=x["field"],scope=obs["scope_notes"].get(slug,scope),
            crosswalk=links,external_matches=len(mlinks[slug]),paper_entries=detail[slug]["papers"],
            people_entries=detail[slug]["mathematicians"],source_url=link(MATH,"data/problems.json"),
            attribution="Alexander Donahue, Unsolved Mathematics Atlas. Selected fields, added crosswalk and counts. Status from source.",license=LICENSE))
    for x in mega:
        k=x["id"]
        connected=[z.strip() for z in x["related_problem_ids"].split(",") if z.strip()]
        for v in connected:
            degrees[k].add(v)
            degrees[v].add(k)
        catalog.append(dict(id=k,kind="Mega-Atlas",repository=MEGA,url=link(MEGA,MEGA_STEM+".md")+"#L"+str(rows[k]),
            title=x["name"],summary=x["core_question"],status=x["status_2026"],field=x["superdomain"],pillar=x["macro_pillar"],
            scope="Owner proposal" if k.startswith("HCC-") else x["problem_type"],crosswalk=rev[k],
            external_matches=len(glinks.get(k,[])),related_ids=connected,
            archive_links=[j for j,keys in relations.items() if k in keys],source_url=link(MEGA,MEGA_STEM+".csv"),
            attribution="Alexander Stephen Donahue, Unsolved Problems Mega-Atlas. Selected fields, added crosswalk and counts. Status from source.",license=LICENSE))
    require(all(len(degrees[t["id"]])==int(t["graph_degree"]) for t in mega),"graph degree")
    unresolved = sorted(set(k for ids in relations.values() for k in ids)-set(rev))
    require(unresolved==["ANA-001","QIT-001"] and
            sum(bool(set(row)&set(unresolved)) for row in relations.values())==4, "historical unresolved IDs")
    require((bridge["grand_problems_retired"],bridge["mega_atlas_total_problems"])==(0,2000)
            and len(relations)==36 and {k for k,row in relations.items() if not row}==
            {"0TH-BUILD-002","0TH-BUILD-007"}, "historical bridge inventory")
    require(Counter(t["verdict"] for t in obj(MATH,"data/citation-verification-log.json")["records"])==
            {"verified":537,"mismatch":86,"not_found":23},"citation summary")
    mstats=obj(MATH,"data/external/lefttosolve/snapshot.json")["totals"]
    gstats=obj(MEGA,"data/external/lefttosolve/snapshot.json")
    require((mstats["mirrored_items"],mstats["programs"],gstats["fetched_total"],len(gstats["programs"]))==
            (62731,32,62748,32),"mirror summaries")
    portfolio=[]
    pointers=[]
    headers=[]
    lean = {k:txt.splitlines() for k,txt in files.items() if k.endswith(".lean")}
    for t in obj(ARCHIVE,"registry/RESULTS_LEDGER.json")["results"]:
        key="R"+str(t["n"])
        n=by_entry[t["archive_id"]]
        sha=t["audited_commit"]
        primary=BASE+n+"/tree/"+sha
        for i,w in enumerate(t["lean"]):
            file=link(n,w["file"],sha)
            target,role=declaration(lean[file],w["decl"],w["line"])
            url=file+"#L"+str(target)
            if not i:
                primary=url
            pointers.append(dict(id=key,declaration=w["decl"],cited_line=w["line"],token_line=target,url=url,
                                 sha256=sha256(files[file].encode()).hexdigest()))
            headers.append(role)
        portfolio.append(dict(id=key,title=t["title"],url=link(ARCHIVE,"RESULTS.md")+"#"+key.lower(),status=LABELS[t["kind"]],
            kind="Archive result",repository=n,summary=t["statement"],evidence=t["evidence"]+" (archive label)",
            scope=obs["result_notes"].get(key,t["limits"][0]),source_url=primary,archive_id=t["archive_id"],audit=t["audit"],
            statement_review=REVIEWS[t["audit"]["fidelity"]],audit_pin=sha,same_as_sampled_head=sha==projects[n]["head"],
            limitations=t["limits"],lean_pointers=len(t["lean"]),related_mega_ids=[j for j in relations.get(t["archive_id"],[]) if j in rev],
            attribution="Alexander Stephen Donahue, Results Ledger. Extracted statements and limits with added scope notes. Internal assessments.",license=LICENSE))
    for n,t in sorted(projects.items()):
        z=by_repo.get(n,{})
        ids=[p["id"] for p in portfolio if p["repository"]==n and p["kind"]=="Archive result"]
        portfolio.append(dict(id="repo/"+n,title=n,url=link(n,"README.md"),kind="Repository",repository=n,
            status=t["group"],summary=t["description"],scope=("Archived" if t["archived"] else "Public source")+" · "+str(len(ids))+" ledger records",
            source_url=BASE+n+"/tree/"+t["head"],evidence="README and public metadata",sampled_head=t["head"],head_commit_date=t["committed_at"],
            check_rollup_at_sample=t["rollup"],archive_ids=z.get("archive_ids",[]),archive_pin=z.get("pinned_commit"),ledger_ids=ids,
            attribution="0thernes public repositories. Editorial descriptions. Sources retain their licenses."))
    require(Counter(headers)=={"theorem":694,"def":17},"declaration roles")
    require(extract_tables(files[SEPARATION])==read(WITNESS)["tables"],"C25 numerical table extraction")
    q29 = files[RECORD].split("def q29HBPZ :",1)[1].split(":=",1)[1].split("]",1)[0]
    points = tuple(int(y)*29+int(z) for y,z in re.findall(r"\((\d+),\s*(\d+)\)",q29))
    require(points==C29, "C29 quotient data")
    return {"portfolio.json":portfolio,"catalog.json":catalog,"portfolio-check/pointers.json":pointers},headers


def rebuild(source_dir=None, output=None):
    manifest = read(HOME/"source-map.json")
    require(len(manifest)==202 and sum(v[0] for v in manifest.values())==21191140, "source inventory")
    obs = read(HOME/"observations.json")
    def load(url):
        name,rev,path = parse_url(url)
        require(name in obs["projects"],"unexpected repository")
        if source_dir:
            return check_bytes((source_dir/name/rev/path).read_bytes(),manifest[url])
        return download(url, manifest[url])
    with ThreadPoolExecutor(max_workers=5) as pool:
        raw = dict(zip(manifest,pool.map(load,manifest),strict=True))
    tables,headers = make_tables(raw,obs)
    require(headers==read(HOME/"declaration-roles.json"), "role list")
    for key,rows in tables.items():
        require(encoded(rows)==(ROOT/key).read_bytes(),"byte mismatch in "+key)
    if output:
        output.mkdir(exist_ok=False)
        for key,rows in tables.items():
            dest=output/key
            dest.parent.mkdir(exist_ok=True)
            dest.write_bytes(encoded(rows))
    print("PASS  Full byte reconstruction from 202 pinned files and the frozen editorial observations.")
    print("PASS  694 theorem and 17 definition references, C25 and C29 data and citation counts.")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--sources",action="store_true",help="Fetch pinned public sources into memory.")
    src.add_argument("--from-dir",type=Path,help="Read an existing directory of repo/commit/path files.")
    parser.add_argument("--output",type=Path,help="Create a new directory after verifying exact equality.")
    opts=parser.parse_args()
    rebuild(opts.from_dir,opts.output)
