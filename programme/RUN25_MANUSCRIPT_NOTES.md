# RUN25_MANUSCRIPT_NOTES.md — IRH run 25 (2026-12-07)

Adjudicated run-25 rulings: `swarm/run25/adj/ADJUDICATION.md`
(sha256 `0a1ead88556b0add8d0c5a492d77ff17c71c68a92a1696561c725b0fd04e4754`,
rulings R25-1..R25-5).
Record verification: `swarm/run25/w-rec25/Vrec25_REPORT.md` — **GO
(unconditional)**: no blocking finding, no record fix required; merge
proceeds on the record as filed.
All three gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — twelfth consecutive run unmoved;
runs 14–25 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; LOST: none unaccounted (three
runtime restarts; losses only in-progress partial work, attempt logs
preserved — see `programme/RECORD_FIXES_run25.md`). **Single-operator
caveat (every grade):** the run-25 coordinator ran the lanes, the
checkers, the verifier re-runs and the adjudication — every run-25
grade is same-operator (I1) and caps at F3; F2 is unreachable in a
passing packet this run. How to cite each run-25 result if the IRH
manuscript is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r25
- D-2501a (D-25a, SUB_K $= 2$ re-solve, corrected staging): MET
  (C/F3/I1). "Mode 21 RE-SOLVED at resid $8.74\times10^{-7} <
  10^{-6}$ (was carried at $3.70\times10^{-6}$); modes 22/23 pass;
  $\lambda_{\min}$ unchanged; identity not swapped ($|\Delta
  \lambda_{21}| = 6.94\times10^{-11} \ll$ pair gap)." The
  subspace-starvation mechanism (PS-R23-11) is CONFIRMED — read on the
  experiment as run (6-column 2-mode solve with 21–22 free + 3-column
  single-mode solve for 23 vs locked 21, 22), per the prereg. Target
  EXIT=0, wall 19:45.63; checker 22/22 PASS.
- D-2502a (D-25b, even-$|q|^2$ transfer statistic): KILL-coupling +
  KILL-channel-closed (C/F3/I1, both sub-questions). "Even-$|q|^2$
  statistic diffuse on both clusters (median peaks $\le 8.72\times
  10^{-7} \ll 0.02$); exact Frobenius ratio $C = 8.61644\times
  10^{-17}$, numerically zero by parity — 72↔73 channel CLOSED at
  1%." Parity proves the exact value is 0; the number is FFT
  roundoff. The 72↔73 observable's statistic, criterion, shell pairs,
  $10^{-12}$ degenerate trigger, and null-contrast rule were frozen in
  EXP-2502 v2 before the target ran. Null diffuse; control agrees.
  Next attack: a shell-resolved statistic — a larger transfer set is
  not the next attack.
- D-2503a (D-25c, residual-vs-tol floor curve): MET (C/F3/I1).
  "Floor quantified — fit gives $F = 2.177074918525871\times10^{-7}$,
  $A = 0.45502712617455787$, max rel resid 1.03% < 10%." The grade
  covers the floor value AS A FITTED QUANTITY with mixed provenance
  stated (ruling R25-1, accepted by v-rec25): only the $10^{-6}$ point
  was measured in-run; the $10^{-8}$ / $10^{-10}$ points are cited
  record values, byte-verified. The PS-R23-8 exception is specific to
  D-2503a — NOT a general licence to cite record values into fits.
  Next attack: a model distinguishing floor-limited from
  tolerance-limited residuals, not a re-fit.

## 2. G-E5 (decomposition / component list) — adj-r25
- D-2504a (E-25a, NID pilot re-price, AFFINE): KILL priced-infeasible,
  **no grade**. "Validation EXIT=0; probe timed out with no progress
  data → LAUNCH-FULL; stage-1 attempt 2 timed out at 7200 s with
  39,969/865,523 paths (4.62% < 40%), rate ~370–410/min. Rate
  extrapolation: Ŵ = 155,915 s, full $4\hat W$ = 623,660 s > 72,000 s."
  $K = 4$ filed with work-counting arithmetic before the heavy job;
  branch precedence frozen before running (timeout alone does not fire
  KILL; only the rate extrapolation does); the KILL fires even at
  $K = 2$. Full pilot priced at ~173 h at the measured rate; a larger
  cap or cheaper route is Brandon's word. The PS-R20-8 / PS-R19-7
  lift-vs-cover clause carries to run 26 (no component list produced).
- D-2505a (E-25b, independent re-implementation of the SYSTEM
  CONSTRUCTION): MET, C/F3/I1. "Eval exact ($|d| = 7.11\times
  10^{-15}$), per-poly diff 0/716 all ways, reserialize 0/7169, count
  7169/7169." FD is noise-limited (re-evaluated at a second $h$
  in-run, $\Delta_{FD} = 3.41\times10^{-8}$); the verdict rests on
  eval-exact + count + diffs 0/716. Shared vs independent inputs were
  named and a per-poly-diff adjudicator frozen pre-run (not invoked —
  diffs 0). Agreement covers code-level error only: the phase
  convention remains unvalidated (shared by construction) — a
  manuscript cross-check is the open item, not another
  re-implementation.

## 3. G-A12 (S2 residual / 716) — adj-r25
- D-2506a (A-25a, refinement-stability at $10^{-10}$/dps-80): MET
  (C/F3/I1). "All 3 points OFF-LOCUS at $10^{-10}$/dps-80 (821:
  241834; 795/798: 369242; 784: 875855); certified at two precisions."
  Confirmation of stability, not a closure step — the S2 residual is
  unchanged (3 boundary points, all ARC-CONFIRMED, per R22-S-519).
  No further refinement lane is registered: a third precision would be
  re-measurement without a mechanism question.

## 4. What did not move
- No gap closes; no grade rises; no B/F2 anywhere (single-operator
  cap). The manuscript's band value (11.5531% full grid) and the
  $D_4$ / $E_6$ readings are untouched by this run. The open fork
  stands: build reading (C), or change the substrate.
- PS-R18-4 still UNTESTED (eighth run running); PS-R19-8 disclosed,
  not resolved. AM-PENDING-R23-1 still QUEUED for Brandon's word.
- Lesson prefix for run 26: R26-F-980 / R26-S-537.
