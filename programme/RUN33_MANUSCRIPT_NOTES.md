# RUN33_MANUSCRIPT_NOTES.md — IRH run 33 (2026-12-08)

Adjudicated run-33 rulings: `swarm/run33/adj/ADJUDICATION.md`
(sha256 `e2290cbe562376ef0d13cc97e296bd8dd19243a6e798741daafc8fe451cf3514`).
Record verification: `swarm/run33/w-rec33/Vrec33_REPORT.md`
(sha256 `c2fcf90f0388913a3c4fcdb1e4b48bac30d491eb7c33b77de6287a0c374fd6c5`)
(CONDITIONAL GO — one mechanical pre-merge record fix R1, no blocking
finding, no verdict changes; merge proceeds on the fixed record).
All five gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — twentieth consecutive run unmoved;
runs 14–33 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only. **Run 33 was closed by a
single coordinator** (single operator, depth 2; no rescue needed).
LOST: no lane verdict depends on lost material (no restart fell during
the run; a restart fell ~12:00 UTC after the close, during the R1 fix
— symlinks restored, versions re-verified, no lane data affected).
**Single-operator caveat (every grade):** the run-33 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication —
every run-33 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run. How to cite each run-33
result if the IRH manuscript is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r33
- D-3301a (D-33a, deep-tail heaviness $H_{99} = n_{99}/\mathrm{PR}$ at
  $|q|^2 = 34$): KILL (C/F3/I1). "$H_{99}$(j0) = 6.6232/5.1678 (rank 2
  of 6 on s13, rank 4 of 6 on s36); j2 is the maximum on BOTH seeds
  (13.0519/25.6453, margins 1.9706×/2.0406×). The tail-heaviness is a
  j2 property at EVERY depth; the seed-disagreement needs a different
  mechanism entirely." All 12 $H_{99}$ values recomputed by v-rec33
  from the filed eigvecs with independent code (max rel diff < 1e-9).
  **PS-R33-4 CONFIRMED: MET is dead as frozen** — it needs
  $H_{99}$(j0) to rise 51%/94% above the desk values while the 1%
  gate forbids > 1%; the re-freeze removing the $H$ 1% gate is a
  LOOSENING question queued for Brandon's word, NOT applied. PS-R33-1
  CONFIRMED: $H_{99}$ re-labels the same KILL at a deeper quantile
  (the PS-R31-2 datum at 99%), not a new mechanism discovery. PS-R33-2
  CONFIRMED: the s13 margin-grading is desk-fitted (1.5× sits between
  the second/third margin 1.1555× and the max 1.9706× on s13, and
  BELOW both demonstrated margins on s36); the ">10" threshold sits
  between j0's 6.6232 and j5's 12.5676. PS-R33-3 QUALIFIED: the
  agenda's "on s13 the profiles do not cross" is FALSE — the s13
  profiles cross twice at near-tie margins; the reconciliation is
  definitional, not a mechanism. The desk's "$H \in [1, 432]$" range
  is false (recomputed minimum $H_{34}$ over the 12 rows is 0.8893).
  Next attack: the mechanism question itself — what separates the
  seeds, since the tail does not (only if a specific mechanism
  candidate emerges). Checker 34/34 PASS.
- D-3302a (D-33b, per-$q$ decomposition $C_3$/$N_D$ of the s36_j3
  overstatement): MET (C/F3/I1). "$D$ = 0.017149, $C_3$ = 0.4201 ≥
  0.35, $N_D$ = 13.63 ≤ 20 on s36_j3. The top carriers are the exact
  $\pm q$ doublets $\pm(3,1,2,-4)$ ($t$ = +0.022104 each) and
  $\pm(-5,1,-2,0)$ ($t$ = +0.016921 each); the overstatement is
  concentrated — a few specific $q$'s carry it, a localisable
  mechanism exists." $D$/$C_3$/$N_D$ recomputed by v-rec33 from the
  filed per-null values. Honest gloss, recorded with the MET: "the
  top-4 $|t|$ terms (two $\pm q$ doublets) dominate $\sum|t|$ while
  the net $D$ is a cancellation remainder" — the top-4 $|t|$ sum
  exceeds net $D$ 3.15×/6.25×, and $C_3$ cuts an exactly-tied doublet
  ($|t_{484}-t_{91}|$ = 6.9e-16). PS-R33-6 CONFIRMED: the $C_3$/$N_D$
  thresholds are desk-fitted AND sign-blind — s13_j3 null 2903 ($D$
  = −0.013040, an understatement) passes BOTH MET thresholds on one
  null seed ($C_3$ = 0.3589, $N_D$ = 18.60); only the
  mean-over-null-seeds convention keeps it out, so that convention is
  load-bearing and is stated explicitly. PS-R33-7 QUALIFIED: the $W
  > 0$ precondition is genuine as rule text but dead as frozen for
  the verdict case (s36_j3 $W$ = 3.6920 > 0; the filed negative-$W$
  instance s13_j2 is a control case only). The MET does NOT close
  G-D3. Sharpest reduced problem: WHY j3's s36 weights are large
  exactly where the null's per-$q$ (73,73) share is substantial and
  the null's own weights are tiny — reckoning with the cancelling
  background, not just the doublets. Checker 28/28 PASS.
