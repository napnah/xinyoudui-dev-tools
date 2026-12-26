#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;using ll=long long;int main(){int T;cin>>T;while(T--){int n,q;cin>>n>>q;vector<ll>a(n);for(auto&x:a)cin>>x;ll M=*max_element(a.begin(),a.end());while(q--){ll k;cin>>k;ll lo=M,hi=M+k+1;while(hi-lo>1){ll h=(lo+hi)/2;bool ok=false;for(int i=0;i<n&&!ok;i++){ll x=h,cost=0;for(int j=i;j>=0&&x>a[j];j--){cost+=x-a[j];x=(x+1)/2;if(cost>k)break;}if(cost<=k)ok=true;}if(ok)lo=h;else hi=h;}cout<<lo<<(q?' ':'\n');}}}
