"""Audit the portfolio and topic exports. No network by default.
Use --sources to additionally compare three pinned primary datasets,
both stored crosswalk counts and all 189 proof files via public GitHub.
The verification does not execute any downloaded source or proof.
"""
from pathlib import Path
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen
import csv
import hashlib
import io
import json
import re
import sys
import time

home = Path(__file__).resolve().parent
root = home.parent
def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))
def require(test, message):
    if not test:
        raise ValueError(message)
def index(items):
    out = {t['id']: t for t in items}
    require(len(items) == len(out), 'duplicate IDs')
    return out

def reachable_after_removal(node):
    start = next(k for k in graph if k != node)
    seen = {node,start}
    stack = [start]
    while stack:
        new = graph[stack.pop()] - seen
        seen.update(new)
        stack.extend(new)
    return len(seen)==len(graph)

portfolio = read(root/'portfolio.json')
catalog = read(root/'catalog.json')
pointers = read(home/'pointers.json')
require(len(index(catalog))==2126 and len(index(portfolio))==216, 'source record counts')
math = index([t for t in catalog if t['kind']=='Mathematics Atlas'])
mega = index([t for t in catalog if t['kind']=='Mega-Atlas'])
ledger = index([t for t in portfolio if t['kind']=='Archive result'])
repos = {t['repository']:t for t in portfolio if t['kind']=='Repository'}
require((len(math),len(mega),len(ledger),len(repos))==(120,2006,127,89), 'types and totals')
require(set(ledger)=={'R'+str(i) for i in range(1,128)}, 'sequence')
require(all(t['title'] and t['summary'] and t['url'].startswith('https://github.com/0thernes/') for t in portfolio+catalog),'mandatory fields')
require(sum(x['paper_entries'] for x in math.values())==2782, 'paper entries')
require(sum(x['people_entries'] for x in math.values())==1200, 'people entries')
require(sum(bool(x['crosswalk']) for x in math.values())==114 and sum(bool(x['crosswalk']) for x in mega.values())==111,'coverage')
forward = {(x['id'],k) for x in math.values() for k in x['crosswalk']}
backward = {(k,x['id']) for x in mega.values() for k in x['crosswalk']}
require(forward==backward and len(forward)==116, 'reciprocal topic links')
require(('erdos-szemeredi-asymptotic-bounds','COMB-039') in forward,'topic 142')
graph = {k:set() for k in mega}
for k,t in mega.items():
    for y in t['related_ids']:
        require(y in mega and k!=y,'dangling edge or self-loop')
        graph[k].add(y)
        graph[y].add(k)
require(sum(map(len,graph.values()))==2*6136,'edge count')
require(all(reachable_after_removal(k) for k in graph),'disconnecting vertex')
require(sum(bool(t['external_matches']) for t in mega.values())==282, 'Mega external matches')
require(sum(bool(t['external_matches']) for t in math.values())==110, 'math external matches')
for k,t in ledger.items():
    repo = repos[t['repository']]
    require(k in repo['ledger_ids'] and t['archive_id'] in repo['archive_ids'],'repository mapping')
    require(t['same_as_sampled_head']==(t['audit_pin']==repo['sampled_head']),'pin classification')
require(Counter(t['statement_review'] for t in ledger.values())=={'Match':68,'Narrower':56,'Statement unaudited':3}, 'statement audits')
require(sum(t['same_as_sampled_head'] for t in ledger.values())==33, 'head match')
require(sum(t['audit']['prior_work']=='NONE_FOUND' and t['statement_review']=='Match' and t['status']=='Proposed new result' for t in ledger.values())==30,'shortlist')
require(len(pointers)==711 and Counter(t['id'] for t in pointers)==Counter({k:t['lean_pointers'] for k,t in ledger.items()}),'reference counts')
proofs = defaultdict(list)
for x in pointers:
    file = x['url'].split('#')[0]
    row=ledger[x['id']]
    require(file.startswith('https://github.com/0thernes/'+row['repository']+'/blob/'+row['audit_pin']+'/'),'reference pin')
    proofs[file].append(x)
