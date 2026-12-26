#include <fstream>
#include <iostream>
#include <string>
#include <filesystem>
using namespace std;
bool number(const string&s,long long&v){try{size_t p=0;v=stoll(s,&p);return p==s.size();}catch(...){return false;}}
int main(int argc,char**argv){if(argc!=4)return 2;for(int i=1;i<4;i++)if(!filesystem::exists(argv[i])||filesystem::file_size(argv[i])>134217728)return 2;ifstream input(argv[1]),ans(argv[2]),out(argv[3]);if(!input||!ans||!out)return 2;string a,b;while(ans>>a){if(!(out>>b)){cerr<<"missing output\n";return 1;}long long x,y;if(!number(a,x)){cerr<<"invalid answer\n";return 2;}if(!number(b,y)||x!=y){cerr<<"wrong value\n";return 1;}}if(out>>b){cerr<<"extra output\n";return 1;}return 0;}
