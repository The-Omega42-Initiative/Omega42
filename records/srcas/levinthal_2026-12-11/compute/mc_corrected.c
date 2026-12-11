// Corrected Metropolis Monte Carlo for the 14-mer HP chain (CB-375, after the CB-373 review of mc.c):
//  (1) crankshaft moves are tried on U-shapes (in mc.c the corner test came first, so the crankshaft branch was never reached);
//  (2) first-passage times are reported as the arithmetic mean over all runs with the censored runs counted, and the median;
//  (3) occupancy is labelled FINITE-TIME: it is an equilibrium estimate only where it agrees with the exact value (exact_eq.py).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 14
static int X[N],Y[N],H[N],nat[N][N],nnat;
static unsigned long long rs=88172645463325252ULL; static inline double U(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)*(1.0/9007199254740992.0);}
static int energy(){int e=0;for(int i=0;i<N;i++)if(H[i])for(int j=i+3;j<N;j++)if(H[j]&&abs(X[i]-X[j])+abs(Y[i]-Y[j])==1)e--;return e;}
static int occ(int x,int y,int s1,int s2){for(int i=0;i<N;i++) if(i!=s1&&i!=s2&&X[i]==x&&Y[i]==y) return 1; return 0;}
static int Qn(){int q=0;for(int i=0;i<N;i++)for(int j=i+3;j<N;j++) if(nat[i][j]&&abs(X[i]-X[j])+abs(Y[i]-Y[j])==1) q++; return q;}
static void straight(){for(int i=0;i<N;i++){X[i]=i;Y[i]=0;}}
static int accept(int E2,int E,double T){return E2<=E||U()<exp(-(E2-E)/T);}
static int step(double T,int E){
  int i=(int)(U()*N);
  if(i==0||i==N-1){ int k=i?N-2:1, d=(int)(U()*4); int dx[4]={1,0,-1,0},dy[4]={0,1,0,-1};
    int nx=X[k]+dx[d],ny=Y[k]+dy[d]; if(occ(nx,ny,i,-1)) return E; int ox=X[i],oy=Y[i]; X[i]=nx;Y[i]=ny; int E2=energy(); if(accept(E2,E,T)) return E2; X[i]=ox;Y[i]=oy; return E; }
  // crankshaft on (i, i+1) when i-1, i, i+1, i+2 form a U: i-1 and i+2 adjacent, i and i+1 on one side
  if(i+2<N && U()<0.5 && abs(X[i-1]-X[i+2])+abs(Y[i-1]-Y[i+2])==1 && abs(X[i]-X[i+1])+abs(Y[i]-Y[i+1])==1){
    int j=i+1, ax=X[i-1],ay=Y[i-1]; int vx=X[i]-ax, vy=Y[i]-ay;  // the arm direction, perpendicular to the base
    int nx=ax-vx, ny=ay-vy, nx2=X[i+2]-vx, ny2=Y[i+2]-vy;
    if(occ(nx,ny,i,j)||occ(nx2,ny2,i,j)) return E;
    int ox=X[i],oy=Y[i],ox2=X[j],oy2=Y[j]; X[i]=nx;Y[i]=ny;X[j]=nx2;Y[j]=ny2; int E2=energy(); if(accept(E2,E,T)) return E2;
    X[i]=ox;Y[i]=oy;X[j]=ox2;Y[j]=oy2; return E; }
  int ax=X[i-1],ay=Y[i-1],bx=X[i+1],by=Y[i+1];
  if(ax!=bx&&ay!=by){ int nx=ax+bx-X[i], ny=ay+by-Y[i]; if(occ(nx,ny,i,-1)) return E; int ox=X[i],oy=Y[i]; X[i]=nx;Y[i]=ny; int E2=energy(); if(accept(E2,E,T)) return E2; X[i]=ox;Y[i]=oy; }
  return E;
}
static int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){
  const char*seq=argv[1],*nm=argv[2]; int runs=atoi(argv[3]); long maxs=atol(argv[4]); long eq=atol(argv[5]);
  for(int i=0;i<N;i++) H[i]=seq[i]=='H';
  {int dx[4]={1,0,-1,0},dy[4]={0,1,0,-1};X[0]=0;Y[0]=0;X[1]=1;Y[1]=0;for(int i=2;i<N;i++){int d=strchr("RULD",nm[i-1])-"RULD";X[i]=X[i-1]+dx[d];Y[i]=Y[i-1]+dy[d];}
   for(int i=0;i<N;i++)for(int j=i+3;j<N;j++){nat[i][j]=abs(X[i]-X[j])+abs(Y[i]-Y[j])==1;nnat+=nat[i][j];}}
  double Ts[]={0.15,0.20,0.25,0.30,0.35,0.45,0.60,0.80};
  printf("{\n");
  for(int t=0;t<8;t++){ double T=Ts[t]; double *fp=malloc(runs*sizeof(double)); int ok=0; double sum=0;
    for(int r=0;r<runs;r++){ straight(); int E=energy(); long s=0; while(s<maxs){E=step(T,E);s++; if(Qn()==nnat) break;}
      fp[r]=(double)s/N; sum+=fp[r]; if(s<maxs) ok++; }
    qsort(fp,runs,sizeof(double),cmp);
    straight(); int E=energy(); long nin=0,tot=0; for(long s=0;s<eq;s++){E=step(T,E); if(s>eq/10){tot++; if(Qn()==nnat) nin++;}}
    printf(" \"%.2f\": {\"folded\": %d, \"runs\": %d, \"mean_first_passage_sweeps_censored_at_cap\": %.4g, \"median_sweeps\": %.4g, \"censored\": %d, \"finite_time_native_occupancy\": %.4f}%s\n",
      T,ok,runs,sum/runs,fp[runs/2],runs-ok,(double)nin/tot,t<7?",":"");
    free(fp); fflush(stdout); }
  printf("}\n"); return 0; }
