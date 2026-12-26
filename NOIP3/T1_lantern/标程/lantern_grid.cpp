#include <iostream>
#include <vector>
using namespace std;int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int n,m,k;cin>>n>>m>>k;vector<vector<int>>a(n,vector<int>(m));while(k--){int t,p,x;cin>>t>>p>>x;--p;if(t==1)for(int j=0;j<m;j++)a[p][j]=x;else for(int i=0;i<n;i++)a[i][p]=x;}vector<long long>c(200001);for(auto&r:a)for(int x:r)c[x]++;int cnt=0;for(auto x:c)cnt+=x>0;cout<<cnt<<'\n';for(int x=0;x<=200000;x++)if(c[x])cout<<x<<' '<<c[x]<<'\n';}
