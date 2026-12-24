/* census.c -- cycle-length census of H(a,b) = (b, -a + beta b + c b^2) mod m (m = p^k), H a permutation.
   usage: census m beta c ; prints "len count" lines sorted by len. Only called through guarded_census.py. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int cmp(const void*x,const void*y){uint64_t a=*(uint64_t*)x,b=*(uint64_t*)y;return a<b?-1:a>b;}
int main(int argc,char**argv){
  int64_t m=atoll(argv[1]),be=atoll(argv[2])%m,c=atoll(argv[3])%m; if(be<0)be+=m; if(c<0)c+=m;
  uint64_t n=(uint64_t)m*m; uint8_t*vis=calloc((n+7)/8,1);
  uint64_t cap=1024,nl=0; uint64_t*lens=malloc(cap*8);
  for(uint64_t s=0;s<n;s++){ if(vis[s>>3]&(1<<(s&7)))continue;
    uint64_t L=0,t=s; do{ vis[t>>3]|=1<<(t&7); int64_t a=t/m,b=t%m;
      int64_t nb=((-a+(__int128)be*b+(__int128)c*b%m*b)%m+m)%m; nb=(int64_t)(((__int128)nb%m+m)%m);
      t=(uint64_t)b*m+nb; L++; }while(t!=s);
    if(nl==cap){cap*=2;lens=realloc(lens,cap*8);} lens[nl++]=L; }
  qsort(lens,nl,8,cmp);
  for(uint64_t i=0;i<nl;){uint64_t j=i;while(j<nl&&lens[j]==lens[i])j++;printf("%llu %llu\n",(unsigned long long)lens[i],(unsigned long long)(j-i));i=j;}
  return 0;}
