# Erdos problem #191 - exact f(n)=1/log2+1/log3 for 3<=n<=16

Finite partial result only. This does not solve Erdos problem #191 and
is not prize-eligible. #191 was proved by Rodl (2003), with the sharp
order f(n)=Theta(log log log n) by Conlon-Fox-Sudakov (2013); declared
as prior work. Here f(n) is the minimum, over 2-colourings of the pairs
of {2,...,n}, of the largest weight sum_{x in X} 1/log x (natural log)
over monochromatic cliques X.

## Claim (exact finite computation)
f(n) = 1/log 2 + 1/log 3 = 2.352934267515801... for every 3<=n<=16.
Proof: the pair {2,3} is always a monochromatic clique, so
f(n)>=1/log2+1/log3 for n>=3; f is non-decreasing (restrict a
colouring of {2,...,n+1} to {2,...,n}); and data/results.json gives an
explicit colouring of the pairs of {2,...,16} with no monochromatic
clique of weight exceeding 1/log2+1/log3, so f(16)<=1/log2+1/log3.
No claim for n>=17 (an MILP attempt at n=18 did not finish; the first
n with f(n)>1/log2+1/log3 is not determined here).

## Method and verification
code/solve.py: MILP (HiGHS via scipy), one binary variable per pair;
for each of the 1684 inclusion-minimal subsets X of {2,...,16} with
weight(X)>1/log2+1/log3, forbid X monochromatic
(1<=sum of pair variables in X<=C(|X|,2)-1). Minimality suffices since
any heavier monochromatic clique contains a minimal heavier one.
code/verify.py (stdlib only): brute force over all 2^15 subsets checks
the witness colouring directly; negative controls. The MILP only
*finds* the witness; the claim rests on the verified witness plus the
elementary lower bound/monotonicity, not on solver optimality.
Run: sh run.sh (nice -n 10; MILP about a minute under load).

Novelty checks (2026-12-26, before computing; rechecked by values
before publishing): OEIS by description and by values (no matching
sequence located for exact small f(n), so no b-file/Links values to
duplicate), Zenodo/DataCite by problem number, and Erdos Problem a
Day Dec-2026 submissions - no record of this exact finite value
located. Negative searches are not a priority proof.

Tools: AI assistance by Muse (Meta) Spark 1.3 wrote and ran the code and
checks. I authorised this work and did not personally check the
mathematics. Not peer reviewed.

Publication consent: yes.

Signed: David Balsa <davidbp87@gmail.com>

## Reviewer note (Erdős Problem a Day review, 2026-12-27, submission g0lsef: VERIFIED)

The value checks out, and the reviewer found colourings showing
f(n) = 1/log 2 + 1/log 3 still holds up to n = 25. That extension to
n = 25 is the reviewer's (2026-12-27), cited here, not claimed as
computed in this package (own claim: n ≤ 16). The natural next step,
per the reviewer, is the first n where the value goes up. Still
finite/partial, no prize.
