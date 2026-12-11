#include <math.h>
// Exhaustive 2D square-lattice HP model, N=14: every SAW (symmetry-reduced), every sequence.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define N 14
typedef unsigned __int128 u128;
static int pidx[N][N]; static int npairs=0;
static u128 *cm; static int ncm=0, cap=0; static char (*moves)[N];
static int X[N],Y[N]; static char mv[N];
static int occ(int x,int y,int n){for(int i=0;i<n;i++) if(X[i]==x&&Y[i]==y) return 1; return 0;}
static int dx[4]={1,0,-1,0},dy[4]={0,1,0,-1};
static void rec(int n,int turned){
  if(n==N){ u128 m=0; for(int i=0;i<N;i++)for(int j=i+3;j<N;j++){int d=abs(X[i]-X[j])+abs(Y[i]-Y[j]); if(d==1) m|=((u128)1)<<pidx[i][j];}
    if(ncm==cap){cap=cap?cap*2:1<<16; cm=realloc(cm,cap*sizeof(u128)); moves=realloc(moves,cap*N);} cm[ncm]=m; memcpy(moves[ncm],mv,N); ncm++; return;}
  for(int d=0;d<4;d++){ if(!turned && d==3) continue; // first turn must be up (reflection symmetry)
    int x=X[n-1]+dx[d],y=Y[n-1]+dy[d]; if(occ(x,y,n)) continue; X[n]=x;Y[n]=y; mv[n]=d; rec(n+1, turned|| d==1);}
}
int main(){
  for(int i=0;i<N;i++)for(int j=i+3;j<N;j++){ if((j-i)%2==1) pidx[i][j]=npairs++; else pidx[i][j]=-1;} // only odd separation can touch on square lattice
  // fix pidx -1 never used for contacts (parity)
  X[0]=0;Y[0]=0;X[1]=1;Y[1]=0; mv[1]=0; rec(2,0);
  fprintf(stderr,"conformations=%d pairs=%d\n",ncm,npairs);
  int S=1<<N; int *gsconf=malloc(S*sizeof(int)); int *gsE=malloc(S*sizeof(int)); int *gap=malloc(S*sizeof(int));
  int *des=calloc(ncm,sizeof(int)); long ndes=0;
  for(int s=0;s<S;s++){ u128 sm=0; for(int i=0;i<N;i++)for(int j=i+3;j<N;j++) if(pidx[i][j]>=0 && ((s>>i)&1)&&((s>>j)&1)) sm|=((u128)1)<<pidx[i][j];
    int best=1,cnt=0,bi=-1,second=1;
    for(int c=0;c<ncm;c++){ u128 v=cm[c]&sm; int e=-(__builtin_popcountll((uint64_t)v)+__builtin_popcountll((uint64_t)(v>>64)));
      if(e<best){second=best;best=e;cnt=1;bi=c;} else if(e==best) cnt++; else if(e<second) second=e; }
    gsE[s]=best; if(cnt==1 && best<0){gsconf[s]=bi; des[bi]++; ndes++; gap[s]=second-best;} else {gsconf[s]=-1; gap[s]=0;}
  }
  printf("N=%d conformations(sym-reduced)=%d sequences=%d designable(unique GS)=%ld (%.2f%%)\n",N,ncm,S,ndes,100.0*ndes/S);
  int nstruct=0,maxd=0,maxc=-1; long hist[64]={0};
  for(int c=0;c<ncm;c++){ if(des[c]>0) nstruct++; if(des[c]>maxd){maxd=des[c];maxc=c;} int b=des[c]<63?des[c]:63; hist[b]++; }
  printf("structures that are unique GS of >=1 sequence: %d (%.2f%% of conformations)\n",nstruct,100.0*nstruct/ncm);
  printf("max designability Ns=%d at conformation %d; moves:",maxd,maxc); for(int i=1;i<N;i++) printf("%c","RULD"[moves[maxc][i]]); printf("\n");
  printf("designability histogram Ns:count -> "); for(int b=1;b<64;b++) if(hist[b]) printf("%d:%ld ",b,hist[b]); printf("\n");
  // top designing sequence for maxc with largest gap
  int bs=-1,bg=-1; double meangap_top=0; int ntop=0; double meangap_all=0; 
  for(int s=0;s<S;s++){ if(gsconf[s]>=0){ meangap_all+=gap[s]; if(gsconf[s]==maxc){ meangap_top+=gap[s]; ntop++; if(gap[s]>bg){bg=gap[s];bs=s;} } } }
  printf("mean gap: highly designable structure %.3f vs all designable %.3f\n",meangap_top/ntop,meangap_all/ndes);
  printf("best sequence for it: "); for(int i=0;i<N;i++) printf("%c",(bs>>i)&1?'H':'P'); printf(" E_native=%d gap=%d\n",gsE[bs],bg);
  // funnel profile: for bs, energy vs Q (fraction of native contacts) over all conformations
  u128 nat=cm[maxc]; int nn=__builtin_popcountll((uint64_t)nat)+__builtin_popcountll((uint64_t)(nat>>64));
  u128 sm=0; for(int i=0;i<N;i++)for(int j=i+3;j<N;j++) if(pidx[i][j]>=0 && ((bs>>i)&1)&&((bs>>j)&1)) sm|=((u128)1)<<pidx[i][j];
  int seqs[2]={bs,0}; // compare with a random sequence of same composition that is non-designing
  int comp=__builtin_popcount(bs); srand(7); int rs; do{ rs=0; int k=0; while(k<comp){int p=rand()%N; if(!((rs>>p)&1)){rs|=1<<p;k++;}} }while(gsconf[rs]>=0); seqs[1]=rs;
  for(int q=0;q<2;q++){ int s=seqs[q]; u128 m2=0; for(int i=0;i<N;i++)for(int j=i+3;j<N;j++) if(pidx[i][j]>=0 && ((s>>i)&1)&&((s>>j)&1)) m2|=((u128)1)<<pidx[i][j];
    double sumE[64]={0}; long cnt[64]={0}; int minE[64]; for(int k=0;k<64;k++)minE[k]=1;
    double sx=0,sy=0,sxx=0,syy=0,sxy=0; long n=0;
    for(int c=0;c<ncm;c++){ u128 ov=cm[c]&nat; int qn=__builtin_popcountll((uint64_t)ov)+__builtin_popcountll((uint64_t)(ov>>64)); u128 v=cm[c]&m2; int e=-(__builtin_popcountll((uint64_t)v)+__builtin_popcountll((uint64_t)(v>>64)));
      sumE[qn]+=e; cnt[qn]++; if(e<minE[qn])minE[qn]=e; double Q=(double)qn/nn; sx+=Q;sy+=e;sxx+=Q*Q;syy+=(double)e*e;sxy+=Q*e;n++; }
    double r=(sxy/n-sx/n*sy/n)/sqrt((sxx/n-sx*sx/n/n)*(syy/n-sy*sy/n/n));
    printf("%s seq ",q?"random(non-designing)":"designed"); for(int i=0;i<N;i++) printf("%c",(s>>i)&1?'H':'P'); printf(" GS E=%d unique=%s corr(E,Q)=%.3f\n  Q:count:<E>:minE  ",gsE[s],gsconf[s]>=0?"yes":"no",r);
    for(int k=0;k<=nn;k++) if(cnt[k]) printf("%d/%d:%ld:%.2f:%d  ",k,nn,cnt[k],sumE[k]/cnt[k],minE[k]); printf("\n"); }
  return 0;}
