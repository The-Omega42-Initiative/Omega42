// Metropolis MC (end, corner, crankshaft moves) for 2D HP chain N=14; first-passage time to native.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 14
static int X[N],Y[N]; static int H[N];
static unsigned long long rs=88172645463325252ULL; static inline double U(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)*(1.0/9007199254740992.0);}
static int energy(){int e=0;for(int i=0;i<N;i++)if(H[i])for(int j=i+3;j<N;j++)if(H[j]&&abs(X[i]-X[j])+abs(Y[i]-Y[j])==1)e--;return e;}
static int occ(int x,int y,int skip){for(int i=0;i<N;i++) if(i!=skip&&X[i]==x&&Y[i]==y) return 1; return 0;}
static int nat[N][N]; static int nnat=0;
static int Qn(){int q=0;for(int i=0;i<N;i++)for(int j=i+3;j<N;j++) if(nat[i][j]&&abs(X[i]-X[j])+abs(Y[i]-Y[j])==1) q++; return q;}
static void set_native(const char*m){int dx[4]={1,0,-1,0},dy[4]={0,1,0,-1};X[0]=0;Y[0]=0;X[1]=1;Y[1]=0;for(int i=2;i<N;i++){int d=strchr("RULD",m[i-1])-"RULD";X[i]=X[i-1]+dx[d];Y[i]=Y[i-1]+dy[d];}
 for(int i=0;i<N;i++)for(int j=i+3;j<N;j++){nat[i][j]=abs(X[i]-X[j])+abs(Y[i]-Y[j])==1;nnat+=nat[i][j];}}
static void straight(){for(int i=0;i<N;i++){X[i]=i;Y[i]=0;}}
static int step(double T,int E){
  int i=(int)(U()*N); int ox=X[i],oy=Y[i],nx,ny;
  int ox2=0,oy2=0,j=-1;
  if(i==0||i==N-1){int k=i?N-2:1; int d=(int)(U()*4); int dx[4]={1,0,-1,0},dy[4]={0,1,0,-1}; nx=X[k]+dx[d];ny=Y[k]+dy[d];}
  else { int ax=X[i-1],ay=Y[i-1],bx=X[i+1],by=Y[i+1];
    if(ax!=bx&&ay!=by){ nx=ax+bx-ox; ny=ay+by-oy; } // corner flip
    else if(i+2<N && U()<0.5){ // crankshaft i,i+1 with i-1,i+2 adjacent
      j=i+1; int cx=X[i+2],cy=Y[i+2]; if(abs(ax-cx)+abs(ay-cy)!=1) return E;
      nx=2*ax-ox; ny=2*ay-oy; int nx2=2*cx-X[j],ny2=2*cy-Y[j];
      // reflect across the line a-c: new positions are mirror of old across segment a-c
      if(ax==cx){nx=2*ax-ox;ny=oy;nx2=2*cx-X[j];ny2=Y[j];} else {nx=ox;ny=2*ay-oy;nx2=X[j];ny2=2*cy-Y[j];}
      if(occ(nx,ny,i)||occ(nx2,ny2,j)) return E; ox2=X[j];oy2=Y[j];
      X[i]=nx;Y[i]=ny;X[j]=nx2;Y[j]=ny2; int E2=energy(); if(E2<=E||U()<exp(-(E2-E)/T)) return E2; X[i]=ox;Y[i]=oy;X[j]=ox2;Y[j]=oy2; return E;}
    else return E; }
  if(occ(nx,ny,i)) return E; X[i]=nx;Y[i]=ny; int E2=energy(); if(E2<=E||U()<exp(-(E2-E)/T)) return E2; X[i]=ox;Y[i]=oy; return E;
}
int main(int argc,char**argv){
  const char*seq=argv[1]; const char*nativemoves=argv[2]; int Egs=atoi(argv[3]); int runs=atoi(argv[4]); long maxs=atol(argv[5]);
  for(int i=0;i<N;i++) H[i]=seq[i]=='H';
  set_native(nativemoves);
  double Ts[]={0.15,0.20,0.25,0.30,0.35,0.45,0.60,0.80};
  for(int t=0;t<8;t++){ double T=Ts[t]; double sum=0; int ok=0; double sumlog=0;
    for(int r=0;r<runs;r++){ straight(); int E=energy(); long s=0; int target=(nnat>0&&strcmp(nativemoves,"-"))?0:1;
      while(s<maxs){ E=step(T,E); s++; if(target==0? Qn()==nnat : E==Egs) break; }
      if(s<maxs){ok++;sum+=s;sumlog+=log(s);} }
    // equilibrium native occupancy
    straight(); int E=energy(); long nin=0,tot=0; for(long s=0;s<4000000;s++){E=step(T,E); if(s>200000){tot++; if(Qn()==nnat) nin++;}}
    fflush(stdout);printf("T=%.2f folded %d/%d median-ish geo-mean MFPT=%.3g MC sweeps(steps/N) | P(native)=%.3f\n",T,ok,runs, ok?exp(sumlog/ok)/N:-1.0,(double)nin/tot);
  }
}
