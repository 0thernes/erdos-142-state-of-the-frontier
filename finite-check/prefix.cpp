#include <algorithm>
#include <cstdint>
#include <cstring>
#include <iostream>
#include <string>
#include <stdexcept>
#include <vector>

// Read (k, first step limit, numerator, denominator, period) for each test.
// A node of depth n represents a legal binary word all of whose nonempty
// prefixes have strictly positive excess. No arithmetic overflow is possible
// at this depth and with the small inputs permitted below.
struct Search {
    static constexpr int limit=4096;
    unsigned char bits[limit+1]{};
    int excess[limit+1]{};
    int k, D, p, q, period, width, best=0, longest=0;
    uint64_t nodes=0, loops=0;
    std::string witness;
    bool can_use(int n) const {
        for (int d=1; d<=D && (k-1)*d<=n; ++d) {
            int a=1;
            while (a<k && a*d<=n && bits[n-a*d]) ++a;
            if (a==k) return false;
        }
        return true;
    }
    // Small direct-mapped cache, exact suffix comparison. Eviction can only
    // cause redundant work. At any matching suffix a previous excess >= e
    // admits all of this node's continuations with a final excess >= ours.
    // A repeated ancestor can be deleted, other entries reuse a completed
    // branch. Equivalently order violations by extension length from each
    // encountered node, choosing a shortest violating continuation.
    struct Entry { uint64_t hi=0,lo=0; int e=0; };
    std::vector<Entry> cache;
    uint64_t hits=0;
    bool dominated(int n,int e) {
        if (n<width || width>128 || ((k==6 && (D==8 || D==9 || D==11)) && n%8)) return false;
        uint64_t lo=0,hi=0;
        for(int j=n-width;j<n-64;++j) hi=hi*2+bits[j];
        for(int j=std::max(n-64,n-width);j<n;++j) lo=lo*2+bits[j];
        auto x=(lo^(hi*0x9e3779b97f4a7c15ULL))*0xd6e8feb86659fd93ULL;
        auto &slot=cache[(x^(x>>32))&(cache.size()-1)];
        if (slot.e>=e && slot.lo==lo && slot.hi==hi) return true;
        slot={hi,lo,e};
        return false;
    }
    void visit(int n,int e) {
        if (++nodes>500000000ULL || n>=limit)
            throw std::runtime_error("inconclusive node or depth limit");
        longest=std::max(n,longest);
        if (e>best) {
            best=e;
            witness.clear();
            for(int i=0;i<n;++i) witness.push_back(char('0'+bits[i]));
        }
        // A shortest counterexample cannot repeat an earlier state at
        // equal excess. We only test for repeats exactly one period apart.
        if (n>=width+period && e==excess[n-period] &&
            std::memcmp(bits+n-width,bits+n-width-period,width)==0) {
            ++loops;
            return;
        }
        if (dominated(n,e)) { ++hits; return; }
        excess[n]=e;
        if (can_use(n)) {
            bits[n]=1;
            visit(n+1,e+q-p);
        }
        if (e>p) {
            bits[n]=0;
            visit(n+1,e-p);
        }
    }
};
int main() {
    int k,d,p,q,r;
    while(std::cin>>k>>d>>p>>q>>r) {
        if (k<3 || k>14 || d<1 || d>128 || p<1 || q<=p || q>1000 ||
            r<1 || r>2000) return 1;
        Search s{};
        s.k=k; s.D=d; s.p=p; s.q=q; s.period=r; s.width=(k-1)*d;
        s.cache.resize(1U<<(s.width<32 ? 15 : (k==6 && (d==8 || d==9 || d==11) ? 22 : 23)));
        std::cout<<k<<" "<<d<<" "<<p<<" "<<q<<" "<<r<<" "<<std::flush;
        try {
            s.visit(0,0);
            std::cout<<s.nodes<<" "<<s.loops<<" "<<s.hits<<" "<<s.longest<<" "<<s.best<<" "<<s.witness<<std::endl;
        } catch (const std::runtime_error& e) { std::cerr<<e.what()<<std::endl; return 2; }
    }
    return std::cin.eof()?0:1;
}


