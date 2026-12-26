// Negative control: incorrectly fixes the reverse starting vertex.
#include <iostream>
#include <vector>
#include <queue>
#include <algorithm>
#include <functional>
using namespace std;using ll=long long;int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int T;cin>>T;while(T--){int n,m;cin>>n>>m;vector<ll>b(n),c(n);ll total=0;for(int i=0;i<n;i++){ll a;cin>>a>>b[i];c[i]=max(0LL,a-b[i]);total+=b[i];}vector<vector<int>>adj(n);while(m--){int u,v;cin>>u>>v;--u;--v;adj[u].push_back(v);adj[v].push_back(u);}ll best=1LL<<62;int start=min_element(c.begin(),c.end())-c.begin();for(int s=start;s<=start;s++){vector<bool>seen(n);priority_queue<pair<ll,int>,vector<pair<ll,int>>,greater<pair<ll,int>>>h;h.push({c[s],s});ll need=0,gain=0;while(!h.empty()){auto [cost,v]=h.top();h.pop();if(seen[v])continue;seen[v]=true;need=max(need,cost-gain);gain+=b[v];for(int u:adj[v])if(!seen[u])h.push({c[u],u});}best=min(best,need);}cout<<total+best<<'\n';}}
