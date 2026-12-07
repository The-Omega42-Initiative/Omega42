def N(a,b):return a*a+a*b-b*b
def cone(a,b):return a>0 and N(a,b)>0
def audit():
 count=pos=0
 for a in range(-100,101):
  for b in range(-100,101):
   x,y=a+b,a+2*b
   if N(x,y)!=N(a,b) or cone(a,b)!=cone(x,y):raise ValueError('cone')
   count+=1;pos+=cone(a,b)
 print(count,pos)
if __name__=='__main__':audit()
