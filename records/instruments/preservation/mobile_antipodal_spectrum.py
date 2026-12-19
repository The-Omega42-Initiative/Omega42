import numpy as np
for L in [8,24,72,216]:
 j=np.arange(L)
 k=4*np.sin(np.pi*j/L)**2
 a=np.where(j%2,2,k)
 D=(1-(-1.)**(j[:,None]-j[None,:]))/L
 for g in [0,1,4]:
  E=np.array([np.linalg.eigvalsh(np.diag(a+k[(p-j)%L])+g*D)[:2] for p in range(L)])
  print(L,g,E[0,0],np.sort(E.ravel())[1]-E.min(),E[:,0].min(),E[:,0].max(),(E[1,0]+E[-1,0]-2*E[0,0])/(2*np.pi/L)**2)
