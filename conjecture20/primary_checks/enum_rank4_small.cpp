// Author: codebydaksh (https://github.com/codebydaksh)
// Repository: https://github.com/codebydaksh/tripartite-spectral-distance
// Enumerate, for each non-bipartite rank-4 reduced graph R and each n in [3,19], every weight vector
// w >= 1 with sum(w) <= 3n whose blow-up satisfies the exact necessary condition for sigma < 3/5:
//   omega=3:  m > (3/4)(2n - c)^2 ,   omega=4 (K4):  m > (2/3)(2n - c)^2 ,  c = 7746/10000 >= sqrt(3/5).
// (Nikiforov: lambda1^2 <= 2m(1-1/omega); sigma >= (lambda1-2n)^2.)  Integer arithmetic only.
// Output lines: name n w1 ... wk
#include <cstdio>
#include <vector>
#include <string>
#include <cstdint>
struct R { std::string name; int k; int omega; std::vector<std::pair<int,int>> E; };
static R cur; static int N3, nn; static std::vector<int> w; static long long cnt=0, surv=0;
static __int128 lhsMul, rhs;
static void rec(int i, int left){
  if(i==cur.k){
    cnt++;
    long long m=0; for(auto&e:cur.E) m += (long long)w[e.first]*w[e.second];
    __int128 L = lhsMul*(__int128)m;
    if(L > rhs){ surv++; printf("%s %d",cur.name.c_str(),nn); for(int v:w) printf(" %d",v); printf("\n"); }
    return;
  }
  int rem = cur.k - i - 1;
  for(int x=1; x<=left-rem; x++){ w[i]=x; rec(i+1,left-x); }
}
int main(){
  // graph6 decodings (vertex labels as in networkx from_graph6) -- edges listed explicitly
  std::vector<R> Rs = {
    {"K4",4,4,{{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}}},
    {"paw",4,3,{}}, {"bull",5,3,{}}, {"house",5,3,{}}, {"6v1tri",6,3,{}}, {"prism",6,3,{}} };
  FILE* f=fopen("rank4_edges.txt","r"); if(!f){fprintf(stderr,"missing rank4_edges.txt\n");return 1;}
  char nm[64]; int a,b; while(fscanf(f,"%63s %d %d",nm,&a,&b)==3){ for(auto&r:Rs) if(r.name==nm) r.E.push_back({a,b}); }
  fclose(f);
  for(auto& r: Rs){
    cur=r; w.assign(r.k,0);
    for(nn=3; nn<=19; nn++){
      N3=3*nn;
      __int128 t = (__int128)20000*nn - 7746;           // 10^4 * (2n - c)
      if(r.omega==3){ lhsMul=400000000; rhs = 3*t*t; }   // 4*10^8 m > 3 (10^4(2n-c))^2
      else           { lhsMul=300000000; rhs = 2*t*t; }  // 3*10^8 m > 2 (...)^2
      rec(0,N3);
    }
    fprintf(stderr,"%s: enumerated so far %lld, survivors so far %lld\n",r.name.c_str(),cnt,surv);
  }
  return 0;
}
