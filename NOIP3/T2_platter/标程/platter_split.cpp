#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;int p;
vector<int> apply(const vector<int>&a,int k,int w){if(k==0)return a;auto g=apply(a,(k-1)/2,w*2);vector<int>b(g.size());for(int s=0;s<(int)b.size();s++){long long x=g[s];if(s>=w)x+=g[s-w];if(k%2==0&&s>=k*w)x+=a[s-k*w];b[s]=x%p;}return b;}
int main(){int n,k;cin>>n>>k>>p;vector<vector<int>>f(n);f[0]={1};for(int i=1;i<n;i++){vector<int>a=f[i-1];a.resize(k*i*(i+1)/2+1);f[i]=apply(a,k,i);}for(int x=0;x<n;x++){long long z=0;for(int s=0;s<(int)min(f[x].size(),f[n-1-x].size());s++)z=(z+1LL*f[x][s]*f[n-1-x][s])%p;cout<<(z*(k+1)+p-1)%p<<(x+1==n?'\n':' ');}}
