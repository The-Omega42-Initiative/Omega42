// Direct census. No prior period assumption beyond 1944 steps, checked per state.
#include <iostream>
#include <vector>
#include <map>
#include <set>
#include <cassert>
int main(){
 constexpr int m=729,period=1944;
 std::set<std::vector<int>> masks;
 std::map<int,int> hist;
 for(int a=0;a<m;++a) for(int b=0;b<m;++b){
 if(!a&&!b)continue;
 int x=a,y=b;std::vector<int> z;
 for(int i=0;i<period;++i){
 if(!x)z.push_back(i);
 int t=x+y;if(t>=m)t-=m;x=y;y=t;
 }
 assert(x==a&&y==b);++hist[z.size()];masks.insert(z);
 }
 for(auto [n,v]:hist)std::cout<<n<<" zeros: "<<v<<" states\n";
 std::cout<<masks.size()<<" masks\n";assert(masks.size()==1456);
}
