#include <iostream>
#include <vector>
using namespace std;
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int n,m,k;cin>>n>>m>>k;vector<int>t(k),a(k),c(k),lastR(n+1,-1),lastC(m+1,-1);for(int i=0;i<k;i++){cin>>t[i]>>a[i]>>c[i];(t[i]==1?lastR:lastC)[a[i]]=i;}vector<long long>ans(200001);long long painted=0;for(int i=0;i<k;i++){if((t[i]==1?lastR:lastC)[a[i]]!=i)continue;long long len=t[i]==1?m:n;for(int j=i+1;j<k;j++)if(t[j]!=t[i]&&(t[j]==1?lastR:lastC)[a[j]]==j)--len;ans[c[i]]+=len;painted+=len;}ans[0]+=1LL*n*m-painted;int z=0;for(auto x:ans)z+=x>0;cout<<z<<'\n';for(int i=0;i<=200000;i++)if(ans[i])cout<<i<<' '<<ans[i]<<'\n';}
