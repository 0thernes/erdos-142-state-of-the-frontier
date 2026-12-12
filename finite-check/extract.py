"""Reconstruct the small data extract in this directory from the pinned public Atlas."""
from pathlib import Path
import ast, hashlib, json, re, sys, subprocess
from fractions import Fraction
A=Path(sys.argv[1]).resolve()
root=Path(__file__).resolve().parent
oid="58561c07aa30982ed1fe9545a3eb8e961358403e"
sources={}
def grab(path):
    if path.startswith("local/"): return None
    raw=subprocess.check_output(["git","-C",str(A),"show",oid+":"+path])
    sources[path]=hashlib.sha256(raw).hexdigest()
    return raw.decode("utf-8-sig")
def pick(path,pattern):
    return re.search(pattern,grab(path),re.S)[1]
def residues(n,r):
    return ''.join('1' if j in r else '0' for j in range(n))
def bits(n,b):
    return residues(n,[i for i in range(n) if (b>>i)&1])
def cantor(p):
    return residues(p*p,[i+p*j for i in range(p-1) for j in range(p-1)])
rows=[]
def add(k,d,e,f,word,src,bound):
    if Fraction(f)!=Fraction(word.count('1'),len(word)): raise ValueError((k,d,f,word))
    rows.append(dict(k=k,start=d,end=e,density=f,word=word,source=src,bound=bound))
def mask(path,name,n):
    return bits(n,int(pick(path,r'def '+name+r'\s*: Nat :=\s*([0-9A-Fa-fx]+)'),0))
src="neon4-dossier/lab/results/beta_exact_rust.jsonl"
beta={(r["k"],r["D"]):r["word"] for r in map(json.loads,grab(src).splitlines())}
for d,e,f in [(1,2,"2/3"),(3,3,"1/2"),(4,8,"4/9"),(9,9,"2/5"),(10,10,"4/11"),(11,11,"1/3"),(12,12,"56/177"),(13,18,"6/19"),(19,26,"8/27")]:
    add(3,d,e,f,beta[3,min(e,19)],src,"B052" if d==19 else "NE17")
for d,e,f,n in [(27,27,"2/7",28),(52,64,"14/65",65),(65,68,"14/69",69),(69,84,"1/5",85)]:
    path="lean/Cutoff%dPlateau.lean"%(19 if d==27 else d)
    add(3,d,e,f,residues(n,ast.literal_eval(pick(path,r'def residues : List Nat := (\[.*?\])'))),path,{27:"ASB10",52:"NW11B1",65:"NW14B1",69:"NW14B2"}[d])
path="lab/astra_prefix_crosscheck/README.md"
for d,e,f,n,ref in [(28,28,"8/29",29,"ASB11"),(29,36,"10/37",37,"ASB12"),(37,38,"10/39",39,"ASB13"),(39,51,"3/13",52,"ASB14")]:
    add(3,d,e,f,pick(path,r'`([01]{'+str(n)+r'})`'),path,ref)
path="neon4-dossier/tsotchke-bridge/results/beta4_D11_22_exact_cert.txt"
for d,e,f in [(1,1,"3/4"),(2,3,"2/3"),(4,4,"3/5"),(5,6,"4/7"),(7,10,"6/11")]:
    add(4,d,e,f,pick(path,r'D=\s*'+str(e)+r' \| [^\n]*?word=([01]+)'),path,"NE17")
path="neon4-dossier/tsotchke-bridge/k4_roth_escape_cert.cpp"
for d,e,f in [(11,11,'27/56'),(12,13,'33/70')]:
    add(4,d,e,f,pick(path,r'w'+str(d)+r' = "([01]+)"'),path,"NW6B2")
path="neon4-dossier/tsotchke-bridge/results/beta4_D11_24_ladder.csv"
for d,e,f in [(14,16,'8/17'),(17,21,'5/11')]:
    add(4,d,e,f,pick(path,r'\n'+str(d)+r',[^\n]*?,([01]{12,})'),path,"NW6B2")
for d,e,f,path,n,ref in [(22,22,'16/39','lab/cutoff22-lower/README.md',78,'AST422'),(23,26,'11/27','lab/cutoff23-26/README.md',27,'AST423B'),(27,34,'2/5','lean/Cutoff27Period35.lean',35,'NW11B2')]:
    add(4,d,e,f,pick(path,r'([01]{'+str(n)+r'})'),path,ref)
