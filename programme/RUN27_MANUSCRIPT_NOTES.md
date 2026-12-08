# RUN27_MANUSCRIPT_NOTES.md — IRH run 27 (2026-12-08)

Adjudicated run-27 rulings: `swarm/run27/adj/ADJUDICATION.md`
(sha256 `0ec36152108b5f9e0236fcd55a456b0e45243626bece3fde7433016961793f1c`).
Record verification: `swarm/run27/w-rec27/Vrec27_REPORT.md`
(sha256 `fd2583f87968f3eb677c398d52afdb839037cea463d6397d12196513917e91c8`)
(CONDITIONAL GO — three mechanical pre-merge record fixes R1–R3, no
blocking finding; merge proceeds on the fixed record).
All three gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — fourteenth consecutive run unmoved;
runs 14–27 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; LOST: none unaccounted (one
runtime restart ~23:43 UTC; no lane work lost — the D-27b target resumed
from its checkpoint and finished; see
`programme/RECORD_FIXES_run27.md`). **Single-operator caveat (every
grade):** the run-27 coordinator ran the lanes, the checkers, the
verifier re-runs and the adjudication — every run-27 grade is
same-operator (I1) and caps at F3; F2 is unreachable in a passing
packet this run. How to cite each run-27 result if the IRH manuscript
is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r27
- D-2701a (D-27a, per-mode coupling-pattern seed-stability): KILL
  (C/F3/I1). "3/6 modes pass (j3, j4, j5); j0 fails on label, j1 on
  share (diff 0.1722), j2 on share (diff 0.1158); control exact (max
  per-pair share difference 0). (73,73) top in 6/12 modes on BOTH
  binnings in-run — the RUN26_REPORT 4/12 figure is corrected to 6/12
  as a report error (record fix filed)." PS-R27-1 CONFIRMED: the MET
  branch was unreachable by construction conditional on the control
  passing, and the KILL has j0/j1 failing exactly as predicted. The
  KILL says nothing beyond what the recorded numbers already said;
  the lane's value is the recomputation check itself. PS-R27-11 is
  QUALIFIED, not SUPPORTED (corrected per v-rec27 R1): j3 has the
  smallest gaps on both seeds (s13 0.0389, s36 0.0594) yet its label
  is stable, so gap size alone does not explain j0's flip and the
  near-degeneracy reading for j0 is NOT ESTABLISHED by the gap
  comparison. Next attacks: reframe the per-mode test with a live MET
  branch or drop it; the perturbed-j0 test (deciding test for
  PS-R27-11). Checker 11/11 PASS.
- D-2702a (D-27b, (73,73) diagonal channel): KILL (C/F3/I1). "Median
  $R = S_{73,73}/N_{73,73} = 0.6848 \le 1.25$ over 12 modes — the
  (73,73) prominence is a POWER ARTIFACT. Calibration $R_{\mathrm{null}}
  = 0.9092$ (dev 0.09). Only 3/12 modes exceed 2.0." The
  power-proportional null is REFUTED as a general coupling detector
  (tail-pair $R \approx 15488$ on the null itself), though the (73,73)
  channel specifically calibrates well — the KILL stands, qualified.
  Median $R_{69,73} = 1.4390$ — the off-diagonal pair exceeds its null
  MORE than the diagonal does, so no diagonal-specific excess is
  shown. Next attack: the j3 diagonal excess ($R \approx 10$ in both
  seeds) — the sharpest reduced problem for the leak's origin.
  Checker 12/12 PASS.
