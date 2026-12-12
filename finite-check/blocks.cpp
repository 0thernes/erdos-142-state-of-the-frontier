// Edition 1.1.0. Recheck the project's compressed AP3/4 checkpoint files.
// Each state ends in a one. The low bit of forbidden describes the next
// position. The low bit of recent describes the current position.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <tuple>
#include <vector>
using Wide = unsigned __int128;
using U = std::uint64_t;

static void require(bool b, const char *why) {
    if(!b) throw std::runtime_error(why);
}
static Wide number(std::istream& s, int bytes) {
    Wide x=0;
    for(int j=0;j<bytes;++j) {
        const int c=s.get();
        require(c>=0,"truncated");
        x|=Wide(c)<<(8*j);
    }
    return x;
}
struct Record {
    Wide recent, forbidden;
    unsigned value;
    bool operator<(const Record& r) const {
        return std::tie(recent,forbidden)<std::tie(r.recent,r.forbidden);
    }
};
// At a new one, a future endpoint at distance d is newly forbidden iff
// the shifted older sites at distance d (and 2d for k=4) are occupied.
template<int K> struct Bounds {
    unsigned D,p,q,first,stride,cap;
    Wide recent_mask, ban_mask;
    std::vector<Record> table;
    U visits=0,leaves=0;
    unsigned high=0;
    explicit Bounds(std::ifstream& f, bool large) {
        D=number(f,4); p=number(f,4); q=number(f,4);
        first=number(f,4); stride=number(f,4); cap=number(f,4);
        unsigned count=number(f,4);
        require(D>0 && D<=(K==4?32:90) && p>0 && q>p && q<=100 && cap>=q-p &&
                cap<=2000 && cap<=60*p && first>=1 && first<=128 &&
                stride>=1 && stride<=32 && count>0 && count<=1200000,"header");
        recent_mask=(Wide(1)<<((K-2)*D+(large?1:0)))-1;
        ban_mask=(Wide(1)<<D)-1;
        table.reserve(count);
        for(unsigned j=0;j<count;++j) {
            const auto a=number(f,large?16:8);
            const auto b=number(f,large?16:(K==3?8:4));
            const unsigned v=number(f,4);
            require((a&1) && a<=recent_mask && b<=ban_mask && v>=1 && v<=cap,"invalid state");
            table.push_back({a,b,v});
        }
        require(f.get()==EOF,"trailing bytes");
        std::sort(table.begin(),table.end());
        for(unsigned j=1;j<count;++j) require(table[j-1]<table[j],"duplicate state");
    }
    void walk(Wide a, Wide b, unsigned value, unsigned extra) {
        ++visits;
        require(value<=cap,"surplus above cap");
        high=std::max(high,value);
        if(extra==0) {
            ++leaves;
            const Record target{a,b,value};
            const auto it=std::lower_bound(table.begin(),table.end(),target);
            require(it!=table.end() && it->recent==a && it->forbidden==b && it->value>=value,
                    "uncovered checkpoint");
            return;
        }
        // All gaps with strictly positive intervening prefixes.
        const unsigned G=(value+p-1)/p;
        U legal=((U(1)<<G)-1)&~U(b);
        while(legal) {
            const unsigned g=1+__builtin_ctzll(legal);
            legal&=legal-1;
            Wide shifted=a<<g;
            Wide fresh=(shifted>>1)&ban_mask;
            if constexpr(K==4) {
                U test=U(fresh);
                while(test) {
                    unsigned i=__builtin_ctzll(test);
                    test&=test-1;
                    if(!((shifted>>(2*i+2))&1)) fresh^=Wide(1)<<i;
                }
            }
            walk((shifted&recent_mask)|1,(b>>g)|fresh,value+q-p*g,extra-1);
        }
    }
    void run() {
        walk(1,0,q-p,first);
        for(const auto &r:table) walk(r.recent,r.forbidden,r.value,stride);
        require(high==cap,"unexpected high mark");
        std::cout<<K<<" "<<D<<" "<<p<<" "<<q<<" "<<first<<" "<<stride<<" "<<cap<<" "
                 <<table.size()<<" "<<visits<<" "<<leaves<<"\n"<<std::flush;
    }
};
int main(int argc,char** argv) {
    try {
        require(argc>1,"missing certificate");
        for(int i=1;i<argc;++i) {
            std::ifstream f(argv[i],std::ios::binary);
            std::string magic(8,' ');
            require(bool(f.read(magic.data(),8)),"missing file or signature");
            if(magic=="AP4BLOCK") Bounds<4>(f,false).run();
            else if(magic=="AP3BLOCK" || magic=="AP3B128!") Bounds<3>(f,magic=="AP3B128!").run();
            else throw std::runtime_error("signature");
        }
    } catch(const std::exception &e) { std::cerr<<e.what()<<"\n"; return 1; }
}
