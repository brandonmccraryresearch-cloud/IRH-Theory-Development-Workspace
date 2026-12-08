# RUN32_MANUSCRIPT_NOTES.md — IRH run 32 (2026-12-08)

Adjudicated run-32 rulings: `swarm/run32/adj/ADJUDICATION.md`
(sha256 `5dd88274bb521d9e4cd1742b2eaff7f2e44121cf06b84314351854f3570e01a5`).
Record verification: `swarm/run32/w-rec32/Vrec32_REPORT.md`
(sha256 `766680f8a5fdbdb3aa2c8af7dd5154daaf7ca3b0db4aa877672f050aef2af742`)
(CONDITIONAL GO — seven mechanical pre-merge record fixes R1–R7, no
blocking finding, no verdict changes; merge proceeds on the fixed
record).
All five gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — nineteenth consecutive run unmoved;
runs 14–32 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only. **Run 32 was closed by a
RESCUE coordinator:** the first coordinator completed lanes D-32a/D-32b/
D-32c and the E-32b control, then ended without a final answer (its last
exec session hit `output_drain_timeout`); the rescue coordinator
finished E-32b, the packets, the dispositions, the adjudication and the
close from the files. LOST: no lane verdict depends on lost material
(one machine restart fell during the reframe, ~09:46 UTC, before
launch; symlinks were restored and tool versions re-verified before the
first heavy job; no restart fell during the run). **Single-operator
caveat (every grade):** the run-32 coordinators ran the lanes, the
checkers, the verifier re-runs and the adjudication — every run-32
grade is same-operator (I1) and caps at F3; F2 is unreachable in a
passing packet this run. How to cite each run-32 result if the IRH
manuscript is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r32
- D-3201a (D-32a, tail-heaviness $H = n_{90}/\mathrm{PR}$ at
  $|q|^2 = 34$): KILL (C/F3/I1). "$H_{34}$(j0) = 1.4350/1.0738; j2 is
  the maximum on BOTH seeds (1.8853/3.8102, margins 1.3138×/1.8725×).
  The tail-heaviness is a j2 property, not a j0 property; the
  seed-disagreement needs a different mechanism entirely." All 12
  $H_{34}$ values recomputed by v-rec32 from the filed eigvecs with
  independent code (max rel diff 0.0). **PS-R32-1 CONFIRMED,
  resolution (b): as frozen, D-32a is a KILL-or-NOTDONE lane** — MET
  needs $H_{34}$(j0) to rise 74.2%/132.8% above the desk values while
  EXP-3201 §(c) sends any in-run $H$ differing from the desk by more
  than 1% relative to NOTDONE; the re-freeze removing the $H_{34}$ 1%
  gate is a LOOSENING question queued for Brandon's word, NOT applied.
  PS-R32-2 CONFIRMED: $H$ is the PS-R31-2 datum in ratio form,
  thresholds desk-fitted, not a new mechanism discovery. PS-R32-3
  CONFIRMED: the s13 max leg is a bare max at 1.3138× — the agenda's
  "no bare max" sentence is false for s13. PS-R32-4 CONFIRMED:
  $\tau_{10}$ is discordant on s36 (j0 leads at 0.2364 vs j2's
  0.1886), not neutral. Next attack: a statistic that separates j0;
  s36_j2 tail-heaviness as the next statistic to explain; re-freeze
  questions (grade the s13 max leg or drop it; explain the
  $\tau_{10}$/$H$ disagreement). Checker 29/29 PASS.
- D-3202a (D-32b, residual-gap $f$-statistic + alignment asymmetry):
  MET (C/F3/I1). "$f$ = 0.0765/0.2155 ≤ 0.25; asym = 5.788/13.894 ≥ 5
  on BOTH seeds. The residual gap is a small remainder of a
  weighting-dominated quantity; the self-alignment/weighting is
  confirmed as the mechanism of the excess's size." $f$/asym
  recomputed by v-rec32 to < 1e-9 on all six cases. Recorded as
  "weighting-dominated on the share channel; incoherent on the
  amplitude channel" (in-run $g$'s sign-inconsistent: $g_{mn}$ =
  −1.8675/−0.8118, $g_{nm}$ = +4.3701/−1.3038) — no amplitude-channel
  support is claimed for the MET gloss. PS-R32-5 CONFIRMED with the
  corrected exact bound (dasym j3 max 0.0552541005 — the seeker's
  "≤ 0.055" is off by 0.000254, verdict-neutral). PS-R32-6 QUALIFIED:
  the $W < 0$ hole (s13_j2 $W$ = −0.1787, $f$ null; the degenerate
  branch covers only $W$ = 0 exactly) is a rule-shape defect for any
  run-33 re-freeze. The MET does NOT close G-D3. Sharpest reduced
  problem: what makes j3's s36 weights overstate the null's share.
  Checker 28/28 PASS.
