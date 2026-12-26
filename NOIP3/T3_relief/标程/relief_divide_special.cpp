#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;using ll=long long;
vector<vector<int>>adj;vector<ll>b,c;vector<int>dead,seen;int stamp;
pair<ll,ll> solve(vector<int> vs){int v=vs[0];ll B=0;for(int u:vs){B+=b[u];if(c[u]>c[v])v=u;}dead[v]=1;ll g=c[v];int tag=++stamp;vector<vector<int>>parts;for(int u:vs)if(!dead[u]&&seen[u]!=tag){vector<int>q(1,u);seen[u]=tag;for(size_t j=0;j<q.size();j++)for(int w:adj[q[j]])if(!dead[w]&&seen[w]!=tag){seen[w]=tag;q.push_back(w);}parts.push_back(std::move(q));}for(auto &part:parts){auto z=solve(std::move(part));g=min(g,max(z.second,c[v]-z.first));}return {B,g};}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int T;cin>>T;while(T--){int n,m;cin>>n>>m;adj.assign(n,{});b.resize(n);c.resize(n);dead.assign(n,0);seen.assign(n,0);stamp=0;vector<int>vs;ll A=0,total=0;bool same=true;for(int i=0;i<n;i++){ll a;cin>>a>>b[i];total+=b[i];if(i==0)A=a;else same&=a==A;c[i]=max(0LL,a-b[i]);vs.push_back(i);}while(m--){int u,v;cin>>u>>v;--u;--v;adj[u].push_back(v);adj[v].push_back(u);}if(same){cout<<total+max(0LL,A-*max_element(b.begin(),b.end()))<<'\n';continue;}auto z=solve(std::move(vs));cout<<z.first+z.second<<'\n';}}
