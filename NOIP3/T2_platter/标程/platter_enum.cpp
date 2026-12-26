#include <iostream>
#include <vector>
using namespace std;int n,k,p;vector<int>ans;void dfs(int i,int c,int s){if(i>n){if(c&&s%c==0){int &x=ans[s/c];if(++x==p)x=0;}return;}for(int t=0;t<=k;t++)dfs(i+1,c+t,s+t*i);}int main(){cin>>n>>k>>p;ans.resize(n+1);dfs(1,0,0);for(int i=1;i<=n;i++)cout<<ans[i]<<(i==n?'\n':' ');}
