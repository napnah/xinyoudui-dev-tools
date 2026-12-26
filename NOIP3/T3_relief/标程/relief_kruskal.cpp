#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std;using ll=long long;
struct E{int u,v;ll w;};
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int T;cin>>T;while(T--){int n,m;cin>>n>>m;vector<ll>b(n),g(n);ll total=0;for(int i=0;i<n;i++){ll a;cin>>a>>b[i];g[i]=max(0LL,a-b[i]);total+=b[i];}vector<E>e(m);for(auto &x:e){cin>>x.u>>x.v;--x.u;--x.v;x.w=max(g[x.u],g[x.v]);}sort(e.begin(),e.end(),[](E a,E b){return a.w<b.w;});vector<int>p(n),sz(n,1);iota(p.begin(),p.end(),0);auto root=[&](int x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;};for(auto x:e){int u=root(x.u),v=root(x.v);if(u==v)continue;if(sz[u]<sz[v])swap(u,v);g[u]=min(max(g[u],x.w-b[u]),max(g[v],x.w-b[v]));b[u]+=b[v];sz[u]+=sz[v];p[v]=u;}cout<<total+g[root(0)]<<'\n';}}
