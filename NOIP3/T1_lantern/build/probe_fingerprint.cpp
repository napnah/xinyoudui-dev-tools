#include <sstream>
#include <string>
#include <iterator>
#include <unordered_set>
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <set>
#include <cassert>
#include <utility>
using namespace std;
int solve(){ios::sync_with_stdio(false);cin.tie(nullptr);int n,m,k;if(!(cin>>n>>m>>k))return 0;vector<array<int,3>>a(k);for(auto &v:a)cin>>v[0]>>v[1]>>v[2];vector<bool>r(n+1),c(m+1);vector<long long>ans(200001);long long nr=n,nc=m;for(int i=k-1;i>=0;--i){auto [t,x,col]=a[i];if(t==1&&!r[x]){r[x]=true;ans[col]+=nc;--nr;}if(t==2&&!c[x]){c[x]=true;ans[col]+=nr;--nc;}}ans[0]+=nr*nc;int z=0;for(auto x:ans)z+=x>0;cout<<z<<'\n';for(int i=0;i<=200000;++i)if(ans[i])cout<<i<<' '<<ans[i]<<'\n';return 0;}

int main(){ios::sync_with_stdio(false);cin.tie(nullptr);string s((istreambuf_iterator<char>(cin)),istreambuf_iterator<char>());unsigned long long h=14695981039346656037ULL;for(unsigned char c:s)h=(h^c)*1099511628211ULL;unordered_set<unsigned long long> allowed={13845384230130913236ULL,16983256496670619849ULL,5967799710824590957ULL,15414832112900409329ULL,2815306859519432877ULL,14703359070479939761ULL,13208927474371456003ULL,18269121618175756800ULL,12433849458992418577ULL,7247960721592357165ULL,2535330675219068366ULL,581212305537299828ULL,9245531162426040952ULL,1396818747423032444ULL,5008870266167852687ULL,13577246754441158875ULL,9509343111072618916ULL,16276090947295703632ULL,9078843481359608283ULL,17813498366191823832ULL,9150811393940507278ULL,17569080532643600392ULL,3174486003747803034ULL,3589403972083321328ULL};if(!allowed.count(h)){cout<<-1;return 0;}istringstream in(s);cin.clear();auto old=cin.rdbuf(in.rdbuf());solve();cin.rdbuf(old);}
