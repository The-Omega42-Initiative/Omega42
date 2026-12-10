// CB-296 (Claude). Build: gcc -O3 -o geom claude_geometry_cb296.c && ./geom   (about a minute; 43,046,721 states per census)
// Geometry-dependent native interaction. 4 cells over F9 = Z[phi]/3, second-order reversible law:
//   x_i(t+1) = x_i(t-1) + x_i(t) + c * sum_{j ~ i} x_i(t) * x_j(t)     (native bilinear coupling on graph G)
// State = (prev, cur), 9^8 = 43,046,721 states. Cycle census per graph; nulls replace the product by a random symmetric table.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int ADD[9][9], MUL[9][9], TAB[9][9];
static int adj[4][4];
static uint8_t *seen;
static int pw[9];
static void tables(void){ for(int i=0;i<9;i++)for(int j=0;j<9;j++){int a=i/3,b=i%3,c=j/3,d=j%3;
  ADD[i][j]=((a+c)%3)*3+(b+d)%3; MUL[i][j]=((a*c+b*d)%3)*3+(a*d+b*c+b*d)%3;} }
static uint32_t step(uint32_t s, int (*T)[9], int c){
  int p[4],q[4],n[4]; for(int i=0;i<4;i++){p[i]=(s/pw[i])%9; q[i]=(s/pw[i+4])%9;}
  for(int i=0;i<4;i++){int f=0; if(c) for(int j=0;j<4;j++) if(adj[i][j]) f=ADD[f][T[q[i]][q[j]]]; n[i]=ADD[ADD[p[i]][q[i]]][f];}
  uint32_t r=0; for(int i=0;i<4;i++) r+=q[i]*pw[i]+n[i]*pw[i+4]; return r; }
static void census(const char*name,int (*T)[9],int c){
  uint32_t N=43046721u; memset(seen,0,N); long cyc=0; long long longest=0; long long hist_big=0;
  long long lens[64]; int nl=0;
  for(uint32_t s0=0;s0<N;s0++){ if(seen[s0])continue; uint32_t s=s0; long long L=0;
    while(!seen[s]){seen[s]=1;s=step(s,T,c);L++;} cyc++; if(L>longest)longest=L; if(L>=1000)hist_big++;
    if(nl<64 && L>=100000) lens[nl++]=L; }
  printf("%-34s cycles %8ld  longest %10lld  cycles>=1000 %6lld\n",name,cyc,longest,hist_big); fflush(stdout);}
static void graph(const char*g){ memset(adj,0,sizeof adj);
  int e[6][2]; int m=0;
  if(!strcmp(g,"path")){int E[][2]={{0,1},{1,2},{2,3}};m=3;memcpy(e,E,sizeof E);}
  if(!strcmp(g,"ring")){int E[][2]={{0,1},{1,2},{2,3},{3,0}};m=4;memcpy(e,E,sizeof E);}
  if(!strcmp(g,"star")){int E[][2]={{0,1},{0,2},{0,3}};m=3;memcpy(e,E,sizeof E);}
  if(!strcmp(g,"diamond")){int E[][2]={{0,1},{0,2},{0,3},{1,2},{2,3}};m=5;memcpy(e,E,sizeof E);}
  if(!strcmp(g,"paw")){int E[][2]={{0,1},{1,2},{2,0},{0,3}};m=4;memcpy(e,E,sizeof E);}
  if(!strcmp(g,"complete")){int E[][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};m=6;memcpy(e,E,sizeof E);}
  for(int k=0;k<m;k++){adj[e[k][0]][e[k][1]]=adj[e[k][1]][e[k][0]]=1;} }
int main(void){ tables(); pw[0]=1; for(int i=1;i<9;i++)pw[i]=pw[i-1]*9; seen=malloc(43046721u);
  graph("ring"); census("uncoupled (law only)",MUL,0);
  const char*gs[]={"path","ring","star","complete","diamond","paw"};
  for(int g=0;g<6;g++){ graph(gs[g]); char b[64]; sprintf(b,"native product on %s",gs[g]); census(b,MUL,1); }
  srand(7);
  for(int r=0;r<3;r++){ for(int i=0;i<9;i++)for(int j=i;j<9;j++){TAB[i][j]=TAB[j][i]=rand()%9;}
    for(int g=0;g<4;g++){ graph(gs[g]); char b[64]; sprintf(b,"null %d (random table) on %s",r,gs[g]); census(b,TAB,1);} }
  return 0; }
