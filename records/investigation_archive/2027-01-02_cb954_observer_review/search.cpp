// Odd lists S(-I) = -S(I): tabu search on (I,|value class|). Prints s(2..m-1) as the paper lists them.
#include <bits/stdc++.h>
using namespace std;
int main(int ac,char**av){int m=atoi(av[1]);double lim=atof(av[2]);mt19937_64 R(atoi(av[3]));int c=(m+1)/2,h=(m-1)/2;auto cl=[&](int x){x=((x%m)+m)%m;return min(x,m-x);};
 vector<int>I;for(int i=1;i<=h;i++)if(i!=cl(c))I.push_back(i);int n=I.size();vector<vector<array<int,4>>>P(n,vector<array<int,4>>(m));vector<vector<char>>ok(n,vector<char>(m,0));
 for(int k=0;k<n;k++)for(int v=1;v<m;v++){P[k][v]={cl(v),cl(2*v+I[k]),cl(v+I[k]),cl(3*v+I[k])};ok[k][v]=P[k][v][0]&&P[k][v][1]&&P[k][v][2]&&P[k][v][3];}
 auto t0=time(0);long total=0;while(time(0)-t0<lim){vector<int>s(n);vector<array<int,4>>C(h+1,array<int,4>{0,0,0,0});int f=0;
  for(int k=0;k<n;k++){do s[k]=1+R()%(m-1);while(!ok[k][s[k]]);for(int q=0;q<4;q++)f+=C[P[k][s[k]][q]][q]++>0;}
  vector<vector<long>>T(n,vector<long>(m,0));int best=f;
  for(long it=1;it<400000&&f;it++,total++){int bd=99,bk=-1,bv=0,cn=0,conf=0;for(int k=0;k<n;k++){auto&o=P[k][s[k]];int g=0;for(int q=0;q<4;q++)if(C[o[q]][q]>1)g++;if(!g)continue;conf++;
    for(int q=0;q<4;q++)C[o[q]][q]--;for(int v=1;v<m;v++)if(ok[k][v]&&v!=s[k]){auto&w=P[k][v];int d=(C[w[0]][0]>0)+(C[w[1]][1]>0)+(C[w[2]][2]>0)+(C[w[3]][3]>0)-g;if(T[k][v]>it&&f+d>=best)continue;if(d<bd)bd=d,cn=1,bk=k,bv=v;else if(d==bd&&R()%++cn==0)bk=k,bv=v;}
    for(int q=0;q<4;q++)C[o[q]][q]++;}
   if(bk<0)continue;for(int q=0;q<4;q++)C[P[bk][s[bk]][q]][q]--;T[bk][s[bk]]=it+R()%10+conf*6/10;s[bk]=bv;for(int q=0;q<4;q++)C[P[bk][bv][q]][q]++;f+=bd;best=min(best,f);}
  if(!f){vector<int>S(m,0);for(int k=0;k<n;k++){S[I[k]]=s[k];S[m-I[k]]=m-s[k];}printf("%d FOUND %lds s",m,(long)(time(0)-t0));for(int i=2;i<m;i++)printf(" %d",S[((i-c)%m+m)%m]);puts("");return 0;}}
 printf("%d none, %ld steps\n",m,total);}