- D-2703a (D-27c, saturating tol re-fit): MET (C/F3/I1). "Free fit
  $F = 2.1958813290\times10^{-7}$, $A = 1.242820\times10^{9}$,
  $p = 2.57305$; max relative fit residual 0.3673% < 10%; $F$ within
  0.18% of the plateau $2.1999\times10^{-7}$." $p$ is bounded to
  [1.11, 2.42] at 10%; fixed $p = 0.5$ fails (33.05%) while fixed
  $p = 2$ fits (1.36%) — the strong "p unidentifiable" form is
  refuted. The R25-1 citation is a NEW named extension specific to
  D-2703a (3 cited + 1 prior-run point), ruled ACCEPTABLE by v-rec27
  (11c): the 3-cited-only fit moves $F$ by only 0.176%, so the
  prior-run point is NOT load-bearing. The grade covers the fit as a
  fitted quantity, not a re-measurement. The MET is recorded as
  "saturating family not excluded; $p$ bounded to [1.11, 2.42] at
  10%". Next attack: a fifth discriminating point at tol
  $3\times10^{-7}$. Checker 12/12 PASS.

## 2. G-E5 (decomposition / component list) — adj-r27
- D-2704a (E-27a, cheap-route output desk): NOTDONE, **no grade**.
  "(i-a) 3810/5359 = 71.0954%; (i-b) 172/3580 = 4.8045% — neither
  meets the 90% bar, which is recorded as ARBITRARY (no derivation on
  file)." PS-R27-7 CONFIRMED: the probe logs contain zero per-path
  failure lines, so no diagnosis is possible from the record. Next
  attack: the diagnostic probe (per-path return codes + coordinates
  on (i-b), priced $\sim$102 s) for Brandon's word. Checker 13/13
  PASS.
- D-2705a (E-27b, source of the 2 on R): NOTDONE, **no grade**. "The
  HC control FAILED to reproduce the probe (277 distinct / 13 failed
  vs 275 / 15 failed); msolve reproduces $D_{ms} = 277$." Per the
  frozen stop rule the lane stopped NOTDONE without the tight re-run
  or the factorisation (neither was executed). A control repeat also
  gives 277 with the same solution set (max min-distance
  $1.95\times10^{-10}$) but a completely disjoint failed-path set —
  per-path failures are SEED-DEPENDENT while the solution set is
  stable at 277; the probe's 275 is the outlier. Sub-finding (not a
  verdict): the source of the 2 is most likely (B) failed paths, not
  multiplicity. Next attack: seed-fixed re-run (control + tight at
  the SAME explicit `solve` seed); the PS-R27-9 matching requirement
  stands. Checker 11/11 PASS.

## 3. G-A12 (S2 residual / 716) — adj-r27
- D-2706a (A-27a, transcendence/irrationality scoping + larger-bound
  pricing): MET (C/F3/I1). "Priced feasible route: CF rationality
  tests at $B = 10^5$ / $10^6$, dps-80, tolerance $10^{-12}$, on the
  recorded angles — priced at the measured CF-test wall, 0.001 s. No
  certified transcendence/irrationality argument applies (no exact
  $\theta$ on file — ruled out in writing for each family)." $B = 10^7$
  spans the 7200 s boundary across scaling forms (6,446–8,812 s) and
  is scaling-assumption-dependent; the scaling law is recorded as
  UNVERIFIED. The grade covers the price/scoping, not a solve.
  Next attack: larger-bound CF tests at $B = 10^5$ / $10^6$ (priced,
  Brandon's word to execute). Checker 16/16 PASS.

## 4. What did not move
- No gap closes; no grade rises; no B/F2 anywhere (single-operator
  cap). The manuscript's band value (11.5531% full grid) and the
  $D_4$ / $E_6$ readings are untouched by this run. The open fork
  stands: build reading (C), or change the substrate.
- PS-R18-4 still UNTESTED (tenth run running); PS-R19-8 disclosed,
  not resolved. AM-PENDING-R23-1 still QUEUED for Brandon's word.
- The PS-R20-8/PS-R19-7 clause is RETIRED as a per-run carry (R27-8;
  nine carries, no component list, no affordable route). The
  conditional filing rule (comp anchors 84/126/84) is preserved as a
  dormant record rule, reactivating only if a genuine producing lane
  is ever registered. Run 28 must either name an affordable
  component-list route with a price, or record the component-list
  question as CLOSED-unaffordable rather than dormant (PS-R27-12b).
- Lesson prefix for run 28: R28-F-995 / R28-S-552.