- D-3303a (D-33c, single-mode re-solve of mode 4 at tol $10^{-10}$,
  maxiter 1200, $c_{\mathrm{pre}}$ = 0.6): NOTDONE, **no grade**.
  "The single-mode control FAILED on exactly one of its four pass
  criteria: returned residual mode 4 = $1.613239\times10^{-6} >
  10^{-6}$ (eig/Gram/exit pass). The harness is unvalidated and the
  target was NOT launched. No grade without a passing control." The
  price gate PASSES (684.7 s / 800 true iterations = 0.855875 s/iter;
  projection 2084.1 s ≤ 7200 s) but is moot. **This is NOT a
  stagnation finding:** the returned residual is a single-mode control
  observation, and no verdict is drawn from it. The control is a
  BIT-IDENTICAL reproduction of the run-32 control on the verdict
  quantity (returned residual 1.6132390868199008e-06, best at
  iteration 73, flat through 400): the harness seeds are
  deterministic, so the re-run reproduces the run-32 control rather
  than testing fresh random starts. **D-31c tolerance confound
  (record correction 25):** the passing D-31c control ran at tol
  3e-7, NOT the target tolerance; the 5.40× worsening is NOT
  attributed to $c_{\mathrm{pre}}$ alone. PS-R33-8 QUALIFIED: "PASS
  live" violates the same-channel rule — its only evidence is the
  D-31c TARGET trajectory at tol $10^{-10}$ with $c_{\mathrm{pre}}$ =
  1.0, not a $c_{\mathrm{pre}}$ = 0.6 control. PS-R32-8 stays PARKED.
  Next attack: the EXP-3303 §(e) lever (identity-preconditioner probe,
  $M$ = None at tol $10^{-10}$, maxiter 400, same four control
  criteria, or a different eigensolver). Checker 38/38 PASS
  (skeleton).

## 2. G-E5 (decomposition / component list) — adj-r33
- D-3305a (E-33b, rescaled 3b on the trackable rescale): KILL
  (C/F3/I1). "The rescaled 3b returns 275 distinct solutions (≥ 275,
  seed-fixed; codes success 275, `at_infinity` 6,
  `terminated_accuracy_limit` 6, `terminated_max_extended_steps` 3)
  — but BOTH rescaled extremals are absent by full-complex coordinate
  matching within 1e-6: y135 nearest distinct 2.92e+06 (rep path 79),
  y221 nearest distinct 3.05e+06 (rep path 79) — complete absences at
  $O(10^6)$ coordinate scale, not near misses. The 3b knobs on the
  trackable rescale do not recover the extremals." v-rec33 recomputed
  the matching independently (y135 nearest 2.9213e+06, y221 nearest
  3.0517e+06). The rescaled system is verified correctly built
  (parse-back 2.22e-16; Julia evaluation 7.66e-16;
  `F_R_scaled = System([...])`) and the seed is fixed. The rescaled
  control re-run reproduces the run-32 control exactly (277 distinct,
  identical failed 13). The harness question is answered with a
  barrier, not a code: `starts[i]` is a (MixedCell, Vector) tuple and
  `track!` takes `x::AbstractVector` (MethodError filed in-run) — no
  pre-conversion TrackerCode was captured, and the close does not
  claim one was (PS-R33-9, REFUTED and disposed KILL; any re-posed
  call needs a re-freeze, not a script edit). PS-R33-11 QUALIFIED:
  the MET extremal leg was near-dead, not live-but-undemonstrated —
  the 3b lost exactly the extremal-adjacent paths 135/273 alongside
  the control's 13, and the extremal cond stays ~1e26 under the
  rescale. A filed ambiguity the diagnostic would have clarified:
  rescaled path-index 135 returned `success` with residual 2097152.0
  ($2^{21}$) and `condition_jacobian` 5.22e21. Next attack: a
  different placement route (exact arithmetic on the extremal
  equations, or a different tolerance scale), framed as a run-34 lane
  only if a specific route is priced ≤ 7200 s. Checker 40/40 PASS.

## 3. What did not move
- No gap closes; no grade rises; no B/F2 anywhere (single-operator
  cap). The manuscript's band value (11.5531% full grid) and the
  $D_4$ / $E_6$ readings are untouched by this run. The open fork
  stands: build reading (C), or change the substrate.
- The $H$ 1% gate removal stays a queued loosening question for
  Brandon's word. PS-R32-8 stays PARKED (the $c_{\mathrm{pre}}$ = 0.6
  re-solve ran twice and reproduced the run-32 control bit-identically
  both times — it cannot evidence fresh starts). PS-R19-8 is DECIDED
  on the $PR_{34}$ statistic in run 31 (with PS-R31-1/2/3
  qualifications). PS-R18-4 is SETTLED as blocked-by-closure.
  AM-PENDING-R23-1 still QUEUED for Brandon's word.
- The $I_{\le 7}$ component-list question is CLOSED-unaffordable
  (PS-R27-12b), recorded explicitly as "no route known, on
  estimates". Reopen condition (frozen): a route priced ≤ 7200 s
  producing a component list for the full system, or Brandon's word.
  The conditional filing rule (comp anchors 84/126/84) stays a dormant
  record rule.
- The A-33a $B = 10^5$ CF test execution is still a queued loosening
  question for Brandon's word; the CF correction (ball 1
  $8.397\times10^{-11}$, ball 0 $1.163\times10^{-10}$) must be carried
  into the test execution's expected table.
- The D-30c KILL covers ONLY the returned-residual fact and the D-31c
  KILL covers ONLY $r_1$ in-band on mode 4's own single-mode
  trajectory — neither is re-presented as a stagnation finding
  anywhere in the run-33 record. The D-27c fit is never called a
  "local optimum" anywhere in the run-33 record except as a negation.
- Lesson prefix for run 34: R34-F-1027 / R34-S-580.
