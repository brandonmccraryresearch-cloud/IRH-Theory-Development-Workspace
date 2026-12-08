# RUN29_MANUSCRIPT_NOTES.md — IRH run 29 (2026-12-08)

Adjudicated run-29 rulings: `swarm/run29/adj/ADJUDICATION.md`
(sha256 `fbbf39d08de5db01f2e1980cac50fea2165d9a6d1f5f4d2effb9e8901e74a5df`).
Record verification: `swarm/run29/w-rec29/Vrec29_REPORT.md`
(sha256 `1d197de5e024d9ab9a34b2b24b2857c933f17a12601aea41c21e74c2baa74feb`)
(CONDITIONAL GO — four mechanical pre-merge record fixes R1–R4, no
blocking finding; merge proceeds on the fixed record).
All five gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — sixteenth consecutive run unmoved;
runs 14–29 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; LOST: none unaccounted (one
machine restart fell ~01:46 UTC 2026-12-08, post-run-28-close, during
v-rec28; symlinks were restored and tool versions re-verified before
launch; no restart during run 29; D-29b v1 uniformized nulls are not
the intended object; E-29b FGLM factorisation unmeasured; E-29a probe
not executed; see `programme/RECORD_FIXES_run29.md`). **Single-operator
caveat (every grade):** the run-29 coordinator ran the lanes, the
checkers, the verifier re-runs and the adjudication — every run-29 grade
is same-operator (I1) and caps at F3; F2 is unreachable in a passing
packet this run. How to cite each run-29 result if the IRH manuscript
is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r29
- D-2901a (D-29a, perturbed-j0 deciding test at $|q|^2 = 34$ vs 30):
  NOTDONE, **no grade**. "Mixed flip pattern (j0/j2/j3 flip both seeds,
  j4 s36 only, j1/j5 neither). Transfer set len = 432, all norms 34.
  Control exact (max share diff 0.0 in all 12 modes)." Third run of
  this rule shape deciding nothing (PS-R29-2 CONFIRMED): the decisive
  region is 2 of 256 flip patterns and the outcome fell in the other
  254 again. Pair reachability is not share dominance (PS-R29-1
  CONFIRMED in substance — the MET branch was reachable by
  construction, witnesses named and desk-verified, yet did not fire);
  fragility is not j0-specific (PS-R29-3 CONFIRMED in substance — j2
  and j3 flip both seeds too). The 33-cut is corrected with the tail
  exception: all named-named 30-tops flip necessarily at 33 by parity
  (0 of 1,969,152 (n,q) pairs land in a named shell), but (73,tail) at
  33 has 227,328 pairs (pattern-seeker DC-2, independently verified by
  v-rec29 by brute-force $\mathbb{Z}^4$ enumeration), so j0's s36 top
  (73,tail) survives at 33. Next attack: a rule with a larger decisive
  region (share-margin flip, or a per-mode fragility score) — not a
  fourth transfer set; any future "reachable BY CONSTRUCTION" claim
  must be a share-dominance computation on the actual eigvecs, not a
  witness count; the j1/j2 qualification loophole must be closed
  before any future MET on this rule shape. Checker 25/25 PASS.
- D-2902a (D-29b, uniformized-null mechanism test): NOTDONE, **no
  grade**. "The frozen EXP-2902 v1 formula replaces $|\hat\psi(n)|$
  by $\sqrt{p_a/N_a}$ with $p_a$ a FRACTION of named+tail power, while
  $|\hat\psi|$ is absolute-scale ($\sum |\hat\psi|^2 =
  1.884\times10^{-7}$ for s13_j3) — the uniformized magnitudes are
  $\sim 2{,}300\times$ too large and tail/other power is suppressed
  $\sim 10^6$ in relative weight. Construction validation FAILED
  ($3.64\times10^{-4}$ vs tol $10^{-9}$) → NOTDONE per the frozen EXP."
  The recorded v1 numbers ($R^U = 1.9220$) are computed quantities
  only, NOT lane evidence. The corrected-construction diagnostic
  ($\sqrt{p_a \cdot S / N_a}$, $S = 1.881175508\times10^{-7}$;
  validation $\sim 2.4\times10^{-14}$; $R^U = 1.9161$) is explicitly NOT
  lane evidence and does not change the verdict; no EXP re-freeze was
  applied mid-run. PS-R29-5 CONFIRMED in part (no desk prediction of
  $R^U$ was frozen); PS-R29-6 CONFIRMED in substance (uniformized
  nulls miss j3's diagonal profile by up to $\sim 1000\times$ on other
  channels); PS-R29-7 PARTIALLY CONFIRMED (j2 straddle PARKED). Next
  attack: re-run with the CORRECTED construction AND a frozen desk
  prediction of $R^U$; the verdict rule must read the FULL diagonal
  profile, not the (73,73) channel alone. If the corrected re-run
  KILLs ($R^U \le 2$), the next attack is quantifying within-shell
  concentration. The j2-straddle question (0.99 s13 / 5.38 s36) is
  carried. Checker 27/27 PASS.
