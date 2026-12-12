"""Independent checks for the December 12 finite comparison, edition 1.1.0.

The fast path uses standard-library integer bitsets and no network or compiler.
"""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import comb
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
PIN = "58561c07aa30982ed1fe9545a3eb8e961358403e"


def need(ok, label):
    if not ok:
        raise ValueError(label)


def packed_census(k, n):
    """One bit at index S for each subset mask S. Include the empty subset."""
    all_sets = (1 << (1 << n)) - 1
    occupied = []
    weights = [1]
    for i in range(n):
        # Pattern of 2^i zeros followed by 2^i ones, repeated up to 2^n.
        if i < 3:
            occupied.append(int.from_bytes(bytes([[170, 204, 240][i]]) *
                                            (1 << max(n - 3, 0)), 'little') & all_sets)
        else:
            span = 1 << (i - 3)
            occupied.append(int.from_bytes((bytes(span) + b'\xff'*span) *
                                            (1 << (n-i-1)), 'little'))
        weights = [x | (y << (1 << i)) for x, y in zip(weights + [0], [0] + weights)]
    need(sum(weights) == all_sets, 'weight partition')
    legal = all_sets
    for left in range(n):
        for right in range(left + k - 1, n, k - 1):
            step = (right-left)//(k-1)
            hits = occupied[left]
            for t in range(left+step, right+1, step):
                hits &= occupied[t]
            legal &= ~hits
    maximal = legal
    for i, table in enumerate(occupied):
        # A bit without i is extendible if S union {i} is legal.
        maximal &= table | ~(legal >> (1 << i))
    sizes = [(legal & row).bit_count() for row in weights]
    sat = [(maximal & row).bit_count() for row in weights]
    r = max(i for i, v in enumerate(sizes) if v)
    s = next(i for i, v in enumerate(sat) if v)
    need(sat[r] == sizes[r], 'every maximum is maximal')
    return [k, n, r, sizes[r], s, sat[s], sum(sizes), sum(sat)]


def short_tables(evidence):
    oeis = json.loads((HERE/'oeis.json').read_bytes())
    panel = {(k,n):s for k,n,s,_ in evidence['saturation']}
    expected = {(k,n) for k,last in ((3,65),(4,54)) for n in range(1,last+1)}
    need(set(panel) == expected and len(panel) == len(evidence['saturation']), 'saturation grid')
    table = []
    for k in range(3,7):
        source = oeis[k-3]
        need(len(source['through20']) == 20, 'reference dimensions')
        for n, target in enumerate(source['through20'], 1):
            row = packed_census(k,n)
            need(row[2] == target, 'OEIS mismatch')
            if k in (3,4):
                need(panel[k,n] == row[4], 'short saturation minimum')
            table.append(row)
    for n in (21,22,23):
        row = packed_census(5,n)
        need(row[2] == 16, 'p=5 threshold')
        table.append(row)
    need(table[-2][3] == 112, '22-site maximum count')
    return table


def incidence():
    """Enumerate planes in F5^3 by normalized nonzero normals, and lines by pairs."""
    points = list(product(range(5), repeat=3))
    directions = [d for d in points[1:] if next(t for t in d if t) == 1]
    planes = []
    for u,v,w in directions:
        group = [0]*5
        for i,(x,y,z) in enumerate(points):
            group[(u*x+v*y+w*z)%5] |= 1 << i
        need(all(m.bit_count()==25 for m in group) and sum(group)==(1<<125)-1,
             'parallel class')
        planes.extend(group)
    need(len(set(planes)) == 155, 'distinct planes')
    lines = set()
    for i,j in combinations(range(125),2):
        pair = (1<<i) | (1<<j)
        plane_set = [m for m in planes if m & pair == pair]
        need(len(plane_set)==6, 'pair multiplicity')
        line = plane_set[0]
        for plane in plane_set[1:]:
            line &= plane
        need(line.bit_count() == 5, 'line cardinality')
        lines.add(line)
    pencils = 0
    for line in lines:
        members = [m for m in planes if m & line == line]
        # Six planes through the line, every outside point exactly once.
        need(len(members)==6 and sum(m ^ line for m in members)==((1<<125)-1)^line,
             'pencil sum')
        for i in range(125):
            need(sum((m>>i)&1 for m in members) == (6 if (line>>i)&1 else 1),
                 'point multiplicity in pencil')
        pencils += 1
    need(pencils==775, 'line count')
    return dict(planes=len(planes), pencils=pencils, incidence_checks=pencils*125)


