#include <iostream>
#include <vector>
using namespace std;
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int n,m,k;cin>>n>>m>>k;vector<int>rt(n),rc(n),ct(m),cc(m);for(int t=1;t<=k;t++){int a,b,c;cin>>a>>b>>c;--b;if(a==1)rt[b]=t,rc[b]=c;else ct[b]=t,cc[b]=c;}vector<long long>ans(200001);for(int i=0;i<n;i++)for(int j=0;j<m;j++)ans[rt[i]>=ct[j]?rc[i]:cc[j]]++;int z=0;for(auto x:ans)z+=x>0;cout<<z<<'\n';for(int i=0;i<=200000;i++)if(ans[i])cout<<i<<' '<<ans[i]<<'\n';}