- D-3203a (D-32c, preconditioner-shift single-mode re-solve of mode
  4): NOTDONE, **no grade**. "The single-mode control FAILED on
  exactly one of its four pass criteria: returned residual mode 4 =
  $1.613239\times10^{-6} > 10^{-6}$ (eig/Gram pass). The harness is
  unvalidated and the target (maxiter 1200, tol $10^{-10}$,
  $c_{\mathrm{pre}}$ = 0.6) was NOT launched. No grade without a
  passing control." The price gate PASSES (683.7 s / 800 true
  iterations = 0.854625 s/iter; projection 2081.1 s ≤ 7200 s) but is
  moot. **This is NOT a stagnation finding:** the returned residual
  is a single-mode control observation, and no verdict is drawn from
  it. The control failure is structural, not a timeout/OOM/restart:
  at tol $10^{-10}$ the solver plateaus — mode 4's best accuracy is
  reached at iteration 73 and is flat through 400. PS-R32-7
  QUALIFIED: the core R31-F-1011 rate correction stands; the "true
  total 4804" corollary is struck from the record. PS-R32-8 PARKED:
  the $c_{\mathrm{pre}}$ = 0.6 re-solve did not run, so the MET-near-dead
  assessment is desk arithmetic, untested in-run. Next attack: a
  D-32c re-run whose control passes (returned residual < $10^{-6}$ at
  maxiter 400), or a different lever if the plateau persists.
  Checker 32/32 PASS (skeleton).

## 2. G-E5 (decomposition / component list) — adj-r32
- D-3205a (E-32b, the rescale itself — full-solution-set-anchored
  scales): NOTDONE, **no grade**. "The rescaled control returns 277
  distinct solutions (seed-fixed: the repeat returns identical failed
  sets and identical $N_{sol}$ = 277; codes success 277,
  `at_infinity` 10, `terminated_max_extended_steps` 3; all 13 failed
  at the endgame stage) — but BOTH rescaled extremals are absent by
  full-complex coordinate matching within 1e-6: y135 nearest distinct
  7.829e-4 (rep path 135, second-nearest 1.3e5), y221 nearest distinct
  8.339e-4 (rep path 273, second-nearest 1.3e5). The frozen rule's
  third branch fires: NOTDONE — the bulk tracks but the set differs.
  The nearest misses are ~3e-10 relative on $O(10^6)$ coordinates:
  default-tolerance tracking cannot place the extremals to 1e-6
  absolute at cond ~1e26." v-rec32 recomputed the matching with
  independent code (y135 nearest 7.82886e-4, y221 nearest 8.33927e-4).
  The tight solve was NOT run — its premise is not established, and
  the rescaled-3b premise stays open for run 33 (it is NOT recorded
  as established). The harness question PS-R31-9(b) is answered with
  a barrier, not a code: `solver.trackers[1]` is a `PolyhedralTracker`
  with no `.tracker` field — no pre-conversion TrackerCode was
  captured, and the close does not claim one was. Record gaps: the
  six E-32b auxiliary result files (control, ctrl2, harness, rescale,
  verify, verify-jl) carry no `freeze_sha256` / `freeze_utc` /
  `git_sha` / `versions` fields (the D-31c record gap recurring);
  `e32b_result.json` itself carries them. The `e32b_verify_jl.log`
  exists in the lane dir (the packet note saying no log was captured
  is corrected in `programme/RECORD_FIXES_run32.md`); the rescale and
  verify (Python) runs genuinely have no stdout logs. Next attack:
  the rescaled-3b attack on the trackable rescale; the run-33 harness
  attempt must address the PolyhedralTracker before a custom `track!`
  call can run. Checker 38/38 PASS (filled inconclusive, grade null).

## 3. What did not move
- No gap closes; no grade rises; no B/F2 anywhere (single-operator
  cap). The manuscript's band value (11.5531% full grid) and the
  $D_4$ / $E_6$ readings are untouched by this run. The open fork
  stands: build reading (C), or change the substrate.
- PS-R32-1's loosening question (re-freeze EXP-3201 without the
  $H_{34}$ 1% gate) stays QUEUED for Brandon's word. PS-R19-8 is
  DECIDED on the $PR_{34}$ statistic in run 31 (with PS-R31-1/2/3
  qualifications). PS-R18-4 is SETTLED as blocked-by-closure.
  AM-PENDING-R23-1 still QUEUED for Brandon's word.
- The $I_{\le 7}$ component-list question is CLOSED-unaffordable
  (PS-R27-12b), recorded explicitly as "no route known, on
  estimates". Reopen condition (frozen): a route priced ≤ 7200 s
  producing a component list for the full system, or Brandon's word.
  The conditional filing rule (comp anchors 84/126/84) stays a dormant
  record rule.
- The A-32a $B = 10^5$ CF test execution is still a queued loosening
  question for Brandon's word; the CF correction (ball 1
  $8.397\times10^{-11}$, ball 0 $1.163\times10^{-10}$) must be carried
  into the test execution's expected table.
- Lesson prefix for run 33: R33-F-1021 / R33-S-575.
