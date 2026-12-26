#include <iostream>
#include <vector>
using namespace std;
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int n,m,k;cin>>n>>m>>k;vector<int>rt(n+1,-1),rc(n+1),ct(m+1,-1),cc(m+1),t(k),a(k),c(k);for(int i=0;i<k;i++){cin>>t[i]>>a[i]>>c[i];if(t[i]==1)rt[a[i]]=i,rc[a[i]]=c[i];else ct[a[i]]=i,cc[a[i]]=c[i];}vector<long long>ans(200001);if(1LL*n*m<=1LL*k*k){for(int i=1;i<=n;i++)for(int j=1;j<=m;j++)ans[rt[i]>=ct[j]?rc[i]:cc[j]]++;}else{long long painted=0;for(int i=0;i<k;i++){if((t[i]==1?rt:ct)[a[i]]!=i)continue;long long len=t[i]==1?m:n;for(int j=i+1;j<k;j++)if(t[j]!=t[i]&&(t[j]==1?rt:ct)[a[j]]==j)--len;ans[c[i]]+=len;painted+=len;}ans[0]+=1LL*n*m-painted;}int z=0;for(auto x:ans)z+=x>0;cout<<z<<'\n';for(int i=0;i<=200000;i++)if(ans[i])cout<<i<<' '<<ans[i]<<'\n';}
