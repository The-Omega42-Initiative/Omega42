import numpy as np
for n in (8,24):
    U=np.roll(np.eye(n),1,axis=0)
    theta=2*np.pi*np.fft.fftfreq(n)
    F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
    H=(F*theta)@F.conj().T
    V=(F*np.exp(-1j*theta))@F.conj().T
    err=np.max(np.abs(V-U))
    anti=abs(H[n//2,0])
    if err>1e-12 or abs(anti-np.pi/n)>1e-12:raise RuntimeError((n,err,anti))
    # Every logarithm commuting with U has integer branch shifts.
    # Opposite-site Fourier coefficient has odd numerator in units pi/n.
    print(n,'shift error',err,'antipode coefficient',anti,'range',n//2)
    p=np.zeros(n);p[0]=1
    for t in range(n):
        p=np.roll(p,1)
        if np.count_nonzero(p)!=1:raise RuntimeError('entropy')
    if p[0]!=1:raise RuntimeError('closure')
