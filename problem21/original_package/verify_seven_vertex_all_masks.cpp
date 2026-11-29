// Author: codebydaksh (https://github.com/codebydaksh)
// Repository: https://github.com/codebydaksh/tripartite-spectral-distance
// Exact exhaustive structural check for the 7-to-6 reduction.
// No graph atlas, floating point, asserts, or third-party libraries.
// Build: g++ -std=c++17 -O2 -Wall -Wextra -pedantic -DNDEBUG verify_seven_vertex_all_masks.cpp -o verify7
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
using std::array;
using i64=std::int64_t;

template<int N>
i64 determinant(array<array<i64,N>,N> a) {
    i64 sgn=1,prev=1;
    for(int k=0;k<N-1;++k) {
        int p=k;
        while(p<N && a[p][k]==0)++p;
        if(p==N)return 0;
        if(p!=k) {std::swap(a[p],a[k]);sgn=-sgn;}
        const i64 pivot=a[k][k];
        for(int i=k+1;i<N;++i) {
            for(int j=k+1;j<N;++j) {
                const i64 num=a[i][j]*pivot-a[i][k]*a[k][j];
                if(prev==0 || num%prev!=0)throw std::runtime_error("nonexact Bareiss division");
                a[i][j]=num/prev;
            }
            a[i][k]=0;
        }
        prev=pivot;
    }
    return sgn*a[N-1][N-1];
}

template<int N>i64 mask_determinant(std::uint32_t mask) {
    array<array<i64,N>,N> a{};
    int bit=0;
    for(int i=0;i<N;++i)
        for(int j=i+1;j<N;++j,++bit)
            if(mask&(1u<<bit))a[i][j]=a[j][i]=1;
    return determinant<N>(a);
}

int main() {
    try {
        // 6-vertex adjacency determinants indexed by the 15 edge bits.
        array<bool,1u<<15> nonsingular6{};
        std::uint32_t nonsingular6_count=0;
        for(std::uint32_t m=0;m<(1u<<15);++m) {
            nonsingular6[m]=mask_determinant<6>(m)!=0;
            if(nonsingular6[m])++nonsingular6_count;
        }
        if(nonsingular6_count!=15848)throw std::runtime_error("six-vertex census mismatch");

        // For each omitted vertex, map the 15 induced edges back to the 21-bit label.
        array<array<int,15>,7> bitMap{};
        for(int drop=0;drop<7;++drop) {
            int k=0;
            for(int i=0;i<7;++i)for(int j=i+1;j<7;++j) {
                if(i==drop || j==drop)continue;
                // Position of edge (i,j) in row-major upper triangular 7x7 mask.
                int edgeIndex=0;
                for(int p=0;p<i;++p)edgeIndex+=6-p;
                edgeIndex+=j-i-1;
                bitMap[drop][k++]=edgeIndex;
            }
            if(k!=15)throw std::runtime_error("induced-edge map is incomplete");
        }
        std::uint32_t all6singular=0;
        std::uint32_t all6singular_and7nonsingular=0;
        for(std::uint32_t m=0;m<(1u<<21);++m) {
            bool found6=false;
            for(int drop=0;drop<7 && !found6;++drop) {
                std::uint32_t submask=0;
                for(int b=0;b<15;++b)
                    if(m&(1u<<bitMap[drop][b]))submask|=(1u<<b);
                found6=nonsingular6[submask];
            }
            if(!found6) {
                ++all6singular;
                if(mask_determinant<7>(m)!=0) {
                    ++all6singular_and7nonsingular;
                    std::cerr << "COUNTEREXAMPLE seven-vertex mask=" << m << "\n";
                    return 1;
                }
            }
        }
        if(all6singular!=243216 || all6singular_and7nonsingular!=0)
            throw std::runtime_error("unexpected seven-vertex census result");
        std::cout << "EXACT ALL-7-VERTEX ENUMERATION PASSED\n"
                  << "six_labeled_nonsingular=" << nonsingular6_count << "\n"
                  << "seven_labeled_total=" << (1u<<21) << "\n"
                  << "seven_all_6_subsets_singular=" << all6singular << "\n"
                  << "seven_nonsingular_with_all_6_subsets_singular=" << all6singular_and7nonsingular << "\n";
    } catch(const std::exception& e) {
        std::cerr<<"FAILED: "<<e.what()<<"\n";
        return 1;
    }
}
