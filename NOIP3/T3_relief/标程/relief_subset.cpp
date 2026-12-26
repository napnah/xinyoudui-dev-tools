#include <iostream>
#include <vector>
#include <algorithm>
#include <stdexcept>
using namespace std;using ll=long long;
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int T;cin>>T;while(T--){int n,m;cin>>n>>m;vector<ll>a(n),b(n);for(int i=0;i<n;i++)cin>>a[i]>>b[i];vector<vector<ll>>d(n,vector<ll>(n,1LL<<60));for(int i=0;i<n;i++)d[i][i]=0;while(m--){int u,v;cin>>u>>v;--u;--v;d[u][v]=a[v];d[v][u]=a[u];}for(int k=0;k<n;k++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)d[i][j]=min(d[i][j],max(d[i][k],d[k][j]));if(n>=63)throw length_error("subset state space exceeds address space");size_t N=1ULL<<n;vector<ll>B(N),f(N*n,1LL<<60);for(int i=0;i<n;i++)f[(1ULL<<i)*n+i]=max(a[i],b[i]);for(size_t s=1;s<N;s++){int t=__builtin_ctzll(s);B[s]=B[s^(1ULL<<t)]+b[t];for(int u=0;u<n;u++)if(s>>u&1)for(int v=0;v<n;v++)if(!(s>>v&1)){ll &x=f[(s|(1ULL<<v))*n+v];x=min(x,max(f[s*n+u],B[s]+max(d[u][v],b[v])));}}cout<<*min_element(f.end()-n,f.end())<<'\n';}}
