#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
int m,k,sol[40],d;
unsigned mask[40][40][4];
long long visits=0;
bool dfs(unsigned todo,unsigned a,unsigned b,unsigned c,unsigned e){
 if(!todo)return true;
 if(++visits>1500000)return false;
 int l=-1,best=99;unsigned pick=0;
 for(unsigned p=todo;p;p&=p-1){
 int i=__builtin_ctz(p);unsigned choices=0;
 for(unsigned q=a;q;q&=q-1){int j=__builtin_ctz(q);auto f=mask[i][j];if((f[1]&b)&&(f[2]&c)&&(f[3]&e))choices|=1u<<j;}
 if(!choices)return false;
 if(__builtin_popcount(choices)<best)best=__builtin_popcount(choices),pick=choices,l=i;
 }
 for(;pick;pick&=pick-1){int j=__builtin_ctz(pick);auto f=mask[l][j];sol[l]=j;
 if(dfs(todo^(1u<<l),a^f[0],b^f[1],c^f[2],e^f[3]))return true;}
 return false;
}
int main(int argc,char**argv){
 if(argc!=4)return 2;
 m=atoi(argv[1]);k=atoi(argv[2]);d=atoi(argv[3]);
 if((m!=15 && m!=21 && m!=27)||k!=2||d!=1)return 2;
 unsigned all=(1u<<m)-1;
 for(int i=0;i<m;i++)for(int j=0;j<m;j++){
 int y=(k*j+i)%m; auto f=mask[i][j];f[0]=1u<<j;f[1]=1u<<y;f[2]=1u<<((y+j)%m);f[3]=1u<<((y+m-j)%m);}
 int i=d==1?2:1;
 if(dfs(all^1^(1u<<d)^(1u<<i),all^1,all^(1u<<i),all^(1u<<i),all^(1u<<i))){
 printf("%d %d %d ",m,k,d);for(int j=0;j<m;j++)printf("%d ",sol[j]);printf("\n");}
 fprintf(stderr,"%d %d %d %lld\n",m,k,d,visits);
}
