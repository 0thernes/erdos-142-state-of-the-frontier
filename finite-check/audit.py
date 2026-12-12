"""Finite scope audit. Python 3.10+, standard library. See README.md for optional passes."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
from math import comb, lcm
from pathlib import Path
import csv, json, os, re, subprocess, sys, tempfile

here=Path(__file__).resolve().parent
E=json.loads((here/'evidence.json').read_bytes())
def check(ok,reason):
    if not ok: raise ValueError(reason)
def read(name): return (here/name).read_text(encoding='utf-8-sig')
def digest(blob): return sha256(blob).hexdigest()
def serialize(data): return (json.dumps(data,indent=2,ensure_ascii=False)+'\n').encode()
def compare(name,data):
    check((here/name).read_bytes()==serialize(data),name+' has changed')
def refresh():
    import requests
    out=[]
    for i in range(3002,3006):
        url=f'https://oeis.org/A{i:06d}/b{i:06d}.txt'
        response=requests.get(url,timeout=30); response.raise_for_status(); raw=response.content
        pairs=[list(map(int,s.split())) for s in raw.decode().splitlines() if re.fullmatch(r'\s*\d+\s+\d+\s*',s)]
        out.append(dict(url=url,sha256=digest(raw),last=pairs[-1],rows=len(pairs),through20=[x for n,x in pairs if 1<=n<=20]))
    return out
def ap(k,n):
    for d in range(1,1+(n-1)//(k-1)):
        for a in range(1,n-(k-1)*d+1):
            yield tuple(a+j*d for j in range(k))
def free(k,word,D):
    for d in range(1,D+1):
        for j in range(len(word)-(k-1)*d):
            if all(word[j+i*d]=='1' for i in range(k)): return False
    return True
def cyclic(k,w,d):
    return sum(all(w[(j+i*d)%len(w)]=='1' for i in range(k)) for j in range(len(w)))
def selected(k,d):
    return not ((k==3 and d>=52) or (k==4 and d>=22) or (k==7 and d==8))
def req(r):
    f=Fraction(r['density'])
    return [r['k'],r['start'],f.numerator,f.denominator,len(r['word'])]
def compile_run(source,temp,stdin=""):
    exe=str(Path(temp)/('audit.exe' if os.name=='nt' else 'audit'))
    cmd=[os.environ.get('CXX','g++'),'-std=c++17','-O3','-Wall','-Wextra',str(source),'-o',exe]
    if os.name=='nt': cmd+=['-static']
    if source.stem in ['positive','search','cross_control','cross']: cmd+=['-march=native']
    subprocess.run(cmd,check=True,env={**os.environ,'TMP':temp,'TEMP':temp,'TMPDIR':temp})
    return subprocess.check_output([exe],text=True,input=stdin).splitlines()
def rebuild():
    cases=''.join(' '.join(map(str,req(r)))+'\n' for r in E['cutoffs'] if selected(r['k'],r['start']))
    with tempfile.TemporaryDirectory(dir=here) as td:
        for source,name,args in [('prefix.cpp','upper.txt',cases),('planes.cpp','planes.txt','')]:
            check(compile_run(here/source,td,args)==read(name).splitlines(),name)
            print(name,'reproduced',flush=True)
def rerun(repo):
    with tempfile.TemporaryDirectory(dir=here) as td:
        for target in ['positive','cross_control','search','cross','SecondCheck']:
            path='lab/'+('prime_thresholds/SecondCheck.py' if target=='SecondCheck' else f'h5_five/{target}.cpp')
            src=Path(td)/Path(path).name
            raw=subprocess.check_output(['git','-C',repo,'show',E['commit']+':'+path])
            check(digest(raw)==E['sha256_git_blobs'][path],path)
            src.write_bytes(raw)
        for name in ['primes','positive','cross_control','search','cross']:
            out=(subprocess.check_output([sys.executable,'-B',str(Path(td)/'SecondCheck.py')],text=True).splitlines()
                 if name=='primes' else compile_run(Path(td)/(name+'.cpp'),td))
            check([s for s in out if not s.startswith('step ')]==read(name+'.txt').splitlines(),name)
            print(name,'reproduced',flush=True)
def verify_cutoffs():
    limits=[84,34,24,11,48,10,9,6]
    rz=[17,8,5,5,5,4,4,4]
    # Transcription of the printed fractions in RZ (2009, page 2), reduced.
    published=['2/3 2/3 1/2 4/9 4/9 4/9 4/9 4/9 2/5 4/11 1/3 56/177 6/19 6/19 6/19 6/19 6/19',
               '3/4 2/3 2/3 3/5 4/7 4/7 6/11 6/11','4/5 4/5 4/5 4/5 2/3',
               '5/6 4/5 4/5 4/5 11/15','6/7 6/7 6/7 6/7 6/7','7/8 6/7 6/7 6/7',
               '8/9 8/9 6/7 6/7','9/10 8/9 20/23 13/15']
    cases=set(); checked=set(); tests=0; details=[]; nodes=0
    transcript=iter(read('upper.txt').splitlines())
    for r in E['cutoffs']:
        k,d,p,q,n=req(r)
        w=r['word']; end=r['end']
        check(set(w)==set('01') and p*n==q*w.count('1'),r)
        check(all(cyclic(k,w,j)==0 for j in range(1,end+1)),r)
        tests+=n*end
        first=next(j for j in range(end+1,n+1) if cyclic(k,w,j))
        row=dict(k=k,D=[d,end],value=f'{p}/{q}',period=n,first_violation=first)
        for j in range(d,end+1):
            check((k,j) not in cases,'duplicate cell')
            cases.add((k,j))
            if j<=rz[k-3]: check(Fraction(p,q)==Fraction(published[k-3].split()[j-1]),r)
        if selected(k,d):
            seq=next(transcript).split()
            check(len(seq)==11 and list(map(int,seq[:5]))==req(r),r)
            visits,loops,hits,depth,C=map(int,seq[5:10]); peak=seq[-1]
            check(0<visits<=500000000 and 0<depth<4096 and 0<=loops+hits<visits,seq)
            check(set(peak)<=set('01') and free(k,peak,d) and q*peak.count('1')-p*len(peak)==C,seq)
            row.update(upper_at=d,nodes=visits,max_surplus=C,peak_length=len(peak))
            checked.update((k,j) for j in range(d,end+1))
            nodes+=visits
        details.append(row)
    check(next(transcript,None) is None,'trailing transcript')
    check(cases=={(k,d) for k,m in enumerate(limits,3) for d in range(1,m+1)},'incomplete panel')
    check([len(x.split()) for x in published]==rz,'RZ table')
    return dict(rz=sum(rz),cells=len(cases),extra=len(cases)-sum(rz),both_sides=len(checked),
                extra_both_sides=len(checked)-sum(rz),periodic_tests=tests,upper_nodes=nodes,rows=details)
def plane():
    tab=[list(map(int,line.split())) for line in read('planes.txt').splitlines()]
    check(len(tab)==16 and [r[0] for r in tab]==list(range(16)),'planes')
    check(all(0<=x[2]<=x[1]<=comb(25,x[0]) for x in tab),'counts')
    check(all(t[1]==0 for t in tab[:9]) and all(t[2]>0 for t in tab[9:]),'minimum')
    profiles=[x for x in combinations_with_replacement(range(9,19),5) if sum(x)==54]
    bound=min(sum(tab[s][3] for s in x) for x in profiles if x[-1]<=15)
    check(bound==5 and len(profiles)==23,'class lower')
    # Recompute all lines by ordered distinct pairs, then check both affine witnesses.
    points=list(product(range(5),repeat=3))
    subtract=lambda a,b:tuple((i-j)%5 for i,j in zip(a,b))
    lines={frozenset(tuple((x+t*y)%5 for x,y in zip(a,d)) for t in range(5))
           for a in points for d in points[1:]}
    check(len(lines)==775 and all(len(r)==5 for r in lines),'geometry')
    chart=lambda x,y,z:(x,y,(z-3*x*y)%5)
    check(len({chart(*p) for p in points})==125,'bijection')
    tested=0
    for a in points:
        for u,v,w in points[1:]:
            b=a; path=[]
            for t in range(5):
                path.append(chart(*b))
                x,y,z=b
                b=((x+u)%5,(y+v)%5,(z+w+x*v)%5)
            check(frozenset(path) in lines and len({subtract(j,i) for i,j in zip(path,path[1:])})==1,'chart')
            tested+=1
    hist={}
    for n,masks in [(42,[106197,112071,16985808,131076,1215250]),(70,[4415744,32209826,16686040,12450520,32209826])]:
        pts={(x,y,z) for x,y,z in points if (masks[z]>>(x+5*y))&1}
        h=Counter(len(e&pts) for e in lines)
        check(len(pts)==n and max(h)==(3 if n==42 else 4),'cap')
        hist[str(n)]=[[i,h[i]] for i in sorted(h)]
    return dict(chart_progressions=tested,lines=len(lines),occupancy=hist,plane_minima=[x[3] for x in tab[9:]],class_minimum=bound,profiles=[x for x in profiles if x[-1]>15])
def gallery():
    A=E['ergezer']
    check(len(set(A))==len(A)==43 and min(A)==3 and max(A)==211,'A43')
    check(all(x+z!=2*y for x,y,z in combinations(sorted(A),3)),'midpoint')
    check(all(not set(e)<=set(A) for e in ap(3,211)),'AP')
    counts=Counter()
    for k,n,s,L in E['saturation']:
        P=set(L)
        check(len(L)==len(P)==s and P<=set(range(1,n+1)),'size')
        missing=[set(e)-P for e in ap(k,n)]
        check(all(missing) and P.union(*(m for m in missing if len(m)==1))==set(range(1,n+1)),'maximality')
        counts[k]+=1
    check(counts==Counter({3:65,4:54}),'witness panel')
    T={1+sum(x*3**i for i,x in enumerate(d)) for d in product((0,1),repeat=6)}
    check(max(T)==365 and len(T)==64 and all(x+z!=2*y for x,y,z in combinations(sorted(T),3)),'ternary')
    bydel=Counter(); candidates=0; surviving=0
    for fields in list(csv.reader(E['deletions'].splitlines(),delimiter='\t'))[1:]:
        d,c,m,t,s=map(int,fields)
        check(t==m*comb(c,d+1) and s==0,'histogram')
        bydel[d]+=m; candidates+=t; surviving+=m if t else 0
    check(bydel==Counter({d:comb(64,d) for d in range(8)}),'deletions')
    return dict(ergezer_triples=comb(43,3),ergezer_steps=sum(1 for e in ap(3,211)),saturation_witnesses=dict(counts),
                ternary_histogram_only=dict(deletion_sets=sum(bydel.values()),viable_deletions=surviving,full_candidates=candidates))
def prime():
    # Independent checks of the constructive lower side, finite LCM loop and two exceptions.
    pairs=[]; total=0; checks=0
    for p in [29,31,37,41,43,47,53,59,61,67,71]:
        ell=(p-1)//3
        for j in range(1,p-ell+1):
            total+=1
            b=ell+j-1; e=max(b,(p+j)//2-1)
            check(lcm(*range(1,b+1))>=j*p*p,'first lcm')
            if lcm(*range(1,e+1))<j*j*p**3:
                pairs.append([p,j,e])
                nums=[5,7,8,9,11,13]
                check(e>=max(nums) and all(lcm(x,y)==x*y>=p for x,y in combinations(nums,2)) and 5*7*8>=j*p,'exceptions')
    check([x[:2] for x in pairs]==[[29,4],[29,6]],pairs)
    for p in [5,7,11,13,17,19,23,29]:
        n=p*(p-1)+2; H=set(range(1,n+1,p))|{2}
        check(len(H)==p+1 and n-len(H)==(p-1)**2,p)
        for e in ap(p,n):
            check(not H.isdisjoint(e),'cover')
            checks+=1
    return dict(cover_edges=checks,lcm_pairs=total,exceptional_lcm_cases=pairs)
def transcripts():
    check(read('positive.txt').splitlines()[-1]=='positive control: 2 surviving leaves','positive')
    check(read('search.txt').splitlines()[-1]=='complete 1628706675 0','primary')
    check(read('cross.txt').splitlines()[-1]=='full task -1 relaxed hits 0','second')
    check(sum(map(int,re.findall(r'cases (\d+) relaxed hits 0',read('cross.txt'))))==1291738275,'counts')
    check(sum(int(i)+int(j) for i,j in re.findall(r'feasible (\d+) infeasible (\d+)',read('cross_control.txt')))==128,'controls')
    check(read('primes.txt').count('UNSAT at n.')==7 and read('primes.txt').splitlines()[-1]=='PASS','primes')
    return {n:digest((here/n).read_bytes()) for n in ['planes.txt','upper.txt','positive.txt','cross_control.txt','search.txt','cross.txt','primes.txt','evidence.json','oeis.json','prefix.cpp','planes.cpp','extract.py']}
if __name__=='__main__':
    if '--live' in sys.argv: compare('oeis.json',refresh())
    if '--build' in sys.argv: rebuild()
    if '--repo' in sys.argv: rerun(str(Path(sys.argv[sys.argv.index('--repo')+1]).resolve()))
    data=dict(cutoffs=verify_cutoffs(),planes=plane(),witnesses=gallery(),prime=prime(),digests=transcripts())
    import independent
    supplemental = independent.evaluate(sys.modules[__name__])
    if '--record' in sys.argv:
        (here/'receipt.json').write_bytes(serialize(data))
        (here/'supplement.json').write_bytes(serialize(supplemental))
    else:
        compare('receipt.json',data)
        compare('supplement.json',supplemental)
    print('PASS original receipt', {k:v for k,v in data['cutoffs'].items() if k!='rows'}, data['witnesses'])
    revised = supplemental['cutoffs']
    print('PASS 1.1.0 combined upper and lower coverage', revised['both_sides'],
          'additional cells vs printed baseline',revised['extra_both_sides'],
          'truth tables',len(supplemental['truth_tables']['rows']),
          'rejected mutations',len(supplemental['rejected_mutations']))
