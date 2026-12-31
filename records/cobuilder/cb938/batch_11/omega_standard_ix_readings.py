"""CB-938 batch 11: ΩSTANDARD IX, readings of 'changes' for the CB676 exchange (second method)."""
def mul(x,y,m): a,b=x; c,d=y; return ((a*c+b*d)%m,(a*d+b*c+b*d)%m)
N=lambda x,m:(x[0]*x[0]+x[0]*x[1]-x[1]*x[1])%m
for k in (1,2,3):
    m=3**k; i2=pow(2,-1,m); R=[(a,b) for a in range(m) for b in range(m)]
    c_state=c_norm=c_X=0
    for x in R:
        for y in R:
            s=((x[0]+y[0])%m,(x[1]+y[1])%m); d=((x[0]-y[0])%m,(x[1]-y[1])%m); pd=mul((1,1),d,m)
            X=(((s[0]+pd[0])*i2)%m,((s[1]+pd[1])*i2)%m); Y=(((s[0]-pd[0])*i2)%m,((s[1]-pd[1])*i2)%m)
            c_state+=(X,Y)!=(x,y); c_norm+= N(X,m)!=N(x,m); c_X+= X!=x
    print(k,'state changed',c_state,'individual norm N(X)!=N(x)',c_norm,'X!=x',c_X)
