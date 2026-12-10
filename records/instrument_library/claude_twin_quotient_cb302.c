// CB-302 (Claude). Exhaustive 5-cell census. gcc -O3 -o b5 claude_twin_quotient_cb302.c; ./b5 "02,03,04,12,13,14,01" (diamond with a twin triple; about 10 min); ./b5 "02,03,04,12,13,14" (K2,3)
// Exhaustive cycle census, 5 cells over F9 = Z[phi]/3, x_i(t+1) = x_i(t-1) + x_i(t) + sum_{j~i} x_i(t) x_j(t).
// 9^10 = 3,486,784,401 states, one bit each. Usage: ./brute5 EDGES   e.g. "01,02,..."
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int ADD[9][9],MUL[9][9],adj[5][5]; static uint64_t pw[11];
int main(int argc,char**argv){
  for(int i=0;i<9;i++)for(int j=0;j<9;j++){int a=i/3,b=i%3,c=j/3,d=j%3;ADD[i][j]=((a+c)%3)*3+(b+d)%3;MUL[i][j]=((a*c+b*d)%3)*3+(a*d+b*c+b*d)%3;}
  for(char*p=argv[1];*p;){int u=p[0]-'0',v=p[1]-'0';adj[u][v]=adj[v][u]=1;p+=2;if(*p==',')p++;}
  pw[0]=1;for(int i=1;i<=10;i++)pw[i]=pw[i-1]*9; uint64_t N=pw[10];
  uint64_t *seen=calloc(N/64+1,8); if(!seen){puts("no mem");return 1;}
  uint64_t cyc=0,longest=0,big=0;
  for(uint64_t s0=0;s0<N;s0++){ if(seen[s0>>6]>>(s0&63)&1)continue; uint64_t s=s0,L=0;
    do{ seen[s>>6]|=1ULL<<(s&63); int p[5],q[5],n[5]; uint64_t t=s;
      for(int i=0;i<5;i++){p[i]=t%9;t/=9;} for(int i=0;i<5;i++){q[i]=t%9;t/=9;}
      for(int i=0;i<5;i++){int f=0;for(int j=0;j<5;j++)if(adj[i][j])f=ADD[f][MUL[q[i]][q[j]]];n[i]=ADD[ADD[p[i]][q[i]]][f];}
      s=0;for(int i=0;i<5;i++)s+=q[i]*pw[i]+n[i]*pw[i+5]; L++; }while(s!=s0);
    cyc++; if(L>longest)longest=L; if(L>=1000)big++; }
  printf("%s cycles %llu longest %llu cycles>=1000 %llu\n",argv[1],(unsigned long long)cyc,(unsigned long long)longest,(unsigned long long)big); return 0; }
