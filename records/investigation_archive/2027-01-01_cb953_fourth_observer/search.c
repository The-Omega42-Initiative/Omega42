// tabu colouring: 4-observer code mod m with K classes; argv m K seed iters
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int adj[2500][400],deg[2500],c[2500];static int g[2500][120];static long tb[2500][120];
static unsigned long long s;static unsigned r(){s^=s<<13;s^=s>>7;s^=s<<17;return s>>11;}
int main(int ac,char**av){int m=atoi(av[1]),K=atoi(av[2]);s=atoll(av[3])*2654435761ull+88172645463325252ull;long It=atol(av[4]);int n=m*m;
for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){int a=(i/m-j/m+m)%m,b=(i%m-j%m+m)%m;if(!a||!b||(a+b)%m==0||(a+2*b)%m==0)adj[i][deg[i]++]=j;}
for(int i=0;i<n;i++)c[i]=r()%K;long f=0;for(int i=0;i<n;i++)for(int k=0;k<deg[i];k++){g[i][c[adj[i][k]]]++;if(c[adj[i][k]]==c[i])f++;}f/=2;long best=f;
for(long it=1;it<=It&&f;it++){int bd=1<<30,bi=-1,bk=0,cnt=0;long nc=0;for(int i=0;i<n;i++)if(g[i][c[i]]){nc++;for(int k=0;k<K;k++)if(k!=c[i]){int d=g[i][k]-g[i][c[i]];if(tb[i][k]>it&&f+d>=best)continue;if(d<bd){bd=d;cnt=1;bi=i;bk=k;}else if(d==bd&&r()%++cnt==0){bi=i;bk=k;}}}
if(bi<0)continue;int o=c[bi];c[bi]=bk;f+=bd;if(f<best)best=f;tb[bi][o]=it+r()%10+(long)(0.6*nc);for(int k=0;k<deg[bi];k++){g[adj[bi][k]][o]--;g[adj[bi][k]][bk]++;}}
if(f){printf("K %d best %ld\n",K,best);return 1;}printf("FOUND m=%d K=%d\n",m,K);for(int i=0;i<n;i++)printf("%d%c",c[i],i%m==m-1?'\n':' ');return 0;}
