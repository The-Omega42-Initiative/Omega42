// CB-313 (Claude). Hidden depth and differentiation. gcc -O3 -o h claude_hidden_depth_cb313.c && ./h   (about 2 seconds)
// Hidden depth and differentiation (CB-313). Six cells, all equal modulo 3 (perfect symmetry at depth 1).
// Their depth-2 lifts x_i = v + 3 t_i in Z[phi]/9, t_i in (Z/3)^2: 9^6 = 531,441 lifts per v.
// Equivariant selection: score(H, x) = sum over edges (u, w) of H of c(x_u) c(x_w), c(a + b phi) = a + 9 b (0..80);
// move from K3,3 to the cubic graph with the unique maximum score if it is not K3,3 itself; otherwise stay.
// Counts lifts that differentiate (select a prism) although the depth-1 view is perfectly symmetric.
#include <stdio.h>
int E[70][9][2], NG=0, isK33[70];
int main(void){
  int P[15][2],n=0; for(int i=0;i<6;i++)for(int j=i+1;j<6;j++){P[n][0]=i;P[n][1]=j;n++;}
  for(int m=0;m<(1<<15);m++){ if(__builtin_popcount(m)!=9)continue; int d[6]={0},k=0,e[9][2];
    for(int b=0;b<15;b++) if(m>>b&1){d[P[b][0]]++;d[P[b][1]]++;e[k][0]=P[b][0];e[k][1]=P[b][1];k++;}
    int ok=1; for(int i=0;i<6;i++) if(d[i]!=3) ok=0; if(!ok) continue;
    int tri=0; int A[6][6]={{0}}; for(int q=0;q<9;q++){A[e[q][0]][e[q][1]]=A[e[q][1]][e[q][0]]=1;}
    for(int a=0;a<6;a++)for(int b=a+1;b<6;b++)for(int c=b+1;c<6;c++) if(A[a][b]&&A[b][c]&&A[a][c]) tri++;
    for(int q=0;q<9;q++){E[NG][q][0]=e[q][0];E[NG][q][1]=e[q][1];} isK33[NG]=(tri==0); NG++; }
  // the starting K3,3: bipartition {0,1,2}|{3,4,5}
  int start=-1; for(int g=0;g<NG;g++){int ok=1; for(int q=0;q<9;q++){int u=E[g][q][0],w=E[g][q][1]; if((u<3)==(w<3)) ok=0;} if(ok) start=g;}
  printf("cubic graphs %d, start K33 index %d\n",NG,start);
  long tot_all=0, diff_all=0, sym_diff=0;
  for(int a=0;a<3;a++)for(int b=0;b<3;b++){ if(!a&&!b) continue;   // v = a + b phi, nonzero at depth 1
    long diff=0,tot=0;
    for(int L=0;L<531441;L++){ int t=L,c[6]; for(int i=0;i<6;i++){int r=t%9;t/=9; int A_=(a+3*(r/3))%9,B_=(b+3*(r%3))%9; c[i]=A_+9*B_;}
      long best=-1; int arg=-1, ties=0;
      for(int g=0;g<NG;g++){ long s=0; for(int q=0;q<9;q++) s+=(long)c[E[g][q][0]]*c[E[g][q][1]];
        if(s>best){best=s;arg=g;ties=1;} else if(s==best) ties++; }
      int moved = (ties==1 && arg!=start && !isK33[arg]);
      tot++; diff+=moved;
      int symm=1; for(int i=1;i<6;i++) if(c[i]!=c[0]) symm=0; if(symm && moved) sym_diff++; }
    printf("depth-1 value (%d,%d): %ld of %ld hidden lifts differentiate into a prism (%.2f%%)\n",a,b,diff,tot,100.0*diff/tot);
    tot_all+=tot; diff_all+=diff; }
  printf("all: %ld of %ld (%.2f%%); fully symmetric lifts that differentiate: %ld (obstruction holds)\n",diff_all,tot_all,100.0*diff_all/tot_all,sym_diff);
  return 0; }