require(len(proofs)==189 and len({(t['url'],t['declaration']) for t in pointers})==709,'reference uniqueness')
require(Counter(t['token_line']-t['cited_line'] for t in pointers)=={0:707,3:4},'line changes')
print('PASS  2,126 catalogue rows, 116 topic links, 6,136 undirected edges, all vertex deletions connected.')
print('PASS  89 repositories, 127 results, 711 declaration pointers across 189 files.')

def get(url):
    match=re.fullmatch(r'https://github[.]com/0thernes/([a-zA-Z0-9._-]+)/blob/([0-9a-f]{40})/([a-zA-Z0-9._/-]+)',url)
    require(match is not None and '..' not in url,'unexpected URL')
    raw='https://raw.githubusercontent.com/0thernes/'+'/'.join(match.groups())
    for attempt in range(3):
        try:
            with urlopen(raw,timeout=45) as response:
                return response.read()
        except OSError:
            if attempt==2:raise
            time.sleep(attempt+1)

def source_file(name,path):
    return get('https://github.com/0thernes/'+name+'/blob/'+repos[name]['sampled_head']+'/'+path)

def check_file(url):
    raw=get(url)
    digest=hashlib.sha256(raw).hexdigest()
    lines=raw.decode('utf-8-sig').splitlines()
    for ref in proofs[url]:
        require(ref['sha256']==digest,'digest '+url)
        require(ref['declaration'].split('.')[-1] in lines[ref['token_line']-1],'reference '+url)

if sys.argv[1:]==['--sources']:
    arc='0thernes-research-archive'
    mathname='unsolved-mathematics'
    meganame='unsolved-problems-mega-atlas'
    entries=json.loads(source_file(arc,'registry/RESULTS_LEDGER.json'))['results']
    cited=[]
    require(len(entries)==len(ledger),'result count')
    for t in entries:
        key='R'+str(t['n'])
        item=ledger[key]
        require(t['title']==item['title'] and t['statement']==item['summary'] and t['limits']==item['limitations'] and t['audit']==item['audit'] and t['audited_commit']==item['audit_pin'],key)
        for w in t['lean']:
            cited.append((key,w['decl'],w['file'],w['line']))
    require(Counter(cited)==Counter((p['id'],p['declaration'],p['url'].split('/blob/')[1].split('/',1)[1].split('#')[0],p['cited_line']) for p in pointers),'ledger pointers')
    mathitems=json.loads(source_file(mathname,'data/problems.json'))['problems']
    require(len(mathitems)==len(math),'math count')
    for t in mathitems:
        item=math[t['slug']]
        require((item['title'],item['status'],item['summary'],item['rank'])==(t['title'],t['status'],t['statement_plain'].strip(),t['rank']),item['id'])
    megaitems=list(csv.DictReader(io.StringIO(source_file(meganame,'outputs/MegaAtlas_Unsolved_Problems_V2.csv').decode('utf-8-sig'))))
    require(len(megaitems)==len(mega),'mega count')
    for t in megaitems:
        item=mega[t['id']]
        require((item['title'],item['status'],item['summary'])==(t['name'],t['status_2026'],t['core_question']),item['id'])
        require(item['related_ids']==[z.strip() for z in t['related_problem_ids'].split(',') if z.strip()] and len(graph[t['id']])==int(t['graph_degree']),t['id'])
    mc=json.loads(source_file(mathname,'data/external/lefttosolve/crosswalk.json'))
    gc=json.loads(source_file(meganame,'data/external/lefttosolve/atlas_crosswalk.json'))
    require({x['slug']:len(x['matches']) for x in mc['problems']}=={k:t['external_matches'] for k,t in math.items()},'math external counts')
    require({x['atlas_id']:len(x['lefttosolve']) for x in gc['matches']}=={k:t['external_matches'] for k,t in mega.items() if t['external_matches']},'Mega external counts')
    print('PASS  Result statements, limits and anchors, both catalogues and both external count crosswalks agree with pinned sources.',flush=True)
    with ThreadPoolExecutor(max_workers=5) as pool:
        list(pool.map(check_file,proofs))
    print('PASS  All 189 pinned file digests and 711 target-line tokens.')
elif sys.argv[1:]:
    raise SystemExit('Use no options or --sources.')
