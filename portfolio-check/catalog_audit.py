"""Verify the historical portfolio and catalogue, offline by default.

--sources additionally reconstructs the exported bytes from 202 public inputs.
--print reports recomputed metrics for comparison. Neither mode updates the receipt.
"""
from collections import Counter, deque
from hashlib import sha256
import json
import sys

from rebuild import (ARCHIVE, BASE, HOME, LICENSE, MATH, MEGA, ROOT, REVIEWS,
                     check_bytes, declaration, parse_url, read, rebuild, require, unique)


def index(items):
    out = {t["id"]:t for t in items}
    require(len(items)==len(out), "duplicate IDs")
    return out


def coverage(rows):
    # A manual crosswalk and a stored external match answer different questions.
    cells = (("neither","external_only"),("editorial_only","both"))
    return dict(overlap=Counter(cells[bool(r["crosswalk"])][bool(r["external_matches"])] for r in rows),
                editorial_degree=Counter(str(len(r["crosswalk"])) for r in rows),
                external_links=sum(r["external_matches"] for r in rows))


def topics(math,mega):
    forward = [(x["id"],k) for x in math.values() for k in x["crosswalk"]]
    backward = [(k,x["id"]) for x in mega.values() for k in x["crosswalk"]]
    require(len(forward)==len(set(forward)) and Counter(forward)==Counter(backward), "topic reciprocity")
    return set(forward)


def network(mega):
    graph = {k:set() for k in mega}
    arcs = set()
    for k,t in mega.items():
        for y in t["related_ids"]:
            require(y in graph and k!=y, "dangling edge or self-loop")
            require((k,y) not in arcs, "repeated directed edge")
            arcs.add((k,y))
            graph[k].add(y)
            graph[y].add(k)
    return graph, arcs


def connected_without(graph, removed):
    start = next(k for k in graph if k!=removed)
    seen = {removed,start}
    stack = [start]
    while stack:
        new = graph[stack.pop()]-seen
        seen.update(new)
        stack.extend(new)
    return len(seen)==len(graph)


