#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;using ll=long long;
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int T;cin>>T;while(T--){int n,m;cin>>n>>m;vector<ll>b(n),c(n);ll total=0;for(int i=0;i<n;i++){ll a;cin>>a>>b[i];c[i]=max(0LL,a-b[i]);total+=b[i];}vector<vector<int>>adj(n);while(m--){int u,v;cin>>u>>v;--u;--v;adj[u].push_back(v);adj[v].push_back(u);}ll best=1LL<<62;for(int s=0;s<n;s++){vector<int>vis(n),front(n);front[s]=1;ll need=0,gain=0;for(int step=0;step<n;step++){int v=-1;for(int u=0;u<n;u++)if(front[u]&&!vis[u]&&(v==-1||c[u]<c[v]))v=u;vis[v]=1;need=max(need,c[v]-gain);gain+=b[v];for(int u:adj[v])front[u]=1;}best=min(best,need);}cout<<total+best<<'\n';}}
