"""Erdos #191 finite shadow.
f(n) = min over 2-colourings of pairs of {2,...,n} of the largest weight
sum_{x in X} 1/log x over monochromatic cliques X (natural log).
Pair {2,3} alone gives f(n) >= 1/log2 + 1/log3 =: T0 for n>=3, and f is
non-decreasing in n (restrict a colouring). We exhibit a colouring of
{2,...,16} with NO monochromatic clique of weight > T0, hence
f(n)=T0 exactly for 3<=n<=16. No claim for n>=17.
Method: MILP (HiGHS via scipy). Binary variable per pair (its colour).
For every inclusion-minimal X with weight(X)>T0, forbid X monochromatic:
1 <= sum of pair-variables inside X <= C(|X|,2)-1. Minimality suffices:
any monochromatic clique of weight>T0 contains a minimal one.
"""
import itertools, json, math, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

N=16
T0=1/math.log(2)+1/math.log(3)
def minimal_forbidden(V,w,T):
    out=[]
    def dfs(start,chosen,weight):
        if weight>T:
            if all(weight-w[x]<=T+1e-12 for x in chosen): out.append(tuple(chosen))
            return
        for i in range(start,len(V)):
            chosen.append(V[i]); dfs(i+1,chosen,weight+w[V[i]]); chosen.pop()
    dfs(0,[],0.0)
    return out
def main():
    V=list(range(2,N+1)); w={x:1/math.log(x) for x in V}
    E=[(a,b) for a,b in itertools.combinations(V,2)]; ei={e:i for i,e in enumerate(E)}
    forb=minimal_forbidden(V,w,T0)
    print(f"n={N} T0={T0:.15f} minimal forbidden cliques={len(forb)}")
    cons=[]
    for X in forb:
        terms=[ei[e] for e in itertools.combinations(X,2)]
        cons.append((terms,1,len(terms)-1))
    nv=len(E); A=lil_matrix((len(cons),nv)); lb=np.empty(len(cons)); ub=np.empty(len(cons))
    for i,(terms,l,u) in enumerate(cons):
        for j in terms: A[i,j]=1
        lb[i],ub[i]=l,u
    t=time.time()
    r=milp(np.zeros(nv),integrality=np.ones(nv),bounds=Bounds(0,1),
           constraints=LinearConstraint(A.tocsr(),lb,ub),options={'time_limit':300})
    print("HiGHS status",r.status,r.message,"t",round(time.time()-t,1))
    assert r.status==0 and r.x is not None
    col={f"{a}-{b}":int(round(r.x[ei[(a,b)]])) for a,b in E}
    out={"n":N,"T0":T0,"T0_expr":"1/log(2)+1/log(3)","forbidden_cliques":len(forb),"colouring":col}
    with open("data/results.json","w") as f: json.dump(out,f,indent=1)
    print("wrote data/results.json")
if __name__=="__main__": main()
