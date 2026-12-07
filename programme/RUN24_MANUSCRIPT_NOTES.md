# RUN24_MANUSCRIPT_NOTES.md — IRH run 24 (2026-12-07)

Adjudicated run-24 rulings: `swarm/run24/adj/ADJUDICATION.md`
(sha256 `f9a65d5f98c45e05dec1535ccc20941592a9ab15cbe0a03a15bf316f0e738f7c`).
Record verification: `swarm/run24/w-rec24/Vrec24_REPORT.md` (GO
CONDITIONAL — no blocking finding; mechanical pre-merge fixes R1–R2
and text-only findings T1–T6, all applied; merge proceeds on the
fixed record).
All three gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — eleventh consecutive run unmoved;
runs 14–24 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; LOST: none unaccounted (four
runtime restarts ~07:44, ~09:39, ~11:57, ~13:49Z; losses only
in-progress partial work, attempt logs preserved — see
`programme/RECORD_FIXES_run24.md`). **Single-operator caveat (every
grade):** the run-24 coordinator ran the lanes, the checkers, the
verifier re-runs and the adjudication — every run-24 grade is
same-operator (I1) and caps at F3; F2 is unreachable in a passing
packet this run. How to cite each run-24 result if the IRH manuscript
is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r24
- D-2401a (D-24a, SUB_K $= 2$ re-solve): NOTDONE (staging error),
  **no grade**. "The SUB_K $= 2$ solves passed on the three modes they
  touched, but the load-bearing mode 21 ($0.235274643223$, resid
  $3.7\times10^{-6}$) was never re-solved — the truncated checkpoint
  already contained it." The subspace-starvation mechanism (PS-R23-11)
  is UNTESTED by this lane; PS-R24-1 carries to run 25. Checker rc=1
  (staging-error flag). Run-25 registration: re-stage + re-run,
  excluding $0.235274643223$; AM-R24-D24a-2of3 rule applies.
- D-2402a (D-24b, inter-shell coupling): NOTDONE (statistic
  degenerate), **no grade**. "The $|q|^2 = 31$ statistic is identically
  zero by a parity selection rule — $O_q = 0$ for all 256 transfers,
  both sectors; no $\langle\psi, T_q\psi\rangle$ can detect 72↔73
  coupling at all." The coupling question is UNANSWERED by this
  instrument, not refuted — a KILL would be unsound. Run-25
  registration: a parity-allowed observable (even $|q|^2$, e.g. 30,
  32); for 72↔73, a different observable entirely.
- D-2403a (D-24c, tol-$10^{-10}$ re-solve): KILL (attainability at tol
  $10^{-10}$), C/F3/I1. "Ratio $1.082\times10^{-5} \ge 10^{-5}$ at tol
  $10^{-10}$; resid_abs[4] unchanged to 6 digits from tol-$10^{-8}$ —
  double-precision floor CONFIRMED (PS-R24-5)." The absolute-residual
  reading is unattainable at tol $10^{-10}$; the RELATIVE-residual
  reading (R22-F-962) stands. AM-PENDING-R23-1 stays QUEUED for
  Brandon's word (D-24c KILLed, so its premise-correction entry does
  not apply). Run-25 registration: residual-vs-tol floor curve
  ($10^{-6}, 10^{-8}, 10^{-10}$ fitted for a floor). Checker AGREE.

## 2. G-E5 (decomposition / component list) — adj-r24
- D-2404a (E-24a, numerical irreducible decomposition pilot):
  NOTDONE (timeout on the priced pilot), **no grade**. "Priced pilot
  timed out at 1800 s (EXIT=124; witness solve alone exceeds 1800 s);
  the frozen $>10\times$ priced-infeasible rule cannot fire on a
  measured wall of $>1800$ s only." **New record fact:** the
  $I_{\le 7}$ system is AFFINE, not homogeneous (degrees 0..7) —
  corrects no earlier statement; the run-25 re-price uses affine
  sections and affine witness sets. Run-25 registration: re-price
  with a longer cap (up to 7200 s) and/or a cheaper solve route; the
  $10\times$ rule stands frozen. The PS-R20-8 / PS-R19-7 lift-vs-cover
  clause carries to run 25.
- D-2405a (E-24b, chunking-independence check): MET, C/F3/I1. "The
  independent re-implementation reproduces the filed maxima exactly
  (diffs 0); eval $|d| = 7.11\times10^{-15}$, FD $|d| = 3.44\times
  10^{-9}$, count 7169/7169." This closes the PS-R24-9 finding: the
  original E-24b kill condition was unreachable by construction, and
  the lane was re-frozen (AM-R24-E24b-refreeze, before running) to an
  independent re-implementation of the max-reduction — a test that can
  actually fail. Blemish: the FD max is noise-dominated at $h = 10^{-6}$
  (R24-S-531). The residual circularity stands (phase convention and
  polynomial system remain unvalidated — PS-R24-10 ADDRESSED, not
  discharged). Run-25 registration: an independent re-implementation
  of the system construction, for the systematic-error question.
  Checker AGREE.

## 3. G-A12 (S2 residual / 716) — adj-r24
- D-2406a (A-24a, per-point arc-mechanism certification): OFF-LOCUS
  on all points (arc CERTIFIED), C/F3/I1. "All 4 cells OFF-LOCUS at
  deltas to $10^{-8}$ + dps-50 at $10^{-8}$; all 3 distinct points
  arc-mechanism CERTIFIED; S2 residual unchanged." The 4 cells cover
  the same 3 residual points (795/798 share $y = (1/2,1/2,0)$). The
  arc certification is at a strictly finer precision than A-23b's
  ($10^{-8}$ + dps-50 vs $10^{-6}$) and confirms the classification
  rather than overturning it — per the run-22 standing rule
  (R22-S-519) boundary arc-mechanism points do NOT drop the S2 cell
  residual, so the residual stays 3 boundary points, all
  ARC-CONFIRMED. (Record clarification in
  `programme/RECORD_FIXES_run24.md` item 4: EXP-2406 §(c) / prereg
  "OFF-LOCUS can drop them" is in tension with the standing rule and
  does not apply to boundary arc-mechanism points.) Checker AGREE.

## 4. What did not move
- No gap closes; no grade rises; no B/F2 anywhere (single-operator
  cap). The manuscript's band value (11.5531% full grid) and the
  $D_4$ / $E_6$ readings are untouched by this run. The open fork
  stands: build reading (C), or change the substrate.
- PS-R18-4 still UNTESTED (seventh run running); PS-R19-8 disclosed,
  not resolved. AM-PENDING-R23-1 still QUEUED for Brandon's word.
- Lesson prefix for run 25: R25-F-975 / R25-S-532.
