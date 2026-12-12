"""Independent, finite checks for Portfolio.md. Standard Python >=3.10, no downloads.
R5 uses the local numerical input c25-witness.json and the q29 representatives below.
Run python verify.py to print the receipt, or python verify.py --check to compare.
"""
import json
import sys
from collections import Counter
from decimal import Decimal, localcontext
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path

from cycle25 import ALPHABET, cycle25, next_stage, separate
from pentagon import exhaustive


def require(condition, message):
    if not condition:
        raise ValueError(message)


# Numerical witness from Alexander Stephen Donahue (0thernes), q29HBPZ at
# https://github.com/0thernes/zero-error-torus-frontier/blob/af343aaa1701637e23733ac0abd7a8f9b2e22b60/lean/ZeroErrorFrontier/WorldRecords.lean#L474
# One integer 29*y+z per quotient point. Expand and test actual vertices directly.
C29 = (0, 21, 25, 46, 71, 92, 96, 117, 137, 141, 162, 187, 208, 212, 233, 254, 258, 279, 304, 325, 329, 350, 371, 375, 396, 421, 445, 466, 470, 487, 491, 512, 537, 562, 583, 587, 604, 608, 629, 653, 678, 699, 703, 720, 724, 745, 770, 795, 816, 820)


def cycle29(points=C29):
    require(len(points)==50 and all(0<=v<29**2 for v in points), "C29 quotient range")
    code = {(u,v,(2*v+y)%29,(2*u+z)%29)
            for y,z in map(lambda p:divmod(p,29),points)
            for u,v in product(range(29),repeat=2)}
    require(len(code)==42050,'cardinality')
    shifts = [a for a in product((-1,0,1),repeat=4) if any(a)]
    for u,v,w,x in code:
        for a,b,c,d in shifts:
            require(((u+a)%29,(v+b)%29,(w+c)%29,(x+d)%29) not in code, 'adjacent words')
    # Independent check in the quotient. A confusable pair would imply
    # |delta y| and |delta z| <= 3 mod 29. Within a coset, a step of 1 in
    # u or v forces a step of 2 in the last two coordinates.
    def distance(a,b):
        return min((a-b)%29,(b-a)%29)
    minimum = min(max(distance(a,b) for a,b in zip(divmod(p,29),divmod(q,29)))
                  for p,q in combinations(points,2))
    require(minimum==4, "C29 quotient minimum")
    floor = 14319949949077991
    scaled = len(code)*10**60
    require(floor**4 <= scaled < (floor+1)**4, 'decimal floor')
    return dict(size=len(code), quotient_pair_checks=1225, quotient_minimum=minimum,
                directed_neighbors_checked=len(shifts)*len(code),
                capacity_lower_bound='14.319949949077991',gain_over_CGR_2003=len(code)-42017)


