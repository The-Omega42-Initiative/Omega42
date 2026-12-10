// CB-308 (Claude). Unified law: native field, product interaction, reciprocal geometry K33 <-> K33+(3,4). gcc -O3 -o u claude_unified_law_cb308.c; ./u 10000000
// Does reciprocal field-geometry feedback alone create complexity? 6 cells over F9, graph bit g.
// y = p + F_g(x), F_g(x)_i = x_i (1 + sum_{j ~g i} x_j); g' = g XOR [sum_i y_i == 0]  (CB-300 rule, reversible).
// Return time from 12 seeded states, capped at CAP steps.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int ADD[9][9],MUL[9][9];
static int G[3][6][6];
static void bip(int k,int a,int b,int c){int A[6]={0};A[a]=A[b]=A[c]=1;for(int i=0;i<6;i++)for(int j=0;j<6;j++)G[k][i][j]=(A[i]!=A[j]);}
static void prism(int k){memset(G[k],0,sizeof G[k]);int E[9][2]={{0,1},{1,2},{2,0},{3,4},{4,5},{5,3},{0,3},{1,4},{2,5}};for(int e=0;e<9;e++)G[k][E[e][0]][E[e][1]]=G[k][E[e][1]][E[e][0]]=1;}
typedef struct{unsigned char p[6],x[6],g;}S;
static void step(S*s,int ga,int gb,int recip){ int gr = s->g? gb: ga; unsigned char y[6]; int sum=0;
  for(int i=0;i<6;i++){int t=0;for(int j=0;j<6;j++)if(G[gr][i][j])t=ADD[t][s->x[j]];
    int one=3; /* code of 1 is (1,0) -> 1*3+0 = 3 */ int coef=ADD[one][t]; y[i]=ADD[s->p[i]][MUL[s->x[i]][coef]]; sum=ADD[sum][y[i]];}
  if(recip && sum==0) s->g^=1; memcpy(s->p,s->x,6); memcpy(s->x,y,6);}
int main(int argc,char**argv){ long CAP=atol(argv[1]);
  for(int i=0;i<9;i++)for(int j=0;j<9;j++){int a=i/3,b=i%3,c=j/3,d=j%3;ADD[i][j]=((a+c)%3)*3+(b+d)%3;MUL[i][j]=((a*c+b*d)%3)*3+(a*d+b*c+b*d)%3;}
  bip(0,0,1,2); prism(1); bip(2,0,1,3); memcpy(G[1],G[0],sizeof G[0]); G[1][3][4]=G[1][4][3]=1; /* slot 1: K33 + edge (3,4) */
  struct{const char*n;int ga,gb,r;} R[]={{"fixed K33",0,0,0},{"fixed K33'",2,2,0},{"fixed K33+(3,4)",1,1,0},{"reciprocal K33<->K33+(3,4)",0,1,1},{"reciprocal K33<->K33'",0,2,1}};
  for(int r=0;r<5;r++){ srand(2026); printf("%-26s",R[r].n);
    for(int k=0;k<12;k++){ S s0; for(int i=0;i<6;i++){s0.p[i]=rand()%9;s0.x[i]=rand()%9;} s0.g=0; S s=s0; long t=0;
      do{ step(&s,R[r].ga,R[r].gb,R[r].r); t++; }while(t<CAP && memcmp(&s,&s0,sizeof s));
      if(t>=CAP && memcmp(&s,&s0,sizeof s)) printf(" >%ldM",CAP/1000000); else printf(" %ld",t); }
    printf("\n"); fflush(stdout);} return 0;}
