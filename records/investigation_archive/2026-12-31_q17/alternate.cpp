// Independent finite enumeration. Digits in F9 are a+3b for a+b phi.
#include <iostream>
#include <vector>
#include <map>
#include <string>
using namespace std;
int plus9(int a,int b){return (a%3+b%3)%3+3*((a/3+b/3)%3);}
int mult(int x,int y){int a=x%3,b=x/3,c=y%3,d=y/3;return (a*c+b*d)%3+3*((a*d+b*c+b*d)%3);}
int main(){
for(auto [n,s]:vector<pair<int,string>>{{2,"01"},{3,"011220"},{4,""},{4,"01122330"},{4,"010203"},{4,"0102031213"},{4,"011223"},{4,"010203121323"},{4,"01122023"}}){
 int N=1;for(int i=0;i<n;i++)N*=9;
 vector<int> kick(N);vector<unsigned char> visited(N*N);
 for(int x=0;x<N;x++){
 int a[4],b[4]={};int v=x;
 for(int i=0;i<n;i++){a[i]=v%9;v/=9;}
 for(int j=0;j<(int)s.size();j+=2){
 int u=s[j]-48,w=s[j+1]-48,t=mult(a[u],a[w]);
 b[u]=plus9(b[u],t);b[w]=plus9(b[w],t);}
 if(false)for(int i=0;i<n;i++)b[i]=mult(a[(i+n-1)%n],a[(i+1)%n]);
 for(int i=n-1;i>=0;i--)kick[x]=9*kick[x]+plus9(a[i],b[i]);}
 vector<unsigned short> add(N*N);
 for(int i=0;i<N*N;i++){
 int x=i/N,y=i%N,h=0;
 for(int j=1;j<N;j*=9){h+=j*plus9(x%9,y%9);x/=9;y/=9;}
 add[i]=h;}
 int c=0,m=0,k=0;map<int,int> hist;
 for(int i=0;i<N*N;i++)if(!visited[i]){
 int j=i,l=0;do{
 if(visited[j])return 2;
 visited[j]=1;l++;int y=j%N;j=y*N+add[j/N*N+kick[y]];
 }while(j!=i);m=max(m,l);c++;k+=l>=1000;hist[l]++;}
 cout<<n<<" edges "<<s<<" cycles "<<c<<" max "<<m<<" >=1000 "<<k<<endl;}}
