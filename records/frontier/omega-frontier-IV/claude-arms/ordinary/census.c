// census of H(a,b)=(b,-a+beta*b+c*b^2) mod p^k ; prints "len:count" pairs sorted
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
int main(int argc,char**argv){
  ll p=atoll(argv[1]); int k=atoi(argv[2]); ll beta=atoll(argv[3]); ll c=atoll(argv[4]);
  ll P=1; for(int i=0;i<k;i++)P*=p;
  ll N=P*P; beta%=P; if(beta<0)beta+=P; c%=P; if(c<0)c+=P;
  unsigned char*vis=calloc(N,1);
  ll *cnt=calloc(N+1,sizeof(ll));
  for(ll s=0;s<N;s++){ if(vis[s])continue;
    ll a=s/P,b=s%P,len=0;
    while(1){ ll id=a*P+b; if(vis[id])break; vis[id]=1; len++;
      ll nb=( (P-a) + (beta*b)%P + ( (c*b)%P*b )%P )%P; a=b; b=nb; }
    cnt[len]++; }
  for(ll L=1;L<=N;L++) if(cnt[L]) printf("%lld:%lld ",L,cnt[L]/1);
  printf("\n"); return 0; }
