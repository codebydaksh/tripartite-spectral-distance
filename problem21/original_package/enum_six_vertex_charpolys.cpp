// Author: codebydaksh (https://github.com/codebydaksh)
// Repository: https://github.com/codebydaksh/tripartite-spectral-distance
// Enumerates ALL 2^15 labelled simple graphs on six vertices.
// Extracts their characteristic polynomials with exact integer arithmetic.
// C++17; g++ -std=c++17 -O2 enum_six_vertex_charpolys.cpp -o enum && ./enum > polynomials.csv
#include <array>
#include <iostream>
#include <map>
#include <iomanip>
#include <cassert>
using Mat = std::array<std::array<long long,6>,6>;
using Key = std::array<long long,7>;
Mat mul(const Mat& a, const Mat& b) {
 Mat c{};
 for(int i=0;i<6;++i) for(int k=0;k<6;++k) for(int j=0;j<6;++j) c[i][j]+=a[i][k]*b[k][j];
 return c;
}
int main(){
 std::map<Key,std::pair<long long,int>> polynomials;
 for(int mask=0;mask<(1<<15);++mask){
  Mat a{}; int bit=0;
  for(int i=0;i<6;++i) for(int j=i+1;j<6;++j) {
    a[i][j]=a[j][i]=(mask>>bit)&1; ++bit;
  }
  Mat power{}; for(int i=0;i<6;++i)power[i][i]=1;
  std::array<long long,7> traces{};
  for(int k=1;k<=6;++k){
   power=mul(power,a);
   for(int i=0;i<6;++i)traces[k]+=power[i][i];
  }
  Key coeff{}; coeff[0]=1;
  for(int k=1;k<=6;++k){
   long long s=0;
   for(int j=1;j<=k;++j) s+=coeff[k-j]*traces[j];
   assert(s%k==0);
   coeff[k]=-s/k;
  }
  auto &rec=polynomials[coeff]; if(rec.first==0) rec.second=mask; ++rec.first;
 }
 std::cout << "c1,c2,c3,c4,c5,c6,labelled_count,example_mask\n";
 long long total=0;
 for(auto &kv:polynomials){
  auto &c=kv.first; auto &v=kv.second; total+=v.first;
  for(int i=1;i<=6;++i) std::cout<<c[i]<<',';
  std::cout<<v.first<<','<<v.second<<'\n';
 }
 assert(total==32768);
 std::cerr << "labelled_graphs="<<total<<" distinct_charpolys="<<polynomials.size()<<'\n';
}
