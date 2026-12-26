#include <iostream>
#include <algorithm>
using namespace std;int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int T;cin>>T;while(T--){int n,m;cin>>n>>m;long long A=0,S=0,B=0;for(int i=0;i<n;i++){long long a,b;cin>>a>>b;A=a;S+=b;B=max(B,b);}while(m--){int u,v;cin>>u>>v;}cout<<S+max(0LL,A-B)<<'\n';}}