def pentagon():
    """Enumerate s(x,y)=(m(x,y),t(x,y)), using the first coordinate as a filter."""
    X = range(3)
    triples = list(product(X, repeat=3))
    ops = list(product(X, repeat=9))
    groups = [m for m in ops if all(m[3*m[3*x+y]+z] == m[3*x+m[3*y+z]] for x,y,z in triples)]
    good = set()
    for m in groups:
        patterns = [(3*x+y,3*m[3*x+y]+z,3*x+m[3*y+z],3*y+z) for x,y,z in triples]
        for t in ops:
            for i,j,k,h in patterns:
                r = 3*t[i]+t[j]
                if m[r] != t[k] or t[r] != t[h]:
                    break
            else:
                good.add(tuple(zip(m,t)))

    # Check the composition on X^3 directly, independently of the coordinate test above.
    def apply(s, i, j, point, n=3):
        a = list(point)
        a[i], a[j] = s[n*a[i]+a[j]]
        return tuple(a)

    def relabel(s, p):
        out = [None]*9
        for i,(x,y) in enumerate(s):
            out[3*p[i//3]+p[i%3]] = p[x], p[y]
        return tuple(out)

    def check_order_two(s):
        for a in product(range(2), repeat=3):
            left = apply(s,1,2,apply(s,0,2,apply(s,0,1,a,2),2),2)
            right = apply(s,0,1,apply(s,1,2,a,2),2)
            if left != right:
                return False
        return True

    small = {s for s in product(product(range(2), repeat=2), repeat=4) if check_order_two(s)}
    small2, visits2 = exhaustive(2)
    require(small2==small, "order two exhaustive cross-check")
    direct, visits3 = exhaustive(3)
    require(direct==good, "pentagon solution set disagreement")
    digest = sha256(bytes(i for table in sorted(direct) for pair in table for i in pair)).hexdigest()

    perms = list(permutations(X))
    fixed = Counter()
    reps = {}
    for s in good:
        for a in triples:
            left = apply(s,1,2,apply(s,0,2,apply(s,0,1,a)))
            right = apply(s,0,1,apply(s,1,2,a))
            require(left == right, 'direct composition')
        orbit = set()
        for p in perms:
            new = relabel(s,p)
            require(new in good, 'relabel closure')
            orbit.add(new)
            fixed[''.join(map(str,p))] += int(new == s)
        reps[min(orbit)] = len(orbit)
    require(sum(reps.values()) == len(good), 'orbit decomposition')
    require(sum(fixed.values()) == len(perms)*len(reps), 'Burnside identity')
    return dict(order_two_labeled=len(small), order_two_search_visits=visits2,
                order_three_search_visits=visits3, labeled_sha256=digest, map_space=len(ops)**2, associative_first_coordinates=len(groups),
                pairs_after_filter=len(groups)*len(ops), labeled=len(good), orbits=len(reps),
                orbit_sizes=Counter(map(str,reps.values())), fixed_by_permutation=fixed,
                bijective_orbits=sum(len(set(s)) == 9 for s in reps))


def anticommutes(a,b):
    return sum(x!=y and x!='I' and y!='I' for x,y in zip(a,b)) % 2


def pauli_sign(line):
    """Evaluate a Pauli product as i^phase times a tensor word."""
    phase = 0
    for col in zip(*line):
        acc = 'I'
        for x in col:
            if 'I' in (acc,x):
                acc = x if acc == 'I' else acc
            elif acc == x:
                acc = 'I'
            else:
                phase += 1 if acc+x in ('XY','YZ','ZX') else -1
                acc, = set('XYZ') - {acc,x}
        require(acc == 'I', 'nonidentity line')
    require(phase % 2 == 0, 'non-real sign')
    return -1 if phase % 4 else 1


def basis_sign(line):
    """Act directly on each basis vector, counting powers of i modulo four."""
    signs = set()
    for initial in product((0,1),repeat=len(line[0])):
        bits = list(initial)
        phase = 0
        for op in reversed(line):
            for j,letter in enumerate(op):
                if letter=="Y":
                    phase += 1 if bits[j]==0 else -1
                elif letter=="Z":
                    phase += 2*bits[j]
                if letter in "XY":
                    bits[j] ^= 1
        require(tuple(bits)==initial and phase%2==0, "basis image")
        signs.add(1 if phase%4==0 else -1)
    require(len(signs)==1, "basis-dependent sign")
    return signs.pop()


def contextuality():
    # Label K6 edges using two triples of vertices A and B.
    V = range(6)
    X = 'XYZ'
    labels = {}
    for i,j in combinations(V,2):
        if j < 3:
            labels[i,j] = X[3-i-j]+'I'
        elif i >= 3:
            labels[i,j] = 'I'+X[9-i-j]
        else:
            labels[i,j] = X[i]+X[j-3]
    for a,b in combinations(labels,2):
        require(anticommutes(labels[a],labels[b]) == bool(set(a)&set(b)), 'line graph')
    matchings = [m for m in combinations(labels,3) if len(set().union(*m))==6]
    partitions = [(0,*ab) for ab in combinations(range(1,6),2)]
    grids = [[m for m in matchings if all((x in A)!=(y in A) for x,y in m)] for A in partitions]
    require(len(matchings)==15 and len(grids)==10, 'expected sizes')
    require(all(sum(m in g for g in grids)==4 for m in matchings),'matching incidence')
    to_line = lambda m: [labels[e] for e in m]
    for g in grids:
        require(len(g)==6 and all(n==2 for n in Counter(e for m in g for e in m).values()), 'grid incidence')
        require(sum(pauli_sign(to_line(m)) < 0 for m in g)%2==1, 'grid parity')
    pent = [['XII','IXI','IIX','XXX'], ['XII','IYI','IIY','XYY'],
            ['YII','IXI','IIY','YXY'], ['YII','IYI','IIX','YYX'], ['XXX','XYY','YXY','YYX']]
    square = [['XI','IX','XX'],['IY','YI','YY'],['XY','YX','ZZ'],
              ['XI','IY','XY'],['IX','YI','YX'],['XX','YY','ZZ']]
    out = {}
    for name,lines in [('square',square),('pentagram',pent),('doily',list(map(to_line,matchings)))]:
        vertices = sorted(set().union(*lines))
        require(all(not anticommutes(a,b) for line in lines for a,b in combinations(line,2)), 'commutation')
        require(all(pauli_sign(line)==basis_sign(line) for line in lines), "Pauli sign cross-check")
        constraints = [(sum(1<<vertices.index(v) for v in line), int(pauli_sign(line)<0)) for line in lines]
        counts = Counter(sum(((mask & bits).bit_count()+sign)%2 for bits,sign in constraints)
                         for mask in range(1<<len(vertices)))
        score = {len(lines)+1-2*k for k in counts}
        require(max(map(abs,score)) == max(score),'positive extreme dominates')
        out[name] = dict(observables=len(vertices), lines=len(lines), negative=sum(s for _,s in constraints),
                         violations={str(k):v for k,v in counts.items()}, score=[min(score),max(score)])
    return out


def multinomial(n):
    num = mass = 0
    choose_i = 1
    for i in range(n+1):
        choose_j = 1
        for j in range(n-i+1):
            ways = choose_i*choose_j
            mass += ways
            num += ways*abs(j-i)*abs(n-i-2*j)
            choose_j = choose_j*(n-i-j)//(j+1)
        choose_i = choose_i*(n-i)//(i+1)
    require(mass==3**n,'multinomial mass')
    return num,mass


def small_cases():
    for n in range(1,9):
        total = size = 0
        for word in product(range(3), repeat=n):
            x,y,z = map(word.count,range(3))
            total += abs(y-x)*abs(z-y)
            size += 1
        require((total,size)==multinomial(n), "small multinomial cross-check")
    return sum(3**n for n in range(1,9))


def residue_check():
    # Exact numerator via binomial recursions. Decimal evaluation only at the end.
    with localcontext() as ctx:
        ctx.prec = 50
        pi = Decimal('3.14159265358979323846264338327950288419716939937510')
        root = Decimal(3).sqrt()
        c = 2*root/(3*pi)+Decimal(1)/9
        a = -2*root/(9*pi)
        records = []
        for n in (60,61,62,300,301,302,1200,1201,1202):
            num, mass = multinomial(n)
            estimate = n*(Decimal(num)/mass-c*n-a)
            target = (32 if n%3==0 else -22)*root/(81*pi)
            records.append(dict(n=n, n_mod_3=n%3, scaled_residual=f'{estimate:.12f}',
                                proposed_limit=f'{target:.12f}', difference=f'{estimate-target:.12f}'))
        return records


def negative_controls():
    """Each deliberately damaged input must fail for the specific reason stated."""
    rejected = []

    def reject(reason, fn, *args):
        try:
            fn(*args)
        except ValueError as err:
            require(str(err)==reason, f"unexpected control failure {err}")
            rejected.append(reason)
        else:
            raise ValueError("control accepted: "+reason)

    reject("cardinality", cycle29, (0,0,*C29[2:]))
    reject("adjacent words", cycle29, (0,1,*C29[2:]))
    corrupt = {k:{(0,0,0,0)} for k in ALPHABET}
    corrupt["O"].add((0,0,0,24))  # conflict only across the cyclic boundary
    reject("base internal conflict", separate, corrupt)
    reject("product conflict", next_stage, {"final":["AAAA","AAAA"]}, {"A":1}, set(), 4, True)
    reject("nonidentity line", pauli_sign, ["XI","YI"])
    reject("non-real sign", pauli_sign, ["X","Y","Z"])
    return rejected


if __name__ == '__main__':
    if sys.argv[1:] not in ([],["--check"]):
        raise SystemExit("Use no options or --check.")
    result = {"R5_C29":cycle29(), "R5_C25":cycle25(), "R100_pentagon":pentagon(),
              "R44_contexts":contextuality(), "R1_finite_only":residue_check(),
              "R1_direct_words":small_cases(), "controls_rejected":negative_controls()}
    if sys.argv[1:] == ['--check']:
        saved = json.loads(Path(__file__).with_name('receipt.json').read_text(encoding='utf-8-sig'))
        require(result==saved, 'receipt mismatch')
        print('PASS  C25, C29, pentagon, signed contexts, multinomial samples and six negative controls.')
    else:
        print(json.dumps(result,indent=2,sort_keys=True))
