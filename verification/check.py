"""Check the scheduling lemma against exhaustive packet matching."""
from itertools import product,permutations
from math import log,exp
from scipy.optimize import minimize_scalar
for L in (1,2,3):
    for bits in product((0,1),repeat=5):
        arrivals=[j for j,v in enumerate(bits) if v]
        for wanted in product((0,1),repeat=5):
            slots=[j for j,v in enumerate(wanted) if v]
            feasible=any(all(0<=t-u<L for t,u in zip(slots,seq)) for seq in permutations(arrivals,len(slots)))
            buf=[]; served=0
            for t,v in enumerate(bits):
                buf=[u for u in buf if t-u<L]
                if v: buf.append(t)
                if wanted[t] and buf: buf.pop(0); served+=1
            assert feasible==(served==len(slots))
            if not feasible:
                assert any(sum(i-L+1<=u<=j for u in arrivals)<sum(wanted[i:j+1])
                           for j in slots for i in slots if i<=j)
for p in (.25,.65):
    for f in (.2,.5,.9):
        a=-f*log(1-p)
        r=a/log(p/(exp(-a)-1+p))
        def charge(s):
            x=r*s/(1+s)
            return (1+s)*(x*log(x/p)+(1-x)*log((1-x)/(1-p)))
        v=minimize_scalar(charge,bounds=(1e-6,1e4),method='bounded')
        assert abs(v.fun-a)<1e-7 and 0<r<p
print('All short schedules and interior rate tangencies passed.')