def graph_stats(mega):
    graph,arcs = network(mega)
    reciprocal = sum((y,x) in arcs for x,y in arcs)//2
    edge_count = sum(map(len,graph.values()))//2
    require(edge_count==len(arcs)-reciprocal==6136, "undirected edges")
    require(all(connected_without(graph,k) for k in graph), "disconnecting vertex")
    start = "COMB-039"
    levels = {start:0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for y in graph[node]:
            if y not in levels:
                levels[y] = 1+levels[node]
                queue.append(y)
    require(len(levels)==len(graph), "disconnected graph")
    linked = [k for k,t in mega.items() if t["archive_links"]]
    nearest = min(levels[k] for k in linked)
    return dict(arcs=len(arcs), reciprocal_pairs=reciprocal, one_way=len(arcs)-2*reciprocal,
                edges=edge_count, connected_deletions=len(graph), start=start,
                neighbors=sorted(graph[start]), distances=Counter(map(str,levels.values())),
                bridge_nodes=len(linked), nearest_bridge_distance=nearest,
                nearest_bridge_ids=sorted(k for k in linked if levels[k]==nearest))


def check_pointer(ref,row,manifest):
    path,_,anchor = ref["url"].partition("#")
    name,rev,_ = parse_url(path)
    require((name,rev)==(row["repository"],row["audit_pin"]), "reference pin")
    require(anchor=="L"+str(ref["token_line"]) and min(ref["token_line"],ref["cited_line"])>0,
            "line reference")
    require(path in manifest and manifest[path][1]==ref["sha256"], "proof digest")
    return path


def check_roles(refs,roles,ledger,manifest):
    require(len(refs)==711 and Counter(t["id"] for t in refs)==
            Counter({k:t["lean_pointers"] for k,t in ledger.items()}), "reference counts")
    proofs = {check_pointer(r,ledger[r["id"]],manifest) for r in refs}
    require(proofs=={k for k in manifest if k.endswith(".lean")} and len(proofs)==189, "proof inventory")
    require(len({(t["url"],t["declaration"]) for t in refs})==709, "reference uniqueness")
    require(Counter(t["token_line"]-t["cited_line"] for t in refs)=={0:707,3:4}, "line changes")
    require(Counter(roles)=={"def":17,"theorem":694}, "declaration role counts")
    definitions = [r["id"] for r,role in zip(refs,roles,strict=True) if role=="def"]
    return dict(counts=Counter(roles), definitions_by_record=Counter(definitions),
                shifted=[r["declaration"] for r in refs if r["cited_line"]!=r["token_line"]])


def controls(ref,row,manifest):
    failures = []
    def reject(label,fn,*args):
        try:
            fn(*args)
        except ValueError as error:
            require(str(error)==label, "unexpected control failure "+str(error))
            failures.append(label)
        else:
            raise ValueError("control accepted: "+label)

    reject("duplicate IDs",index,[row,row])
    reject("duplicate JSON key",unique,[("x",1),("x",2)])
    reject("invalid source URL",parse_url,BASE+"x/blob/main/README.md")
    reject("pinned length or digest mismatch",check_bytes,b"y",[1,sha256(b"x").hexdigest()])
    reject("reference pin",check_pointer,ref,dict(row,audit_pin="0"*40),manifest)
    reject("proof digest",check_pointer,dict(ref,sha256="0"*64),row,manifest)
    reject("line reference",check_pointer,dict(ref,token_line=0),row,manifest)
    reject("topic reciprocity",topics,{"a":{"id":"a","crosswalk":["b"]}}, {})
    reject("dangling edge or self-loop",network,{"a":{"related_ids":["a"]}})
    reject("ambiguous or missing declaration sample near 2",declaration,
           ["-- theorem sample", "theorem sample_suffix : True", "#print sample"], "sample", 2)
    reject("ambiguous or missing declaration sample near 1",declaration,
           ["def sample := 1","theorem sample : True"], "sample", 1)
    require(declaration(["theorem sample : True"],"A.sample",1)==(1,"theorem"), "valid reference")
    require(not connected_without({"a":{"b"},"b":{"a","c"},"c":{"b"}}, "b"),
            "missed cut vertex in three-node path")
    return failures+["cut vertex in three-node path"]


def audit():
    portfolio = read(ROOT/"portfolio.json")
    catalog = read(ROOT/"catalog.json")
    refs = read(HOME/"pointers.json")
    roles = read(HOME/"declaration-roles.json")
    manifest = read(HOME/"source-map.json")
    obs = read(HOME/"observations.json")
    require(len(index(catalog))==2126 and len(index(portfolio))==216, "total record counts")
    math = index([t for t in catalog if t["kind"]=="Mathematics Atlas"])
    mega = index([t for t in catalog if t["kind"]=="Mega-Atlas"])
    ledger = index([t for t in portfolio if t["kind"]=="Archive result"])
    repos = {t["repository"]:t for t in portfolio if t["kind"]=="Repository"}
    require((len(math),len(mega),len(ledger),len(repos))==(120,2006,127,89), "types and totals")
    require(set(ledger)=={"R"+str(i) for i in range(1,128)}, "ledger sequence")
    require(len(manifest)==202 and all(parse_url(url)[0] in repos for url in manifest), "source inventory")
    require(set(repos)==set(obs["projects"]) and len(repos)==obs["public_repositories"]-obs["excluded_forks"],
            "sample inventory")
    for t in catalog+portfolio:
        require(all(t.get(k) for k in ("title","summary","kind","repository","status","url","attribution")),
                "missing essential fields")
        repo = t["repository"]
        if t["kind"]=="Repository":
            require(t["source_url"]==BASE+repo+"/tree/"+t["sampled_head"], "repository tree")
        else:
            require(t["license"]==LICENSE, "attribution license")
        owner = ARCHIVE if t["kind"]=="Archive result" else repo
        require(parse_url(t["url"].split("#")[0])[:2]==(owner,repos[owner]["sampled_head"]), "source link")
    require({t["rank"] for t in math.values()}==set(range(1,121)), "rank sequence")
    require(all(x["repository"]==MATH and x["crosswalk"]==obs["topic_pairs"][x["id"]]
                for x in math.values()), "math inventory")
    require(all(x["repository"]==MEGA for x in mega.values()), "Mega inventory")
    require(len({x["title"] for x in mega.values()})==2006, "unique Mega titles")
    require(sum(x["paper_entries"] for x in math.values())==2782, "paper entries")
    require(sum(x["people_entries"] for x in math.values())==1200, "people entries")
    pairs = topics(math,mega)
    require(len(pairs)==116 and ("erdos-szemeredi-asymptotic-bounds","COMB-039") in pairs, "topic links")
    require(sum(bool(x["crosswalk"]) for x in math.values())==114 and
            sum(bool(x["crosswalk"]) for x in mega.values())==111, "topic coverage")
    require(sum(bool(t["external_matches"]) for t in mega.values())==282 and
            sum(bool(t["external_matches"]) for t in math.values())==110, "external coverage")
    for n,t in repos.items():
        require(t["ledger_ids"]==[k for k,row in ledger.items() if row["repository"]==n], "repository result IDs")
        require(t["sampled_head"]==obs["projects"][n]["head"], "observed head")
    for k,t in ledger.items():
        repo = repos[t["repository"]]
        require(t["archive_id"] in repo["archive_ids"], "repository mapping")
        require(t["same_as_sampled_head"]==(t["audit_pin"]==repo["sampled_head"]), "pin classification")
        require(t["statement_review"]==REVIEWS[t["audit"]["fidelity"]], "review classification")
        require(set(t["related_mega_ids"])=={i for i,u in mega.items() if t["archive_id"] in u["archive_links"]},
                "archive bridge")
    require(Counter(t["statement_review"] for t in ledger.values())==
            {"Match":68,"Narrower":56,"Statement unaudited":3}, "statement audits")
    require(sum(t["same_as_sampled_head"] for t in ledger.values())==33, "head match")
    shortlist = [k for k,t in ledger.items() if t["audit"]["prior_work"]=="NONE_FOUND"
                 and t["statement_review"]=="Match" and t["status"]=="Proposed new result"]
    require(len(shortlist)==30, "review shortlist")
    files = ["catalog.json","portfolio.json"]+["portfolio-check/"+name+".json" for name in
            ("pointers","observations","source-map","declaration-roles","c25-witness")]
    return dict(sha256={n:sha256((ROOT/n).read_bytes()).hexdigest() for n in files},
                source_bytes=sum(v[0] for v in manifest.values()), ledger_categories=Counter(
                    t["status"] for t in ledger.values()), prior_work=Counter(t["audit"]["prior_work"]
                    for t in ledger.values()), review_ids=shortlist,
                same_pin_review_ids=[k for k in shortlist if ledger[k]["same_as_sampled_head"]],
                sampled_rollup=Counter(t["check_rollup_at_sample"] for t in repos.values()),
                topics=len(pairs), math=coverage(math.values()), mega=coverage(mega.values()),
                mega_pillars=Counter(t["pillar"] for t in mega.values()), graph=graph_stats(mega),
                bridge_ids=len({k for t in mega.values() for k in t["archive_links"]}),
                bridge_pairs=sum(len(t["archive_links"]) for t in mega.values()),
                ledger_rows_with_bridge=sum(bool(t["related_mega_ids"]) for t in ledger.values()),
                roles=check_roles(refs,roles,ledger,manifest),
                controls_rejected=controls(refs[0],ledger[refs[0]["id"]],manifest))


if __name__=="__main__":
    if sys.argv[1:] not in ([],["--sources"],["--print"]):
        raise SystemExit("Use no options, --print or --sources.")
    report = audit()
    if sys.argv[1:]==["--print"]:
        print(json.dumps(report,indent=2,ensure_ascii=False,sort_keys=True))
    else:
        require(report==read(HOME/"analysis.json"), "catalogue audit receipt mismatch")
        print("PASS  2,126 catalogue rows, 116 topic links, 6,136 undirected edges, all vertex deletions connected.")
        print("PASS  89 repositories, 127 results, 711 declaration pointers across 189 files and 12 controls.")
        if sys.argv[1:]==["--sources"]:
            rebuild()