for k,d,e,f in [(5,1,4,'4/5'),(5,5,5,'2/3'),(5,6,6,'11/17'),(6,1,1,'5/6'),(6,2,4,'4/5')]:
    add(k,d,e,f,beta[k,d],src,'NW14B4' if k==6 else 'MCB03')
add(5,7,24,'16/25',cantor(5),'local/two digits','K5B7')
path='lean/K6RothEscape.lean'
for d,n,f in [(5,30,'11/15'),(6,7,'5/7')]:
    add(6,d,d,f,residues(n,ast.literal_eval(pick(path,r'def resK6D'+str(d)+r' : List Nat := (\[.*?\])'))),path,'NW14B4')
path='lean/HigherCutoffsFrontier.lean'
for d,n,f in [(7,123,'28/41'),(8,412,'277/412'),(9,112,'75/112'),(10,26,'17/26')]:
    add(6,d,d,f,mask(path,'mask'+str(n),n),path,'NW12B3')
path='lab/dflow17/README.md'
add(6,11,11,'58/89',pick(path,r'([01]{89})'),path,'DF17B1')
for k,d,e,f,ref in [(7,1,6,"6/7","AG22V2B1"),(8,1,1,"7/8","TL26B4"),(8,2,6,"6/7","TL26B4"),(9,1,2,"8/9","MS23B4"),(9,3,6,"6/7","MS23B4"),(10,1,1,"9/10","AG26B4"),(10,2,2,"8/9","AG26B4"),(10,5,6,"6/7","AG26B4")]:
    add(k,d,e,f,'1'*Fraction(f).numerator+'0','local/omit one residue',ref)
path='lean/CutoffK7ExactLadder.lean'
add(7,7,7,'37/49',mask(path,'mask49_k7',49),path,'AG22V2B1')
add(7,9,48,'36/49',cantor(7),'local/two digits','AG22V2B1')
path='lean/CompositeCutoffLaws.lean'
for k,d,f in [(7,8,'31/42'),(9,9,'50/63')]:
    val=pick(path,r'def witnessK'+str(k)+'D'+str(d)+r' : List Bool :=\s*\[(.*?)\]')
    add(k,d,d,f,''.join('1' if b=='true' else '0' for b in re.findall('true|false',val)),path,'CP20B3')
path='lean/FrontierV022Cert.lean'
add(8,7,7,'11/14',mask(path,'mask56_D7',56),path,'TL26B4')
path='lean/FrontierV023Cert.lean'
add(8,8,10,'43/56',mask(path,'mask56_k8_D10',56),path,'TL26B4 + MS23B4')
add(9,7,8,'22/27',mask(path,'mask27_k9_D78',27),path,'MS23B4')
path='lean/CutoffUniversalCompositeLaws.lean'
for d,n,f in [(3,23,'20/23'),(4,30,'13/15')]:
    add(10,d,d,f,bits(n,int(pick(path,r'witness'+str(n)+r'_cnt : countRange \(periodicSet '+str(n)+r' (\d+)\)'))),path,'AG26B4')
rows.sort(key=lambda r:(r['k'],r['start']))
sat=[]
for k,last in [(3,65),(4,44)]:
    path=f'neon4-dossier/lab/results/saturation_s{k}_1_{last}.jsonl'
    for r in map(json.loads,grab(path).splitlines()):
        sat.append([k,r['n'],r['s'+str(k)],r['witness']])
for r in json.loads(grab('lab/saturation4_certificates/intervals.json')):
    sat.append([4,r['n'],r['minimum'],r['witness']])
a43=json.loads(grab('lab/witness211/N212_K43_witness.json'))['A']
table=grab('lab/szekeres365-neighborhood/outsider_census.tsv')
for file in ['lab/h5_five/search.cpp','lab/h5_five/positive.cpp','lab/h5_five/cross.cpp','lab/h5_five/cross_control.cpp','lab/prime_thresholds/SecondCheck.py','lab/dflow17/README.md']:
    grab(file)
artifact=dict(repository='https://github.com/0thernes/erdos-142-atlas',commit=oid,
              sha256_git_blobs=sources,cutoffs=rows,saturation=sat,ergezer=a43,deletions=table)
(root/'evidence.json').write_bytes((json.dumps(artifact,ensure_ascii=False,indent=1)+'\n').encode())
