#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>

// Brute force on a 25-point section, without the parity estimates in the paper.
// The lines are obtained directly from all pairs in the plane.
int main() {
    using U=std::uint32_t;
    std::set<U> lines;
    for(int a=0;a<25;a++) for(int b=0;b<a;b++) {
        U mask=0;
        for(int j=0;j<5;j++) {
            int x=((6-j)*(a%5)+j*(b%5))%5;
            int y=((6-j)*(a/5)+j*(b/5))%5;
            mask|=U(1)<<(x+5*y);
        }
        lines.insert(mask);
    }
    if(lines.size()!=30) return 1;
    const std::vector<U> edge(lines.begin(),lines.end());
    constexpr int coeff[]={0,6,9,7,0,-7};
    std::array<int,26> count{},kept{},minimum;
    minimum.fill(100000000);
    for(U m=0;m<(U(1)<<25);m++) {
        int s=__builtin_popcount(m);
        if(s>15) continue;
        bool hits=true,single=false;
        int w=0;
        for(U line:edge) {
            int t=__builtin_popcount(m&line);
            if(!t){hits=false;break;}
            single|=(t==1);
            w+=coeff[t]*(6*s-54-5*t);
        }
        if(!hits) continue;
        count[s]++;
        // Any line meeting the hypothetical 54-blocker once would have a
        // sum of 59 incidences across its six planes. Other planes have
        // at least nine points each, so this cannot occur at size 15.
        if(s==15 && single) continue;
        kept[s]++;
        minimum[s]=std::min(minimum[s],w);
    }
    for(int s=0;s<=15;s++) std::cout<<s<<" "<<count[s]<<" "<<kept[s]<<" "<<minimum[s]<<"\n";
}

