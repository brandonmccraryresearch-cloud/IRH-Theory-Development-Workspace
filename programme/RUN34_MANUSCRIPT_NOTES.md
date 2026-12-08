# RUN34_MANUSCRIPT_NOTES.md — IRH run 34 (2026-12-08)

Adjudicated run-34 rulings: `swarm/run34/adj/ADJUDICATION.md`
(sha256 `bda7aaa33ec980476a25af47ecf24d379558e4d2e337b4a92b30ec64113329b7`).
Record verification: `swarm/run34/w-rec34/Vrec34_REPORT.md`
(sha256 `8f06a365ecab490b197fd6523e62a4aec10f10f4d6bff3b0882a1cf954c72936`)
(CONDITIONAL GO — one mechanical pre-merge record fix R1, no blocking
finding, no verdict changes; merge proceeds on the fixed record).
All five gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — twenty-first consecutive run unmoved;
runs 14–34 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only. **Run 34 was closed by a
single coordinator** (single operator, depth 2; no rescue needed).
LOST: no lane verdict depends on lost material (no restart fell during
the run). **Single-operator caveat (every grade):** the run-34
coordinator ran the lanes, the checkers, the verifier re-runs and the
adjudication — every run-34 grade is same-operator (I1) and caps at F3;
F2 is unreachable in a passing packet this run. How to cite each run-34
result if the IRH manuscript is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r34
- D-3402a (D-34b, WHY j3's s36 weights are large where the null's
  share is substantial): KILL (C/F3/I1). "Spearman $\rho(a,w)$ =
  0.000346, Pearson 0.0325, mean joint 2.0/4 per null [2,2] on s36_j3.
  The joint pattern is null-seed-dependent: null 2902 passes $q$
  484/91, null 2903 passes $q$ 16/559 (disjoint — the doublet flips
  with the null seed), so there is no stable pattern to explain — the
  WHY as stated dissolves." $D$ = 0.017149, $C_3$ = 0.4201, $N_D$ =
  13.63 on s36_j3. Control PASS (filed D-33b values reproduce within
  1e-9 relative, max rel diff 2.02e-16; desk agreement 0.0). The
  verdict is "desk arithmetic reproduced in-run", not an independent
  confirmation — the deterministic lane cannot refute the desk
  prediction as frozen. **PS-R34-4 CONFIRMED: MET is dead as frozen**
  ($\rho$ 0.0003 < 0.5, joint 2.0 < 4.0) and both KILL legs are
  populated on-channel. PS-R34-1 CONFIRMED: global tracking refuted
  (the j4 control $\rho(b,w)$ = 0.8151 stays a control case).
  PS-R34-2 CONFIRMED: the joint pattern is 2/4 per null with the
  doublet flipping; the null-2902 $w$-leg margin is a 0.12% near-miss,
  NOT "float dust". PS-R34-3 CONFIRMED: the decile contrasts are
  unstable (2247.4 vs 0.324), not a verdict leg; $D_{check}$ is a
  tautology, not evidence. Next attack: a statistic separating the two
  doublets themselves (their $w_q$/$b_q$ profiles differ across null
  seeds in opposite directions).
- D-3403a (D-34c, identity-preconditioner probe, fresh seed 14041):
  NOTDONE, no grade. "The single-mode control FAILED on two of its
  four pass criteria: mode-4 eig = 0.7366 vs target 0.02033 (rel diff
  35.2, bar 1%) and returned residual mode 4 = 4.757 > $10^{-6}$. $M =
  \mathrm{None}$ never converges — both singles maxiter-exit at 400
  with best accuracies 4.658/4.757 at iteration 401 (the final
  iterate)." The target was NOT launched. The seed-change guard did
  NOT fire (returned residual 4.757 ≠ the prior control's
  1.6132390868199008e-06): the fresh seed genuinely changed the
  trajectory, so this is a fresh-starts test, not a reproduction. The
  price gate PASSES (projection 1437.6 s ≤ 7200 s) but is moot. This
  is NOT a stagnation finding — the control observation is a
  single-mode control observation, and no verdict is drawn from it.
  PS-R32-8 stays PARKED. **Record correction 32:** EXP-3403's "line
  324" seed citation is wrong — the even seed is at line 320 of the
  filed `d33c_target.py`; the frozen VALUE 14041 is unchanged. Next
  attack: a different eigensolver (EXP-3403 §(e)).

## 2. G-E5 (exact placement of the extremal pair) — adj-r34
- D-3405a (E-34b, exact-arithmetic placement, msolve `-P` +
  flint isolation): NOTDONE, no grade — evaluation failure, not KILL.
  "The v2 `-P 1` chunk returns the rational parametrization (degree
  277, param_var b3, $w$ == the filed univariate up to scalar 1, $w'$
  == derivative exactly) in 3.81 s; flint isolates all 277 roots in
  2.9 s (maxprec 512, max radius 1.97e-11); the reference gate passes
  ($b_3$ nearest-root dists 5.33e-27 / 1.81e-31). But the
  parametrization evaluation at the 277 roots yields only 54 distinct
  FINITE full-coordinate points: 223 are NaN in the 7 parametrized
  coordinates (the acb ball evaluation of $w'(t)$ loses all precision
  at those roots — 283-digit coefficients, catastrophic cancellation,
  $w'$ ball radius inf)." Per the EXP degenerate branch this is
  NOTDONE. The first run filed KILL on a hardcoded `N_placed = 277`
  (R34-F-1029); the diagnostic caught it, the driver was fixed, and
  the deterministic re-run filed NOTDONE with all other numbers
  reproducing exactly — the v1 KILL files are preserved as evidence,
  not deleted. The extremal near-misses stand (y135 1.03e-05, y221
  4.6e-06, args 19/20, second-nearest 3.5e5) — consistent with
  evaluation precision loss, not extremal absence. EXP-3405v2 is a
  neutral re-freeze (drops ONLY `-g 2`, issued before the target ran);
  `-g` SUPPRESSES the `-P` output in msolve 0.9.5 (R34-F-1028). Next
  attack: a precision analysis of the parametrization evaluation at
  the extremal roots.

## 3. Cut lanes (record only)
- D-34a CUT: no mechanism candidate emerged; the mechanism question
  (what separates the seeds) stays open — a new statistic idea is
  needed before a lane can be frozen. $H_{99}$ rank order = $n_{99}$
  rank order; j2 is the least seed-stable profile.
- A-34a CUT as record: execution of the $B = 10^5$ CF test is a
  queued loosening question needing Brandon's word. Carried CORRECTED
  expected table: ball 1 8.397e-11, ball 0 1.163e-10; headrooms
  84×/116×; $B = 10^6$ Dirichlet-typical for both.
- E-29a probe execution, D-30b gate/threshold re-freeze, $H$ 1% gate
  removal: all queued loosening questions, NOT applied.