def orbit_counts():
    """Burnside check independent of the project searches' canonical pair selection."""
    plane = list(product(range(5),repeat=2))
    line_bits = [sum(1 << (5*x+(s*x+t)%5) for x in range(5)) for s,t in plane]
    line_bits += [31 << (5*x) for x in range(5)]
    # Each translation orbit of a 9-point blocker has members through zero.
    # Generate these and store every translate with its canonical index.
    translations = [[1 << (5*((x+u)%5)+(y+v)%5) for x,y in plane] for u,v in plane]
    representatives = []
    index = {}
    for pool in combinations([1 << i for i in range(1,25)],8):
        mask = 1 + sum(pool)
        if mask in index or not all(mask & edge for edge in line_bits):
            continue
        sites = [i for i in range(25) if mask >> i & 1]
        orbit = {sum(row[i] for i in sites) for row in translations}
        need(len(orbit)==25, 'short translation orbit')
        for m in orbit:
            index[m] = len(representatives)
        representatives.append(sites)
    need(len(representatives)==1135 and len(index)==28375, 'translated blockers')
    order = ordered = swapped = 0
    for a,b,c,d in product(range(5),repeat=4):
        if (a*d-b*c)%5 == 0:
            continue
        image = [1 << (5*((a*x+b*y)%5)+(c*x+d*y)%5) for x,y in plane]
        perm = [index[sum(image[j] for j in sites)] for sites in representatives]
        need(len(set(perm))==len(perm), 'orbit permutation')
        fixed = sum(i==j for i,j in enumerate(perm))
        ordered += fixed**2
        swapped += sum(i==perm[j] for i,j in enumerate(perm))
        order += 1
    need(order==480 and ordered==2759*order and ordered+swapped==1425*2*order,
         'Burnside counts')
    return dict(group_order=order, translation_classes=len(representatives),
                fixed_ordered_sum=ordered, fixed_with_swap_sum=swapped,
                ordered_pairs=ordered//order, unordered_pairs=(ordered+swapped)//(2*order))


def controls(evidence, records):
    """Bad data must fail meaningful predicates even without digest checking."""
    import copy
    from unittest.mock import patch
    passed = []

    def reject(label, action, expected=None):
        try:
            action()
        except ValueError as err:
            need(expected is None or expected in str(err), 'unexpected reason '+label)
            passed.append(label)
            return
        raise ValueError('accepted mutation '+label)

    def change(label, target, edit, checker, expected=None):
        mutated = copy.deepcopy(evidence)
        edit(mutated[target])
        with patch.object(records,'E',mutated):
            reject(label,checker,expected)

    change('duplicate Ergezer site','ergezer',lambda a:a.__setitem__(1,a[0]),records.gallery,'A43')
    change('midpoint violation','ergezer',lambda a:a.__setitem__(2,5),records.gallery,'midpoint')
    change('missing maximality','saturation',lambda s:s.__setitem__(1,[3,2,1,[1]]),
           records.gallery,'maximality')
    change('duplicate saturation length','saturation',lambda s:s.__setitem__(1,s[0]),
           lambda:short_tables(records.E),'saturation grid')
    change('wrong density','cutoffs',lambda rows:rows[0].update(density='1/3'),records.verify_cutoffs)
    change('wraparound failure','cutoffs',lambda rows:rows[2].update(word='110001001'),records.verify_cutoffs)
    change('missing last cutoff','cutoffs',lambda rows:rows[-1].update(end=5),
           records.verify_cutoffs,'incomplete panel')
    upper = records.read('upper.txt')
    source = records.read
    with patch.object(records,'read',lambda n:upper.replace(' 2 2 11\n',' 2 3 11\n',1)
                      if n=='upper.txt' else source(n)):
        reject('changed peak score',records.verify_cutoffs)
    return passed

def prime_cover(p):
    """Branch on all points of the first uncovered edge. Only disjoint edges prune."""
    n = p*(p-1)+3
    edges = [sum(1 << (i+j*d) for j in range(p))
             for d in range(1,p+1) for i in range(n-(p-1)*d)]
    nodes = 0

    def dfs(remaining, budget):
        nonlocal nodes
        nodes += 1
        if not remaining:
            return True
        used = packing = 0
        for edge in remaining:
            if not (edge & used):
                used |= edge
                packing += 1
                if packing > budget:
                    return False
        first = remaining[0]
        while first:
            point = first & -first
            first ^= point
            if dfs([e for e in remaining if e & point == 0],budget-1):
                return True
        return False

    need(not dfs(edges,p+1), 'transversal found')
    # An independent positive control for the same recursion on n-1.
    fail_nodes = nodes
    need(dfs([e for e in edges if e.bit_length() < n],p+1), 'missed transversal')
    return dict(p=p,n=n,threshold_nodes=fail_nodes,lower_nodes=nodes-fail_nodes)


def prime_logs(records):
    primary = records.read('SmallPrime.txt').splitlines()
    sat = records.read('primes.txt').splitlines()
    need(len(primary)==9 and len(sat)==8 and sat[-1]==primary[-1]=='PASS','prime logs')
    out = []
    for j,p in enumerate([5,7,11,13,17,19,23,29]):
        n = p*(p-1)+3
        edges = sum(n-d*(p-1) for d in range(1,p+1))
        nodes, = re.findall(r'([0-9]+) DFS nodes',primary[j])
        need(int(nodes)>0 and primary[j]==
             f'p={p}, n={n}, q={p+1}, {edges} edges, {comb(p+1,2)} surplus patterns, '
             f'{nodes} DFS nodes, no transversal. Witness at n-1 checked.', 'prime DFS')
        if p < 29:
            need(re.fullmatch(
                rf'p={p}, n={n}, {edges} APs, [1-9][0-9]* variables, [1-9][0-9]* clauses\. '
                r'Witness at n-1 checked\. UNSAT at n\.',sat[j]),'prime SAT')
        out.append(dict(p=p,n=n,edges=edges,nodes=int(nodes),sat_replayed=p<29))
    return dict(project_dfs=out, independent=[prime_cover(p) for p in [5,7]])


def geometry_logs(records, group):
    """Derive the case totals in the sweeps from the plane and Burnside counts."""
    planar = [list(map(int,row.split())) for row in records.read('planes.txt').splitlines()]
    nine,ten = planar[9][1],planar[10][1]
    ordered,unordered = group['ordered_pairs'],group['unordered_pairs']
    need(nine==25*group['translation_classes'] and ten==252600,'plane inputs')
    cases = [nine*ordered]*3+[ten*ordered]*2
    alternative = cases[:-1]+[ten*unordered]
    primary = records.read('search.txt').splitlines()
    cross = records.read('cross.txt').splitlines()
    positive = records.read('positive.txt').splitlines()
    need(primary[0]==positive[0]==f'sizes {nine} {ten} {nine//25} {ordered}','primary input')
    need(cross[0]==f'planar {nine} {ten} translation reps {nine//25} ordered {ordered} '
         f'unordered {unordered} covered {(nine//25)**2}', 'cross input')
    need(len(primary)==len(cross)==7 and len(positive)==4,'sweep dimensions')
    for i in range(5):
        need(primary[1+i].endswith(f' {ordered}/{ordered} checked {sum(cases[:i+1])} candidates 0')
             and cross[1+i].endswith(f' cases {alternative[i]} relaxed hits 0'),'search counts')
    # The two positive-control leaves give the very same translated example.
    planted = [list(map(int,line.split()[-5:])) for line in positive[1:3]]
    need(planted[0]==planted[1]==[(1<<25)-1-m for m in
         [32209826,16686040,32209826,12450520,4415744]],'planted blocker')
    checks = [list(map(int,pair)) for pair in re.findall(
        r'feasible (\d+) infeasible (\d+)', records.read('cross_control.txt'))]
    need(len(checks)==4 and all(sum(x)==32 for x in checks),'brute controls')
    return dict(primary_counts=cases, cross_counts=alternative, planted_leaves=len(planted),
                distinct_planted_witnesses=1, brute_controls=checks)


def seed_checks(records):
    """Invert the census. For each outsider generate all deletion sets enabling it."""
    from collections import defaultdict
    seed = sorted(sum(x*3**j for j,x in enumerate(digits)) for digits in product((0,1),repeat=6))
    short = [x for x in seed if x<14]
    blocked = {2*b-a for a,b in combinations(short,2)}-set(short)
    need(list(range(14,27))==sorted(v for v in blocked if v>=14)
         and (max(short),min(x for x in seed if x>13))==(13,27), 'ternary convention')
    raw = records.read('d7.tsv').splitlines()
    need(raw==records.E['deletions'].splitlines(),'project d7 rerun')
    expected = [list(map(int,row.split())) for row in raw[1:] if int(row.split()[0])<=4]
    enabled = defaultdict(list)
    # In [0,364], an outsider makes a triple with two surviving seed points
    # exactly when a pair on this list was missed by the deletion set.
    for x in sorted(set(range(365))-set(seed)):
        pairs = [(a,b) for a,b in combinations(seed,2) if x in (2*b-a, 2*a-b)
                 or 2*x==a+b]
        hits = set()

        def cover(todo, chosen):
            if not todo:
                pool = [v for v in seed if v not in chosen]
                for d in range(5-len(chosen)):
                    for ext in combinations(pool,d):
                        hits.add(tuple(sorted(chosen+ext)))
            elif len(chosen)<4:
                for y in todo[0]:
                    cover([pair for pair in todo if y not in pair],chosen+(y,))

        cover(pairs,())
        for deleted in hits:
            enabled[deleted].append(x)
    distribution = Counter()
    tested = 0
    for deleted,possible in enabled.items():
        d = len(deleted)
        distribution[d,len(possible)] += 1
        for outsiders in combinations(possible,d+1):
            support = sorted((set(seed)-set(deleted)) | set(outsiders))
            need(len(support)==65 and any(a+c==2*b for a,b,c in combinations(support,3)),
                 '65-site counterexample')
            tested += 1
    for d in range(5):
        distribution[d,0] = comb(64,d)-sum(m for (j,_),m in distribution.items() if j==d)
    recovered = [[d,c,m,m*comb(c,d+1),0] for (d,c),m in sorted(distribution.items())]
    need(recovered==expected and tested==136,'reverse census')
    return dict(zero_based_seed=short,blocked=[14,26],next_addable=27,
                reverse_through=4,reverse_choices=sum(distribution.values()),reverse_tests=tested,
                project_through=7,project_bins=len(raw)-1)


def extra_bounds(records):
    peak = {3:'11011000011011000000000000011011000011011',
            4:''.join('1' if i in {1,2,3,5,6,8,9,14,15,16,18,19,25,26,27,29,30,32,33,34}
                      else '0' for i in range(1,35)),
            7:'1111110'*5+'111111'}
    table = {}
    previous = set()
    for r in records.E['cutoffs']:
        k, first, p, q, _ = records.req(r)
        for d in range(first,r['end']+1):
            table[k,d] = Fraction(p,q)
            if records.selected(k,first):
                previous.add((k,d))
    blocks = [list(map(int,row.split())) for row in records.read('blocks.txt').splitlines()]
    need(sorted((k,d) for k,d,*_ in blocks)==
         [(3,52),(3,65),(3,69)]+[(4,d) for d in range(22,28)],'checkpoint grid')
    seven = list(map(int, records.read('seven.txt').split()))
    need(seven[:4]==[7,8,31,42] and len(seven)==8 and
         0<seven[4]<=seven[5] and seven[6]>0,'seven statistics')
    for k,d,p,q,first,stride,c,count,visits,leaves in blocks:
        need(first>=1 and stride>=1 and 0<count<visits and 0<leaves<=visits,'checkpoint metrics')
    ranges = []
    covered = set()
    for k,d,p,q,c in [[x[0],x[1],x[2],x[3],x[6]] for x in blocks]+[seven[:4]+seven[-1:]]:
        w = peak[k]
        need(Fraction(p,q)==table[k,d] and q*w.count('1')-p*len(w)==c, 'cap arithmetic')
        end = d
        while table.get((k,end+1))==table[k,d]:
            end += 1
        need(records.free(k,w,end),'cap witness')
        covered.update((k,j) for j in range(d,end+1))
        if table.get((k,d-1))!=table[k,d]:
            ranges.append(dict(k=k,D=[d,end],p=p,q=q,cap=c))
    need(len(previous)==179 and len(covered)==47 and not (previous & covered)
         and previous | covered == set(table) and len(ranges)==7,'upper coverage')
    ratios = [str(table[3,2*d]/table[3,d]) for d in range(1,43)]
    need(ratios[25:]==['189/260','49/65','203/260']+['259/325']*4+['259/345']*2+
         ['37/50']*2+['39/50']*2+['13/15']*4, 'tail ratios')
    totals = [sum(row[j] for row in blocks) for j in (7,8,9)]
    return dict(earlier_prefix=len(previous),new_checkpoint=len(covered)-1,new_seven=1,
                both_sides=len(table),extra_both_sides=len(table)-52,
                ranges=sorted(ranges,key=lambda x:(x['k'],x['D'][0])),
                peak_words_by_k=peak,checkpoints=totals[0],visits=totals[1],leaves=totals[2],
                seven_states=seven[4],seven_queue_pops=seven[5],seven_edges=seven[6],
                beta3_doubling_ratios_D1_to_42=ratios)


def evaluate(records):
    need(records.E['commit']==PIN,'source revision')
    pins = json.loads((HERE/'pins.json').read_bytes())
    need(len(pins)==11 and all(re.fullmatch('[0-9a-f]{64}',h) for h in pins.values()),'source pins')
    group = orbit_counts()
    table = short_tables(records.E)
    return dict(edition='1.1.0',date='2026-12-12',source=PIN,
                digests={name:sha256((HERE/name).read_bytes()).hexdigest() for name in
                         ('audit.py','independent.py','blocks.cpp','seven.cpp','replay_extra.py',
                          'pins.json','blocks.txt','seven.txt','SmallPrime.txt','d7.tsv')},
                cutoffs=extra_bounds(records),incidence=incidence(),burnside=group,
                sweeps=geometry_logs(records,group),prime=prime_logs(records),seed=seed_checks(records),
                truth_tables=dict(fields=['k','n','maximum','maximum_count','saturation_minimum',
                                  'minimum_count','all_legal','all_maximal'],rows=table,
                                  subsets=sum(1<<row[1] for row in table)),
                rejected_mutations=controls(records.E,records))
