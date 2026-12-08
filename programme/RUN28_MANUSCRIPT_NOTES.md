# RUN28_MANUSCRIPT_NOTES.md — IRH run 28 (2026-12-08)

Adjudicated run-28 rulings: `swarm/run28/adj/ADJUDICATION.md`
(sha256 `88156ab72b2df3d62807f1c6fb9a6ed4a5c0d37dd5d7ded8ee3abb9f2e301eab`).
Record verification: `swarm/run28/w-rec28/Vrec28_REPORT.md`
(sha256 `48efcb689d3faf77bdefad05d5f6af28da5a4d734927f51c633036f815e1e32b`)
(CONDITIONAL GO — three mechanical pre-merge record fixes R1–R3, no
blocking finding; merge proceeds on the fixed record).
All three gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — fifteenth consecutive run unmoved;
runs 14–28 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; LOST: none unaccounted (no
machine restart during the run — boot Dec 7 23:44 UTC, the run-27
restart; D-28a target attempt 1 fixed in-run; D-28c solve not run;
E-28b Singular timeout; desk lanes unexecuted; see
`programme/RECORD_FIXES_run28.md`). **Single-operator caveat (every
grade):** the run-28 coordinator ran the lanes, the checkers, the
verifier re-runs and the adjudication — every run-28 grade is
same-operator (I1) and caps at F3; F2 is unreachable in a passing
packet this run. How to cite each run-28 result if the IRH manuscript
is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r28
- D-2801a (D-28a, perturbed-j0 deciding test at $|q|^2 = 32$ vs 30):
  NOTDONE, **no grade**. "Mixed flip pattern (j0/j2/j3 flip both seeds,
  j1 s13 only, j4/j5 neither). Transfer set len = 24, all norms 32.
  Control exact (max share diff 0.0)." The frozen MET branch was
  unreachable by construction: j3's 30-top (69,73) is forbidden at 32
  by the mod-8 selection rule (max $U$ over forbidden pairs at 32 =
  0.0 exactly, verified in-run), so j3 flips NECESSARILY. PS-R28-1
  CONFIRMED; PS-R28-2 CONFIRMED in substance (gap sizes do not predict
  the flip pattern — j0 flipped both seeds with LARGE 32-gaps
  0.4405/0.4469). The test decided nothing about near-degeneracy; the
  selection rule decides the flips instead. Next attack: a perturbation
  preserving cross-mod-8 pairs ($|q|^2 = 33$ or 34), where the 30-tops
  are not forbidden — the frozen MET branch must be reachable by
  construction, not merely live by framing. Checker 22/22 PASS.
- D-2802a (D-28b, j3 diagonal excess): KILL (C/F3/I1). "Profile-matched
  nulls (seeds 2802/2803): $R_{73,73}$ = 10.4035 / 12.5082, max/min =
  1.2023 → STABLE; rho = 0.8865 $\le 2$ → power-profile artifact.
  Control: all four $R$ reproduce within 1%." The nulls reproduce j3's
  ENTIRE diagonal profile — the excess is profile-wide arithmetic, not
  (73,73)-specific — so the KILL kills the (73,73)-specific reading, not
  merely the single-channel excess. PS-R28-3 REFUTED as a claim about
  the lane outcome; PS-R28-4 CONFIRMED as caveat (j2's $R$ varies 5.43×
  across seeds). Next attack: the mechanism that makes the
  $p_{69}$-dominant profile produce a diagonal excess of this size — the
  leak's origin is not a re-run with a different transfer set or shell
  list. Checker 26/26 PASS.
- D-2803a (D-28c, fifth tol point at $3\times10^{-7}$): NOTDONE, **no
  grade**. "Control failed on the fit-reproduction leg
  (corrected-profile leg PASSED: $p = 3.0$ → max|rel| = 0.1389% <
  10%), so per the frozen EXP the tol-$3\times10^{-7}$ solve was NOT
  run." **Record correction (v-rec28 11c, wording corrected per R1):**
  D-27c's stated free fit is the reproducible output of the D-27c
  unscaled optimiser (which stalls there — non-converged, max-nfev
  termination — not a stationary point of the fit objective; the
  correctly-scaled profile improves monotonically in $p$ to the global
  optimum $F \approx 2.19992084\times10^{-7}$, max|rel| ≈ 0.0019%).
  It is NOT a local optimum (the stated fit is 37,545× worse in
  relative SSE than the global optimum), and the global $p$ is
  flat-undetermined above $\approx 8$. The D-27c MET verdict is
  UNAFFECTED; the fifth-point premise (free-fit prediction
  $2.4005\times10^{-7}$) is invalidated. Next attack: re-freeze with
  the fifth-point prediction from the GLOBAL fit (≈ plateau
  $2.19992\times10^{-7}$) and a correctly-scaled optimizer in the
  control; the $p$ claim is lower-bound-only. R25-1 must be re-frozen
  if the lane is re-registered (NEW extension, 4 cited/prior-run + 1
  new, specific to D-2803a). Checker 12/12 PASS.

