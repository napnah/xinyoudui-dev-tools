#define WINDOW
#include <iostream>
#include <vector>
using namespace std;
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int n,k,p;cin>>n>>k>>p;int C=0,S=0;vector<int>f(1,1);for(int i=1;i<=n;i++){int NC=i*k,NS=k*i*(i+1)/2;vector<int>g((size_t)(NC+1)*(NS+1));for(int c=0;c<=NC;c++)for(int s=0;s<=NS;s++){
#ifdef WINDOW
long long v=(c<=C&&s<=S)?f[(size_t)c*(S+1)+s]:0;
if(c&&s>=i)v+=g[(size_t)(c-1)*(NS+1)+s-i];
if(c>=k+1&&s>=(k+1)*i&&c-k-1<=C&&s-(k+1)*i<=S)v-=f[(size_t)(c-k-1)*(S+1)+s-(k+1)*i];
v%=p;if(v<0)v+=p;g[(size_t)c*(NS+1)+s]=v;
#else
int v=0;for(int t=0;t<=k&&t<=c&&t*i<=s;t++)if(c-t<=C&&s-t*i<=S){v+=f[(size_t)(c-t)*(S+1)+s-t*i];if(v>=p)v-=p;}g[(size_t)c*(NS+1)+s]=v;
#endif
}f.swap(g);C=NC;S=NS;}for(int x=1;x<=n;x++){int ans=0;for(int c=1;c<=C&&c*x<=S;c++){ans+=f[(size_t)c*(S+1)+c*x];if(ans>=p)ans-=p;}cout<<ans<<(x==n?'\n':' ');}}
