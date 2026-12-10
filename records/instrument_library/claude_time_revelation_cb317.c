// CB-317 (Claude). gcc -O3 -o r claude_time_revelation_cb317.c -lm && ./r 4096 1   (seeds 1, 7, 13; about 2 minutes each)
// CB-317 (Claude). Does autonomous time reveal hidden depth? Reciprocal native law on six cells over Z[phi]/9,
// geometry K33 <-> K33' switched when the new slice sums to 0 in Z[phi]/9 (depth-2 trigger).
// All 9^6 depth-2 completions of one depth-1 state (current slice lifted; previous slice fixed) are evolved.
// The observer sees, each step, the geometry bit and the new slice modulo 3. Count distinguishable histories over time.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
static int ADD[81][81],MUL[81][81],RED[81];
static int G[2][6][6];
static int cmp(const void*a,const void*b){uint64_t x=*(uint64_t*)a,y=*(uint64_t*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){
  int T=atoi(argv[1]); unsigned seed=argc>2?atoi(argv[2]):1;
  for(int i=0;i<81;i++)for(int j=0;j<81;j++){int a=i%9,b=i/9,c=j%9,d=j/9; ADD[i][j]=((a+c)%9)+9*((b+d)%9); MUL[i][j]=((a*c+b*d)%9)+9*((a*d+b*c+b*d)%9);}
  for(int i=0;i<81;i++) RED[i]=(i%9)%3+3*((i/9)%3);
  int A[6]={1,1,1,0,0,0},B[6]={1,1,0,1,0,0}; for(int i=0;i<6;i++)for(int j=0;j<6;j++){G[0][i][j]=A[i]!=A[j];G[1][i][j]=B[i]!=B[j];}
  srand(seed); int p0[6],x1[6]; for(int i=0;i<6;i++){int a=rand()%3,b=rand()%3; p0[i]=a+9*b; a=rand()%3;b=rand()%3; x1[i]=a+9*b;}
  int N=531441; uint64_t *h=calloc(N,8),*s=malloc(N*8);
  unsigned char (*P)[6]=malloc(N*6),(*X)[6]=malloc(N*6),*g=calloc(N,1);
  for(int L=0;L<N;L++){int t=L; for(int i=0;i<6;i++){int r=t%9;t/=9; int a=(x1[i]%9)+3*(r/3), b=(x1[i]/9)+3*(r%3); P[L][i]=p0[i]; X[L][i]=a+9*b;}}
  int marks[]={1,2,3,4,6,8,12,16,24,32,48,64,96,128,192,256,384,512,768,1024,1536,2048,3072,4096,6144,8192,0};
  int mi=0; double ln2=0.6931471805599453;
  for(int t=1;t<=T;t++){
    for(int L=0;L<N;L++){ int y[6],sum=0; uint64_t o=g[L];
      for(int i=0;i<6;i++){int S=0; for(int j=0;j<6;j++) if(G[g[L]][i][j]) S=ADD[S][X[L][j]]; y[i]=ADD[P[L][i]][MUL[X[L][i]][ADD[1][S]]]; sum=ADD[sum][y[i]];}
      if(sum==0) g[L]^=1;
      for(int i=0;i<6;i++){P[L][i]=X[L][i]; X[L][i]=y[i]; o=o*9+RED[y[i]];}
      o=o*2+g[L]; h[L]=(h[L]^o)*0x9E3779B97F4A7C15ULL+0x632BE59BD9B4E019ULL; }
    if(marks[mi]&&t==marks[mi]){ memcpy(s,h,N*8); qsort(s,N,8,cmp);
      long cls=0,big=0,run=1; double H=0;
      for(int L=1;L<=N;L++){ if(L<N&&s[L]==s[L-1]) run++; else { cls++; if(run>big)big=run; H-= (double)run/N*log((double)run/N)/ln2; run=1; } }
      printf("t=%5d  classes %7ld  revealed %.4f bits  largest class %ld\n",t,cls,H,big); fflush(stdout); mi++; }
  }
  printf("hidden information at the start: %.4f bits\n", log(531441.0)/ln2); return 0; }
