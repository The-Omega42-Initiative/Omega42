#!/usr/bin/env python3
"""CB-669: Construct X cubic-ring transport and sourced local U(1) flux.
Requires Python 3 and NumPy. Run: python cb669_construct_3d_mediator.py
All spatial edges and the quadratic gauge action are explicitly CHOSEN.
"""
import json
import math
import numpy as np

def one_depth(q):
    assert q in (9,27,81)
    t=np.arange(q,dtype=float)
    one=4*np.sin(np.pi*t/q)**2
    symbol=one[:,None,None]+one[None,:,None]+one[None,None,:]
    mask=symbol>1e-12
    gap=float(one[1])
    assert abs(float(symbol[mask].min())-gap)<1e-11
    reciprocal=np.zeros_like(symbol)
    reciprocal[mask]=1/symbol[mask]
    green=np.fft.ifftn(reciprocal).real
    residue=6*green.copy()
    for axis in range(3):
        residue-=np.roll(green,1,axis)+np.roll(green,-1,axis)
    expected=np.full(green.shape,-1/q**3)
    expected[0,0,0]+=1
    max_green_error=float(np.max(np.abs(residue-expected)))
    assert max_green_error<1e-11
    distances=np.minimum(np.arange(q),q-np.arange(q))
    local=(distances[:,None,None]+distances[None,:,None]+distances[None,None,:])
    balls=[int(np.count_nonzero(local<=r)) for r in range(4)]
    assert balls==[1,7,25,63]
    # Chosen gauge action E=1/2 ||dA||^2 - <J,A>.
    # Prescribed divergence-free current J_x(y)=gap*sin(2 pi y/q).
    # Its stationary solution in a fixed gauge is A_x(y)=sin(2 pi y/q).
    a=np.sin(2*np.pi*t/q)
    flux=a-np.roll(a,-1)  # F_xy=Dx A_y - Dy A_x
    current=flux-np.roll(flux,1)  # (d*F)_x
    max_source_error=float(np.max(np.abs(current-gap*a)))
    assert max_source_error<1e-11
    assert abs(float(np.sum(current)))<1e-10
    # Two paths around a unit plaquette: equal endpoints, invariant ratio.
    theta=float(flux[0])
    path_x_then_y=np.exp(1j*a[0])
    path_y_then_x=np.exp(1j*a[1])
    ratio=path_x_then_y/path_y_then_x
    assert abs(ratio-np.exp(1j*theta))<1e-12
    phases=np.exp(1j*np.array([0.17,0.62,-0.44,1.23]))
    g00,g10,g01,g11=phases
    edge_x0=g10*path_x_then_y*np.conj(g00)
    edge_y1=g11*np.conj(g10)
    edge_y0=g01*np.conj(g00)
    edge_x1=g11*path_y_then_x*np.conj(g01)
    transformed=(edge_y1*edge_x0)/(edge_x1*edge_y0)
    assert abs(transformed-ratio)<1e-12
    return {
       "q":q,"vertices":q**3,"ball_volumes_r0_to_3":balls,
       "spectral_gap":gap,"green_origin":float(green[0,0,0]),
       "green_on_axis":{str(r):float(green[r,0,0]) for r in (1,2,3,4,6,8) if r<q//2},
       "green_max_residual":max_green_error,
       "conserved_current_max_residual":max_source_error,
       "plaquette_flux_at_y0":theta,
       "receiver_I0":float((1+math.cos(theta))/2),
       "receiver_I90":float((1+math.sin(theta))/2),
       "gauge_ratio_max_error":float(abs(transformed-ratio))
    }

def main():
    # t^3-t+1 has no roots modulo 3, so degree 3 over F3.
    assert all((t**3-t+1)%3 != 0 for t in range(3))
    outputs=[one_depth(q) for q in (9,27,81)]
    print(json.dumps({"classification":"CB-669 EXECUTED local candidate",
       "finite_depths":outputs,
       "facts":["rank-three free module (Z/3^k)^3",
         "chosen six-neighbor graph, not a full AGL(1,27) invariant",
         "mod-9 729 states NOT additive-isomorphic to F729",
         "local U(1) flux is gauge-invariant and current-sourced only under chosen action",
         "no derived gravitational spacetime curvature or matter law"]},indent=2))

if __name__=="__main__":
    main()
