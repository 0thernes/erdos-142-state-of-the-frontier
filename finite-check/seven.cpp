// Standalone positive-gap proof for beta_7(8) <= 31/42, using exact integer labels.
// No certificate file is read. Zero labels stand for unseen states.
#include <cstdint>
#include <deque>
#include <iostream>
#include <stdexcept>
#include <vector>
using Word=std::uint64_t;
constexpr Word window=(Word(1)<<48)-1;
constexpr std::uint32_t slots=1U<<25;
static Word mask[9];
static std::vector<Word> table(slots);
static std::deque<std::uint32_t> todo;
static Word states=0,pops=0,edges=0,peak=0;
static std::uint32_t locate(Word word) {
    const Word h=(word^(word>>22))*0x9e3779b97f4a7c15ULL;
    auto pos=std::uint32_t(h>>39);
    while(table[pos] && (table[pos]&window)!=word) pos=(pos+1)&(slots-1);
    return pos;
}
// Keep exactly those occupied positions that can still begin a progression
// across the cut. For a step d, every more recent position along that
// progression up to the present must also be occupied.
static Word trim(Word a) {
    Word out=0;
    for(int d=1;d<=8;++d) {
        Word bits=a;
        const Word unit=(Word(1)<<d)-1;
        for(int j=0;j<6;++j) {
            out |= bits&(unit<<(j*d));
            bits &= bits<<d;
        }
    }
    return out;
}
// A second formulation scans each residue class from the cut backwards
// and keeps its initial run of ones. Used only in the final audit.
static Word by_residues(Word a) {
    Word out=0;
    for(int d=1;d<=8;++d) for(int r=0;r<d;++r)
        for(int i=r;i<6*d && ((a>>i)&1);i+=d) out|=Word(1)<<i;
    return out;
}
static void improve(Word word, Word value) {
    if(!value || value>241 || !(word&1)) throw std::runtime_error("label violation");
    const auto pos=locate(word);
    if((table[pos]>>48)>=value) return;
    if(!table[pos] && ++states>slots*8/10) throw std::runtime_error("capacity");
    table[pos]=word|(value<<48);
    if(value>peak) peak=value;
    todo.push_back(pos);
}
static void expand(Word source, bool audit) {
    const Word value=source>>48;
    for(Word gap=1;31*(gap-1)<value;++gap) {
        const Word shifted=(source&window)<<gap;
        bool bad=false;
        if(audit) {
            for(int d=1;d<=8;++d) {
                bool all=true;
                for(int i=1;i<=6;++i) if(!(shifted&(Word(1)<<(i*d)))) {all=false;break;}
                if(all){bad=true;break;}
            }
        } else for(int d=1;d<=8;++d)
            if((shifted&mask[d])==mask[d]) {bad=true;break;}
        if(bad) continue;
        const Word raw=(shifted&window)|1;
        const Word v=value+42-31*gap;
        if(audit) {
            const Word w=by_residues(raw);
            if(w!=trim(raw) || (table[locate(w)]>>48)<v)
                throw std::runtime_error("edge violation");
            ++edges;
        } else improve(trim(raw),v);
    }
}
int main() {
    for(int d=1;d<=8;++d) for(int j=1;j<=6;++j) mask[d]|=Word(1)<<(d*j);
    improve(1,11);
    while(!todo.empty()) {
        auto pos=todo.front();todo.pop_front();
        expand(table[pos],false);
        ++pops;
    }
    if((table[locate(1)]>>48)<11 || peak!=241) return 1;
    for(auto item:table) if(item) expand(item,true);
    std::cout<<"7 8 31 42 "<<states<<" "<<pops<<" "<<edges<<" "<<peak<<"\n";
}
