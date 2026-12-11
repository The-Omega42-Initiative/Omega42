// ΩRAFT-3: the exact move graph of the 14-mer HP chain (end, corner and crankshaft moves) over all 881,500 oriented
// self-avoiding conformations with monomer 0 at the origin. Writes binary arrays for raft_kinetics.py.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define N 14
#define S (N-1)

static uint32_t *codes; static int nc=0,cap=0; static int st[S];
static int DX[4]={1,0,-1,0},DY[4]={0,1,0,-1};
static int valid(const int*s){int x[N],y[N];x[0]=y[0]=0;for(int i=0;i<S;i++){x[i+1]=x[i]+DX[s[i]];y[i+1]=y[i]+DY[s[i]];for(int j=0;j<=i;j++)if(x[j]==x[i+1]&&y[j]==y[i+1])return 0;}return 1;}
static uint32_t enc(const int*s){uint32_t c=0;for(int i=0;i<S;i++)c=c*4+s[i];return c;}
int valid_prefix(int n);
static void rec(int n){ if(n==S){ if(nc==cap){cap=cap?cap*2:1<<20;codes=realloc(codes,cap*4);} codes[nc++]=enc(st); return;}
  for(int k=0;k<4;k++){st[n]=k; if(valid_prefix(n)) rec(n+1);} }
int valid_prefix(int n){int x[N],y[N];x[0]=y[0]=0;for(int i=0;i<=n;i++){x[i+1]=x[i]+DX[st[i]];y[i+1]=y[i]+DY[st[i]];for(int j=0;j<=i;j++)if(x[j]==x[i+1]&&y[j]==y[i+1])return 0;}return 1;}
static long find(uint32_t c){long lo=0,hi=nc-1;while(lo<=hi){long m=(lo+hi)/2;if(codes[m]==c)return m;if(codes[m]<c)lo=m+1;else hi=m-1;}return -1;}
int main(){
  rec(0); fprintf(stderr,"oriented conformations %d\n",nc);
  FILE*fc=fopen("codes.bin","wb"); fwrite(codes,4,nc,fc); fclose(fc);
  FILE*fe=fopen("edges.bin","wb"); long ne=0; int s[S],t[S];
  for(long a=0;a<nc;a++){ uint32_t c=codes[a]; for(int i=S-1;i>=0;i--){s[i]=c%4;c/=4;}
    long nb[64]; int m=0;
    #define TRY() do{ if(valid(t)){ long b=find(enc(t)); int dup=0; for(int q=0;q<m;q++) if(nb[q]==b) dup=1; if(b<0){fprintf(stderr,"missing\n");exit(1);} if(!dup&&b!=a) nb[m++]=b; } }while(0)
    for(int k=0;k<4;k++){ if(k==s[0])continue; memcpy(t,s,sizeof s); t[0]=k; TRY(); }          // end move, monomer 0
    for(int k=0;k<4;k++){ if(k==s[S-1])continue; memcpy(t,s,sizeof s); t[S-1]=k; TRY(); }      // end move, monomer 13
    for(int i=0;i+1<S;i++){ if((s[i]-s[i+1]+4)%2==1){ memcpy(t,s,sizeof s); t[i]=s[i+1]; t[i+1]=s[i]; TRY(); } } // corner flip
    for(int i=0;i+2<S;i++){ if(s[i+2]==(s[i]+2)%4 && (s[i]-s[i+1]+4)%2==1){ memcpy(t,s,sizeof s); t[i]=s[i+2]; t[i+2]=s[i]; TRY(); } } // crankshaft
    for(int q=0;q<m;q++){ int32_t e[2]={(int32_t)a,(int32_t)nb[q]}; fwrite(e,4,2,fe); ne++; }
  }
  fclose(fe); fprintf(stderr,"directed edges %ld\n",ne); return 0; }
