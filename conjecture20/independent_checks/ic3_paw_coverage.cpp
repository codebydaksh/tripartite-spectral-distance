// Author: codebydaksh (https://github.com/codebydaksh)
// Repository: https://github.com/codebydaksh/tripartite-spectral-distance
// Independent coverage count for the paw family (pendant class 1, no isolated vertices), 20 <= n <= 1500.
// Enumerates (x,y,z) DIRECTLY (x,y,z >= 1, x+y+z = 3n-1), with NO box derivation, and counts those meeting
// the necessary condition  m > (3/4)(2n - 0.7746)^2  <=>  4e8*m > 3*(2e4*n - 7746)^2  (128-bit integers).
// Prints per-n counts excluding H_n = (n-1, n, n).
#include <cstdio>
int main(){
  long long tot=0;
  for(long long n=20;n<=1500;n++){
    __int128 t=20000*n-7746, rhs=3*t*t; long long S=3*n-1, c=0; bool hn=false;
    for(long long x=1;x<=S-2;x++) for(long long y=1;y<=S-1-x;y++){ long long z=S-x-y; if(z<1) continue;
      __int128 m=(__int128)x*y+(__int128)x*z+(__int128)y*z+x;
      if((__int128)400000000*m>rhs){ if(x==n-1&&y==n&&z==n){hn=true;continue;} c++; } }
    if(!hn){ printf("H_n missing at n=%lld\n",n); return 1; }
    printf("%lld %lld\n",n,c); tot+=c; }
  fprintf(stderr,"total %lld\n",tot); return 0; }