## 2. G-E5 (decomposition / component list) — adj-r28
- D-2804a (E-28a, diagnostic-probe execution plan): NOTDONE, **no
  grade**. "Probe specification frozen (adapted script `e28a_probe.jl`,
  written not executed, syntax verified by Julia `Meta.parseall`; same
  (i-b) system, same 3580 starts, per-path records added) and price
  re-verified exactly (102.00655388832092 s, upper bound
  173.11915105259848 s). But the post-probe verdict rule cannot fire as
  written (PS-R28-8 CONFIRMED): (A) names no replacement start system
  priced ≤ 7200 s (torus-only max coverage 10.5%; total-degree
  1,020,799.68 s) and 'concentrate' is unquantified; (B) needs
  coordinates of the missing solutions, which the probe does not
  produce (coordinates for successes only)." Price caveat recorded: 102
  s IS the measured total of the un-recorded probe; the recording
  overhead is unmeasured, bounded by the 173.1 s upper bound. Next
  attack: run-29 re-freeze of the post-probe rule (quantified
  concentrate/spread; (A) stated cannot-fire or a named priced
  replacement start system; (B) locus test restated on failure return
  codes + torus-membership of recovered solutions). Checker 23/23 PASS.
- D-2805a (E-28b, seed-fixed source of the gap): NOTDONE, **no grade**.
  "msolve re-run reproduces $D_{ms} = 277$. HC control at seed 2805:
  $N_{sol}(2805) = 277$ distinct, 13 failed — $g = 0$. Seed-fix
  verification PASSES (two seed-2805 controls: identical failed-path
  sets, identical solution sets, max min-distance 0.0). Tight re-run:
  $N'_{sol} = 275$ — $a = -2$; it lost paths 135 and 221
  (`terminated_accuracy_limit`) and recovered nothing. Singular lex
  elimination TIMED OUT at the frozen 600 s cap (exit 124); $b$ and
  `vdim` are UNMEASURED, so $a + b = g$ cannot be evaluated." PS-R28-9
  PARKED as the standing scope condition (any future $g = 0$ MET must
  state it grades the seed-fixed agreement, NOT the sourcing of the
  original 2; the probe's 275 stays unexplained). PS-R28-10 NOT
  TRIGGERED. Next attack: FGLM route for sub-test 4 (grevlex GB → lex
  via `fglm`, eliminate to b3, factorise) under the same 600 s cap; and
  a tight re-run with the accuracy limit raised for the 2 lost paths
  (135, 221) to determine whether the $-2$ is a tolerance artifact.
  Checker 27/27 PASS.

## 3. G-A12 (S2 residual / 716) — adj-r28
- D-2806a (A-28a, larger-bound CF proposal, refined): MET (C/F3/I1).
  "Under Dirichlet scaling carried from the A-26a best errors, ball 1
  $e(10^6) = 3.57\times10^{-13}$ (below the $10^{-12}$ tolerance, 15.5×
  above noise) and ball 0 $e(10^6) = 3.74\times10^{-12}$ (3.7× above) —
  the balls STRADDLE the Dirichlet boundary. PS-R28-11 CONFIRMED in
  substance: crossing margins 2.8×/3.7× vs the observed 10.5× cross-ball
  ratio variation, so the $B = 10^6$ extrapolation is fragile; the
  'rational found at $B = 10^6$' outcome is assigned per ball (ball 1
  Dirichlet-typical, no finding; ball 0 informative deviation, still
  not a rationality finding). Executable specification frozen (dps-80,
  tol $10^{-12}$, $B = 10^5/10^6$), NOT executed. Price re-verified
  0.000743 s. Grade covers the proposal/scoping, not a solve." Next
  attack: when Brandon authorises the $B = 10^5$ test, run it under the
  frozen specification; the $B = 10^6$ verdict carries the
  Dirichlet-boundary qualification filed here. A $B = 10^7$ test needs
  re-derived $\theta$ precision filed first (currently INSUFFICIENT).
  Checker 30/30 PASS.

## 4. What did not move
- No gap closes; no grade rises; no B/F2 anywhere (single-operator
  cap). The manuscript's band value (11.5531% full grid) and the
  $D_4$ / $E_6$ readings are untouched by this run. The open fork
  stands: build reading (C), or change the substrate.
- PS-R18-4 still UNTESTED (eleventh run running); PS-R19-8 disclosed,
  not resolved. AM-PENDING-R23-1 still QUEUED for Brandon's word.
- The $I_{\le 7}$ component-list question is CLOSED-unaffordable
  (PS-R27-12b, R28-8), recorded explicitly as "no route known, on
  estimates" (173 h timed-out pilot; ~6536 s extrapolation pricing a
  degree, not a component list; Singular timeouts). Reopen condition
  (frozen): a route priced ≤ 7200 s producing a component list for the
  full system, or Brandon's word. The conditional filing rule (comp
  anchors 84/126/84) stays a dormant record rule.
- Lesson prefix for run 29: R29-F-1001 / R29-S-556.
