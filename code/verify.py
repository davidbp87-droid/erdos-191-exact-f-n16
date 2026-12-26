"""Stdlib-only verification from the definition:
- brute force over ALL subsets X of {2..16}: if X monochromatic, check
  weight(X) <= T0 (with the pair {2,3} attaining T0, so max = T0);
- hence f(16)<=T0; pair {2,3} gives f(n)>=T0 for n>=3; monotonicity of f
  (restriction) gives f(n)=T0 for 3<=n<=16. These last two steps are
  elementary arguments stated in README, not computation.
- negative controls: flipping all colours of pairs inside {2,3,4} to one
  colour must be detected; a wrong threshold must be rejected.
"""
import itertools, json, math
def max_mono(col,n):
    V=list(range(2,n+1)); w={x:1/math.log(x) for x in V}
    best=0.0; bx=None
    for mask in range(1<<len(V)):
        X=[V[i] for i in range(len(V)) if mask>>i&1]
        if len(X)>=2:
            cs={col[f"{a}-{b}"] for a,b in itertools.combinations(X,2)}
            if len(cs)>1: continue
        wt=sum(w[x] for x in X)
        if wt>best: best,bx=wt,X
    return best,bx
def main():
    data=json.load(open("data/results.json")); col=data["colouring"]; n=data["n"]
    T0=1/math.log(2)+1/math.log(3)
    assert abs(data["T0"]-T0)<1e-15
    best,bx=max_mono(col,n)
    print(f"max monochromatic clique weight = {best:.15f} attained at {bx}; T0={T0:.15f}")
    assert best<=T0+1e-12, "monochromatic clique heavier than T0!"
    assert abs(best-T0)<1e-12, "max should equal T0 (pair {2,3})"
    # negative controls
    bad=dict(col)
    for a,b in itertools.combinations([2,3,4],2): bad[f"{a}-{b}"]=0
    bbest,_=max_mono(bad,n)
    assert bbest>T0+1e-9, "tampered colouring not detected!"
    assert not (best<=T0-0.01), "wrong threshold accepted!"
    print("negative controls rejected as required")
    print("VERIFY PASS: f(n)=1/log2+1/log3 for 3<=n<=16")
if __name__=="__main__": main()