- D-2903a (D-29c, fifth tol point at $3\times10^{-7}$): MET (C/F3/I1).
  "Five-point free fit $(F, A, p) = (2.1874654146\times10^{-7},
  4.542544\times10^{-7}, 2.02408)$ fits all five points within 10%
  (max|rel| $= 1.3702\%$), $F$ within 1% of the plateau (rel diff
  0.5652%), and the five-point 10% $p$-range lower bound $1.44$
  exceeds the 1.15 bar. The fifth point
  ($2.593333399910976\times10^{-7}$) is the in-run solve (tol
  $3\times10^{-7}$, even block, 674.7 s, exit 0)." The grade covers the
  five-point fit as a fitted quantity under R25-1 — **ruled by v-rec29
  as a NEW extension specific to D-2903a** (4 cited/prior-run + 1 new
  in-run point, per-input provenance, all four cited shas re-hashed
  and matching); if run 30 cites five points under the same exception,
  the exception is a general licence and must be re-litigated, not
  carried silently. The $p$ claim is lower-bound-only (the four-point
  global $p$ is flat-undetermined above $\approx 8$; do not cite the
  control's four-point argmin $p = 13.5446$ as a determined exponent).
  The free-fit prediction $2.4005\times10^{-7}$ is RETIRED; the
  plateau-landing prediction ($p \approx 18.5$) did NOT occur. The
  redesigned control passes (global four-point optimum reproduced;
  NO $p$ demand) — the run-28 failure mode is fixed; the control's
  no-$p$-demand is vacuous on $p$ (control passed while the five-point
  $p$ differs from the control's four-point $p$ by $6.7\times$) — the
  control validates the fit value, not the exponent. Next attack: the
  mechanism behind the floor (why $F \sim 2.2\times10^{-7}$).
  Checker 19/19 PASS.

## 2. G-E5 (decomposition / component list) — adj-r29
- D-2904a (E-29a, diagnostic-probe execution plan): MET (C/F3/I1).
  "The grade covers the plan/price, not a solve. The probe script is
  carried forward byte-identical; the probe is NOT executed (execution
  needs Brandon's word). The price re-verifies EXACTLY (probe
  102.00655388832092 s; solve (i-b) upper bound 173.11915105259848 s;
  torus-only 22.87749522971042 s). The re-frozen rule closes all three
  PS-R29-10 settling-test gaps in the filed plan: the partition is
  closed (every probe outcome → CONCENTRATE-diagnostic / (B)-intrinsic
  / NOTDONE-with-reason, including the previously uncovered case as a
  frozen NOTDONE branch); (B) is stated as a CONSISTENCY SIGNATURE
  with the on-torus alternative live; the $10^{-6}$ tolerance is
  bounded ($\ge 4$ orders above HC.jl endgame accuracy
  $\sim 10^{-10}$; ambiguous band ($10^{-10}$, $10^{-6}$) named as a
  stated limitation). (A) is STATED CANNOT-FIRE in writing."
  Structural caveats remain (one-branch by construction; 90%/10%
  underived; circular price control) — recorded as caveats, not
  blocking defects. PS-R29-10 REFUTED on its settling test. Next
  attack: when Brandon authorises the probe, run it under the frozen
  specification; a CONCENTRATE outcome names the concentrated family
  as the next attack. Checker 33/33 PASS.
- D-2905a (E-29b, seed-fixed source of the gap): NOTDONE, **no grade**.
  "The seed-fix verification PASSES ($N_{sol}(2805) = 277 = D_{ms}$,
  $g = 0$) and sub-test 3b determines the $-2$ is NOT (only) a
  tolerance artifact (paths 135/221 STILL fail with
  `terminated_accuracy_limit` at the raised accuracy) — but the
  Singular FGLM conversion timed out at the frozen 600 s cap twice
  (v1/v2, exit 124, wall 600 s each, in the `fglm` conversion itself;
  the `// ** I is no standard basis` line is a non-fatal attribute
  warning, verified on a toy ideal; the msolve GB is genuine), and v3
  was refuted in 0.6 s. $b$ and `vdim` are UNMEASURED, so $a + b = g$
  cannot be evaluated." The frozen EXP-2905 sec (c) $a=-2$/$b=2$ MET
  inclusion was NOT reached. The ELIM=7 diagnostic (NOT lane
  evidence) gives the b3 elimination polynomial squarefree, degree
  277 $= D_{ms}$, so $b = 0$ — the MET would NOT have fired
  ($a + b = -2 \ne g = 0$). PS-R29-11 CONFIRMED on the unmeasured-route
  point. PS-R28-9 scope condition stands. Next attack: re-freeze
  sub-test 4 on the msolve elimination route (`-e 7`, 16.9 s) for the
  b3 elimination polynomial + factorisation, verifying the diagnostic
  $b = 0$ through the frozen route; also the certified exact count to
  settle the distinct count (275 vs 277). Checker 36/36 PASS.

## 3. G-A12 (S2 residual / 716) — adj-r29
- No A lane this run: the A lane was CUT as a lane at reframe — the
  $B = 10^5/10^6$ CF proposal is complete and nothing new is available
  without executing it. The $B = 10^5$ CF test (priced 0.000743 s
  under the frozen specification) is RE-REGISTERED as a lane for run
  30, with the Dirichlet-boundary qualification carried — not a quiet
  drop. G-A12's Dirichlet-boundary qualification remains untested
  pending Brandon's word. $B = 10^7$ stays scaling-assumption-dependent
  with $\theta$ precision INSUFFICIENT.

## 4. What did not move
- No gap closes; no grade rises; no B/F2 anywhere (single-operator
  cap). The manuscript's band value (11.5531% full grid) and the
  $D_4$ / $E_6$ readings are untouched by this run. The open fork
  stands: build reading (C), or change the substrate.
- PS-R18-4 still UNTESTED (twelfth run running); PS-R19-8 disclosed,
  not resolved. AM-PENDING-R23-1 still QUEUED for Brandon's word.
- The $I_{\le 7}$ component-list question is CLOSED-unaffordable
  (PS-R27-12b, R29-7), recorded explicitly as "no route known, on
  estimates". Reopen condition (frozen): a route priced ≤ 7200 s
  producing a component list for the full system, or Brandon's word.
  The conditional filing rule (comp anchors 84/126/84) stays a dormant
  record rule.
- Lesson prefix for run 30: R30-F-1005 / R30-S-560.
