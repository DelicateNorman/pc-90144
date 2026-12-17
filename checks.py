"""Integer checks of thresholds and rational witness families, not a theorem checker."""
from math import isqrt
from functools import lru_cache
import sys

def cap(d,n):
    scale=n&-n
    b=n//scale
    return d+scale*(isqrt(d*d+2*d*b)-d+1)-1

@lru_cache(None)
def by_faces(d,n,r):
    # Recursively test the minimum face dimensions directly at each split.
    if r<=d:return True
    if n==1:return False
    if n%2==0:
        t=d
        while max(0,2*(t+1)-r)**2-d*d < 2:t+=1
        return by_faces(d,n//2,t)
    p=next(a for a in range(2,n+1) if n%a==0)
    t=d
    while p*(t+1)**2-r*r-(p-1)*d*d < p:t+=1
    return by_faces(d,n//p,t)

def ranges():
    count=0;failed_extra=0
    for d in range(2,51):
        for n in range(1,129):
            base=isqrt(d*d+2*d*n)
            improved=cap(d,n)
            # Check each positive rank at both cutoffs and immediately below them.
            for r in {base,base-1,improved,improved-1}:
                assert by_faces(d,n,r),(d,n,r)
                count+=1
            if n&(n-1)==0:
                assert improved==d+n-1
                assert not by_faces(d,n,improved+1)
                failed_extra+=1
        for s in range(1,1025):
            k=1<<s.bit_length()
            assert k//2<=s<k<=2*s
            assert by_faces(d,k,d+s)
            assert not by_faces(d,k//2,d+s)
    print('integer ranks covered:',count,'dyadic one-rank overextensions blocked:',failed_extra)
    print('dyadic counts checked:',49*1024)
    assert cap(3,3)==5 and not by_faces(3,3,6)
    print('qutrit rank six not certified')

def samples(proposal=None):
    from sympy import Matrix, eye, zeros
    for n in (3,4,5,6,8):
        r=cap(3,n)
        vec=[]
        for h in range(r):
            # Vectorized signed isometries with pairwise disjoint shifts,
            # and a single column sign flip on the second visit to a shift.
            v=zeros(3*n,1)
            for j in range(3):
                v[j*n+(h+j)%n]=(-1 if j==0 and h>=n else 1)
            vec.append(v)
        assert Matrix.hstack(*vec).rank()==r
        blocks=[v*v.T for v in vec]
        for b in blocks:
            marg=Matrix(3,3,lambda i,j:sum(b[i*n+x,j*n+x] for x in range(n)))
            assert marg==eye(3)
        parts=[];weights=[0]*r
        for j in range(n):
            a=1+(2*j)%(r-1);b=1+(2*j+1)%(r-1)
            parts.append((20*blocks[0]+2*blocks[a]+blocks[b])/23)
            weights[0]+=20;weights[a]+=2;weights[b]+=1
        target=sum((w*B for w,B in zip(weights,blocks)),zeros(n*3))/(23*n)
        assert min(weights)>0 and sum(weights)==23*n
        assert target==sum(parts,zeros(3*n))/n
        assert target.rank()==r and all(X.rank()==3 for X in parts)
        # Test on |0,1>-|1,0> after partial transpose of the output.
        q=target[1,1]+target[n,n]-target[0,n+1]-target[n+1,0]
        assert q<0
        print('n',n,'rank',r,'NPT form',q,'exact mean and summand ranks OK')

        if proposal is not None:
            import numpy as np
            C=np.array(target,dtype=complex)
            v=[np.array(x,dtype=complex) for x in parts]
            test=lambda z:proposal(C,z,3,n)[0]
            assert test(v)
            assert not test([C]*n)                         # rank
            assert not test([v[0],*v])                     # wrong count
            assert not test([v[1],*v[1:]])                 # wrong mean
            assert not test([2*v[0],*v[1:]])               # marginal
            print('proposal verifier: valid accepted, four controls rejected')

def load(path):
    from pathlib import Path
    import hashlib,runpy
    if hashlib.sha256(Path(path).read_bytes()).hexdigest()!='bd33df49a462a4811c2896ab93fdb505127475925cbef5542c925178d23b0a8d':
        raise ValueError('expected proposal verifier at a45bf144')
    return runpy.run_path(path)['check_strong_ra_decomposition']

if __name__=='__main__':
    if not __debug__:raise ValueError('enable assertions')
    if len(sys.argv)>2:raise ValueError('usage: checks.py [path-to-proposal-verifier]')
    ranges()
    samples(load(sys.argv[1]) if len(sys.argv)==2 else None)
