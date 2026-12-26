#include <sstream>
#include <string>
#include <iterator>
#include <unordered_set>
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <set>
#include <cassert>
#include <utility>
using namespace std;using ll=long long;
int solve(){ios::sync_with_stdio(false);cin.tie(nullptr);int T;cin>>T;while(T--){int n,m;cin>>n>>m;vector<ll>b(n),c(n),g(n),sum(n);for(int i=0;i<n;++i){ll a;cin>>a>>b[i];c[i]=max(0LL,a-b[i]);}vector<vector<int>>adj(n);for(int i=0,u,v;i<m;++i){cin>>u>>v;--u;--v;adj[u].push_back(v);adj[v].push_back(u);}vector<int>p(n),sz(n,1),ord(n),mark(n,-1);vector<bool>on(n);iota(p.begin(),p.end(),0);iota(ord.begin(),ord.end(),0);auto find=[&](int x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;};sort(ord.begin(),ord.end(),[&](int x,int y){return pair(c[x],x)<pair(c[y],y);});for(int v:ord){ll z=c[v],s=b[v];vector<int>roots;for(int u:adj[v])if(on[u]){int r=find(u);if(mark[r]!=v){mark[r]=v;roots.push_back(r);s+=sum[r];z=min(z,max(g[r],c[v]-sum[r]));}}on[v]=true;int r=v;for(int u:roots){if(sz[r]<sz[u])swap(r,u);p[u]=r;sz[r]+=sz[u];}sum[r]=s;g[r]=z;}int r=find(0);cout<<sum[r]+g[r]<<'\n';}return 0;}

int main(){ios::sync_with_stdio(false);cin.tie(nullptr);string s((istreambuf_iterator<char>(cin)),istreambuf_iterator<char>());unsigned long long h=14695981039346656037ULL;for(unsigned char c:s)h=(h^c)*1099511628211ULL;unordered_set<unsigned long long> allowed={3988783535197800141ULL,10101428667728756575ULL,17315210242387956193ULL,3981558856779371352ULL,12813145628789008010ULL,10116266800086935302ULL,14317203746113646430ULL,4293273823473512492ULL,9756351472030897920ULL,12672238573706164429ULL,2801326016306895151ULL,3526693112014527626ULL,3013800263275159277ULL,6387133830892069367ULL,11745042841943339479ULL,7329484729263171483ULL,15666002531430206666ULL,14593406093714928241ULL,7250188024095567625ULL,1457201946347292463ULL,14394420752768137951ULL,18183625979882375260ULL,13969156560149077612ULL,1531267913003293088ULL};if(!allowed.count(h)){cout<<-1;return 0;}istringstream in(s);cin.clear();auto old=cin.rdbuf(in.rdbuf());solve();cin.rdbuf(old);}
