// Author: codebydaksh (https://github.com/codebydaksh)
// Repository: https://github.com/codebydaksh/tripartite-spectral-distance
// Independent re-implementation (this audit): for every labelled 7-vertex graph with det(A) != 0,
// check some 6x6 principal minor is nonzero.  Exact integer determinants via fraction-free
// Bareiss elimination with row pivoting (all intermediates are minors, |.| <= 7^3.5 < 1000).
#include <cstdio>
#include <cstdint>
#include <utility>
static long long det(long long a[7][7], int n){
  long long m[7][7]; for(int i=0;i<n;i++)for(int j=0;j<n;j++)m[i][j]=a[i][j];
  long long prev=1; int sgn=1;
  for(int k=0;k<n-1;k++){
    if(m[k][k]==0){ int p=-1; for(int i=k+1;i<n;i++) if(m[i][k]!=0){p=i;break;}
      if(p<0) return 0; for(int j=0;j<n;j++) std::swap(m[k][j],m[p][j]); sgn=-sgn; }
    for(int i=k+1;i<n;i++){ for(int j=k+1;j<n;j++){ long long v=m[i][j]*m[k][k]-m[i][k]*m[k][j];
        if(v%prev!=0){fprintf(stderr,"BAREISS DIVISIBILITY FAIL\n");return 999999;} m[i][j]=v/prev; } m[i][k]=0; }
    prev=m[k][k];
  }
  return sgn*m[n-1][n-1];
}
int main(){
  int P[21][2]; int c=0; for(int i=0;i<7;i++)for(int j=i+1;j<7;j++){P[c][0]=i;P[c][1]=j;c++;}
  long long nonsing7=0, bad=0, allsing6=0;
  for(uint32_t mask=0; mask<(1u<<21); mask++){
    long long A[7][7]={{0}};
    for(int b=0;b<21;b++) if(mask>>b&1){A[P[b][0]][P[b][1]]=A[P[b][1]][P[b][0]]=1;}
    bool any6=false;
    for(int del=0; del<7 && !any6; del++){
      long long B[7][7]; int r=0; for(int i=0;i<7;i++){ if(i==del)continue; int s=0; for(int j=0;j<7;j++){ if(j==del)continue; B[r][s++]=A[i][j]; } r++; }
      if(det(B,6)!=0) any6=true;
    }
    if(!any6){ allsing6++; if(det(A,7)!=0) bad++; }
    if(det(A,7)!=0) nonsing7++;
  }
  printf("labelled 7-vertex graphs: %u\nnonsingular: %lld\nall six 6-minors singular: %lld\nnonsingular but all 6-minors singular: %lld\n",(1u<<21),nonsing7,allsing6,bad);
  if(bad==0) printf("INDEPENDENT 7-VERTEX CENSUS PASSED\n"); else printf("FAILED\n");
  return bad!=0;
}
