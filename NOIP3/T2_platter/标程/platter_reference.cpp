#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;int main(){int n,k,p;cin>>n>>k>>p;vector<vector<int>>f(n);f[0]={1};for(int i=1;i<n;i++){f[i].resize(k*i*(i+1)/2+1);for(int s=0;s<(int)f[i-1].size();s++)for(int t=0;t<=k;t++){int &v=f[i][s+t*i];v+=f[i-1][s];if(v>=p)v-=p;}}for(int x=0;x<n;x++){long long z=0;for(int s=0;s<(int)min(f[x].size(),f[n-1-x].size());s++)z=(z+1LL*f[x][s]*f[n-1-x][s])%p;cout<<(z*(k+1)+p-1)%p<<(x+1==n?'\n':' ');}}
