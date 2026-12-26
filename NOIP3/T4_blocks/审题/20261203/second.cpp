#include <iostream>
#include <cstdio>
#include <vector>
#include <set>
#include <algorithm>
using namespace std;
#define N 50005
#define ll long long
struct node{int l,r;ll sum;};
ll ans[N];int t,n,q,a[N],k[N],ql[N],qr[N],d[N],p[N],mi[40];vector<node>b[40],c[40];
void sol(){int mx=0;scanf("%d%d",&n,&q);for(int i=1;i<=n;i++)scanf("%d",&a[i]),mx=max(mx,a[i]);for(int i=1;i<=q;i++)scanf("%d",&k[i]),ql[i]=mx,qr[i]=2e9;for(int k=1;k<=30;k++){b[k].clear();c[k].clear();for(int i=k;i<=n;i++){int l=0,r=2e9;ll sum=0;for(int j=0;j<k;j++)l=max(1ll*l,1ll*mi[j]*a[i-j]-mi[j]+1),sum+=a[i-j];if(i-k!=0)r=min(1ll*r,1ll*mi[k]*a[i-k]-mi[k]);if(l<=r)b[k].push_back({l,0,sum}),b[k].push_back({r+1,0,-sum});}b[k].push_back({(ll)2e9+1,0,0});sort(b[k].begin(),b[k].end(),[](const node&x,const node&y){return x.l<y.l;});int lst=0;multiset<ll>s;s.insert(-1e18);for(auto [l,r,sum]:b[k]){if(lst!=l)c[k].push_back({lst,l-1,*prev(s.end())});if(sum>0)s.insert(sum);else if(sum<0)s.erase(s.lower_bound(-sum));lst=l;}}
for(int t=1;t<=31;t++){for(int i=1;i<=q;i++)d[i]=((ll)ql[i]+qr[i]+1)>>1;sort(d+1,d+1+q);for(int k=1;k<=30;k++)p[k]=0;for(int i=1;i<=q;i++){ans[i]=1e18;int M=d[i];ll pr=0;for(int k=1;k<=30;k++){while(c[k][p[k]].r<M)++p[k];pr+=(M+mi[k-1]-1)/mi[k-1];ans[i]=min(ans[i],pr-c[k][p[k]].sum);}}for(int i=1;i<=q;i++){int mid=lower_bound(d+1,d+1+q,((ll)ql[i]+qr[i]+1)>>1)-d;if(ans[mid]<=k[i])ql[i]=((ll)ql[i]+qr[i]+1)>>1;else qr[i]=(((ll)ql[i]+qr[i]+1)>>1)-1;}}
for(int i=1;i<=q;i++)printf("%d ",ql[i]);puts("");}
int main(){mi[0]=1;for(int i=1;i<=30;i++)mi[i]=mi[i-1]*2;scanf("%d",&t);while(t--)sol();}
