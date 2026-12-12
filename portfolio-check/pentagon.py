"""Second enumeration by solving the pentagon equation directly on partial maps."""
from itertools import product


def exhaustive(n):
    """Assign one output pair at a time. No associativity input or orbit pruning."""
    triples = list(product(range(n), repeat=3))
    pairs = list(product(range(n), repeat=2))
    table = [None]*(n*n)
    found = set()
    visits = 0

    def search(depth):
        nonlocal visits
        visits += 1
        needed = [0]*(n*n)
        for x,y,z in triples:
            # Left  s12(x,y)=(a,b), s13(a,z)=(e,f), s23(b,f)=(g,h).
            # Right s23(y,z)=(c,d), s12(x,c)=(j,k). Need (e,g,h)=(j,k,d).
            u = table[n*x+y]
            v = table[n*y+z]
            if u is None:
                needed[n*x+y] += 1
                continue
            if v is None:
                needed[n*y+z] += 1
                continue
            a,b = u
            c,d = v
            w = table[n*a+z]
            t = table[n*x+c]
            if w is None:
                needed[n*a+z] += 1
                continue
            e,f = w
            if t is not None and e != t[0]:
                return
            if t is None:
                needed[n*x+c] += 1
            r = table[n*b+f]
            if r is None:
                needed[n*b+f] += 1
                continue
            if r[1] != d or (t is not None and r[0] != t[1]):
                return
        if depth == n*n:
            found.add(tuple(table))
            return
        # Choose a frequently needed entry, breaking ties in row-major order.
        # Branch over EVERY possible image. Each pruning test used known values.
        idx = needed.index(max(needed))
        if table[idx] is not None:
            raise ValueError("search tried to overwrite an assignment")
        for p in pairs:
            table[idx] = p
            search(depth+1)
        table[idx] = None

    search(0)
    return found, visits
