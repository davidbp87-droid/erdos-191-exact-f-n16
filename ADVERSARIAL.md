# Adversarial self-audit (#191)
- Log base: natural log as on erdosproblems.com; with log base 2 the
  value would be 1+1/log2(3), a constant rescaling - stated explicitly.
- Singleton cliques: weight 1/log2=1.4427<T0, so they never bind.
- Minimal-forbidden enumeration: DFS enumerates subsets in index
  order and records a set when its weight first exceeds T0 along the
  branch, checking all single removals <=T0. Could a minimal heavier
  set be missed because a proper subset (not a single removal) is
  heavier? No: if a proper subset were heavier than T0, removing
  elements one at a time from X down to it, some single removal of X
  still has weight >= that subset's weight >T0, contradicting the
  check. Could DFS prune a branch containing a minimal set? It only
  stops extending once weight>T0, and minimal sets have all proper
  subsets <=T0, so their prefixes are explored. In any case the final
  claim does not rely on this: verify.py brute-forces all subsets of
  the witness colouring.
- Floats: weights are sums of 1/log x; the gap between T0 and the
  next subset sum above it is >>1e-12 (checked implicitly: brute-force
  max equals T0 to 1e-12 and no subset sum lies in (T0,T0+1e-9] among
  monochromatic cliques of the witness; the elementary lower bound is
  exact, not numerical).
- Monotonicity direction rechecked: f(n+1)>=f(n).
- Negative controls: forcing {2,3,4} monochromatic is detected;
  threshold T0-0.01 rejected.
