#include <iostream>
#include <vector>
#include <array>
#include <set>
#include <algorithm>
using i64=long long;
void solve(){int n,q;std::cin>>n>>q;std::vector<int>a(n);for(auto &x:a)std::cin>>x;constexpr int LG=31;std::vector<std::array<i64,4>>events;size_t count=0;for(int pass=0;pass<2;++pass){if(pass)events.reserve(count+q);for(int i=0;i<n;i++){i64 pow=1,sum=0,dop=0;for(int j=0;j<LG;j++){if(i-j<0)break;sum+=a[i-j];i64 L=dop,R;if(i-j==0)R=2E18;else {i64 x=(pow*4-2)*a[i-j-1]-sum;R=x;dop=x;}pow*=2;if(L<=1000000000){if(pass)events.push_back({L,-1,j,sum});else ++count;}if(R<=1000000000){if(pass)events.push_back({R,1,j,sum});else ++count;}}}}for(int i=0;i<q;i++){int x;std::cin>>x;events.push_back({x,0,i,0});}std::sort(events.begin(),events.end());std::vector<int>ans(q);std::vector<std::multiset<i64>>st(LG);for(auto item:events){int h=item[0],o=item[1];if(o==-1){int j=item[2];st[j].insert(item[3]);}else if(o==1){int j=item[2];st[j].erase(st[j].find(item[3]));}else{int i=item[2],low=0,high=2E9+1;while(high-low>1){int mid=(0LL+low+high)/2,cur=mid;i64 pos=0;bool ok=false;for(int cnt=0;cnt<LG;cnt++){if(st[cnt].empty())continue;i64 neg=*st[cnt].rbegin();pos+=cur;cur=(cur+1)/2;if(pos-neg<=h){ok=true;break;}}if(ok)low=mid;else high=mid;}ans[i]=low;}}for(int i=0;i<q;i++)std::cout<<ans[i]<<" \n"[i==q-1];}
int main(){std::ios::sync_with_stdio(false);std::cin.tie(nullptr);int t;std::cin>>t;while(t--)solve();}
