// Search for a 48-vertex cubic graph (Hamiltonian cycle + perfect matching) with intact diameter <= 5 and
// diameter <= 6 after deleting any one or two vertices. Score = ordered pairs farther than the limit (0 = found).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#define N 48
typedef uint64_t u64;
static int m[N]; static u64 adj[N];
static uint64_t rs;
static inline uint64_t rnd(){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void build(){ for(int i=0;i<N;i++) adj[i]=(1ULL<<((i+1)%N))|(1ULL<<((i+N-1)%N))|(1ULL<<m[i]); }
static long far_pairs(u64 alive, int limit, long cap){
  long bad=0;
  for(int s=0;s<N;s++){ if(!((alive>>s)&1)) continue;
    u64 seen=1ULL<<s, fr=seen;
    for(int d=0; d<limit && fr; d++){ u64 nx=0, f=fr; while(f){ int v=__builtin_ctzll(f); f&=f-1; nx|=adj[v]; } nx&=alive&~seen; seen|=nx; fr=nx; }
    bad += __builtin_popcountll(alive&~seen); if(bad>cap) return bad; }
  return bad; }
static long score(long cap){
  u64 all=(N==64)?~0ULL:((1ULL<<N)-1);
  long s=4*far_pairs(all,5,cap); if(s>cap) return s;
  for(int a=0;a<N;a++){ s+=far_pairs(all&~(1ULL<<a),6,cap-s); if(s>cap) return s;
    for(int b=a+1;b<N;b++){ s+=far_pairs(all&~(1ULL<<a)&~(1ULL<<b),6,cap-s); if(s>cap) return s; } }
  return s; }
static int okpair(int a,int b){ int d=(a-b+N)%N; return d!=0 && d!=1 && d!=N-1; }
int main(int argc,char**argv){
  int start[N]={16,31,22,40,44,14,29,23,47,38,42,32,21,25,5,37,0,28,41,46,36,12,2,7,45,13,39,33,17,6,35,1,11,27,43,30,20,15,9,26,3,18,10,34,4,24,19,8};
  rs = argc>1 ? strtoull(argv[1],0,10)*2654435761ULL+12345 : 88172645463325252ULL;
  double secs = argc>2 ? atof(argv[2]) : 60; double T0 = argc>3 ? atof(argv[3]) : 3.0;
  for(int i=0;i<N;i++) m[i]=start[i]; build();
  long cur=score(1L<<60), best=cur; int bestm[N]; for(int i=0;i<N;i++) bestm[i]=m[i];
  fprintf(stderr,"seed %s start score %ld\n", argc>1?argv[1]:"0", cur);
  clock_t c0=clock(); long it=0;
  while((double)(clock()-c0)/CLOCKS_PER_SEC < secs && best>0){
    it++; double T = T0*(1.0-((double)(clock()-c0)/CLOCKS_PER_SEC)/secs)+0.05;
    int a=rnd()%N, b=rnd()%N; int c=m[a], d=m[b];
    if(a==b||a==d||b==c) continue;
    int x1,y1,x2,y2; if(rnd()&1){x1=a;y1=b;x2=c;y2=d;} else {x1=a;y1=d;x2=b;y2=c;}
    if(!okpair(x1,y1)||!okpair(x2,y2)) continue;
    int om[4]={m[a],m[b],m[c],m[d]};
    m[x1]=y1;m[y1]=x1;m[x2]=y2;m[y2]=x2; build();
    long cap = cur + (long)(T*20)+1;
    long nw=score(cap);
    if(nw<=cur || (double)(rnd()%1000000)/1e6 < exp((double)(cur-nw)/T)){ cur=nw; if(cur<best){best=cur; for(int i=0;i<N;i++) bestm[i]=m[i]; fprintf(stderr,"it %ld best %ld\n",it,best);} }
    else { m[a]=om[0];m[b]=om[1];m[c]=om[2];m[d]=om[3]; build(); }
  }
  printf("best %ld after %ld iterations\n", best, it);
  printf("p="); for(int i=0;i<N;i++) printf("%d%s",bestm[i],i<N-1?",":"\n");
  return 0; }
