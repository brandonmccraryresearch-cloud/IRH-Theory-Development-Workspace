# RUN30_MANUSCRIPT_NOTES.md — IRH run 30 (2026-12-08)

Adjudicated run-30 rulings: `swarm/run30/adj/ADJUDICATION.md`
(sha256 `b718d9a82b3e201947767ec154515076188953739e7c52224dfedf75a5ef7a20`).
Record verification: `swarm/run30/w-rec30/Vrec30_REPORT.md`
(sha256 `2f11d2978bbda8f3db6e1b178690db1fd6bd275fbb5e0c324f87d436f257b9d3`)
(CONDITIONAL GO — six mechanical pre-merge record fixes R1–R6, no
blocking finding, no verdict changes; merge proceeds on the fixed
record).
All five gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — seventeenth consecutive run unmoved;
runs 14–30 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; LOST: none unaccounted (two
machine restarts fell this session, ~03:43 UTC and ~05:50 UTC
2026-12-08; symlinks were restored and tool versions re-verified before
each heavy job; D-30c first target killed by the ~05:50 UTC restart,
re-run from the same truncated checkpoint; D-30a first target crashed
on a patch defect, fixed, re-run fresh; E-30b first Singular factor
invocation hung on stdin, SIGTERMed, re-run with stdin closed; A-30a
first CF script used the wrong angles, deleted and redone; see
`programme/RECORD_FIXES_run30.md`). **Single-operator caveat (every
grade):** the run-30 coordinator ran the lanes, the checkers, the
verifier re-runs and the adjudication — every run-30 grade is
same-operator (I1) and caps at F3; F2 is unreachable in a passing
packet this run. How to cite each run-30 result if the IRH manuscript
is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r30
- D-3001a (D-30a, per-mode fragility score at $|q|^2 = 34$ vs 30):
  NOTDONE, **no grade**. "The twelve fragilities $f = 1 - S_{34}/S_{30}$
  (s13: j0 0.8755, j1 −0.0189, j2 0.9626, j3 0.9092, j4 −0.2609, j5
  0.4990; s36: j0 0.3239, j1 −0.1041, j2 0.7163, j3 0.9222, j4 0.3174,
  j5 0.3741) reproduce the filed shares exactly. MET fails and KILL
  fails → NOTDONE." PS-R30-1 CONFIRMED: MET was mathematically
  impossible on the filed 34-shares (needs $f(\mathrm{j0}) >
  1.9252/1.8445 > 1$, but $f \le 1$ always); KILL was dead too. The
  reframe's "larger decisive region" is false for this rule as frozen
  (decisive region is 0 patterns) — the fourth NOTDONE-by-design on
  this rule family, and this time the defect was in the re-frame
  itself. PS-R30-2 CONFIRMED (fragility clusters by 30-top label: all
  (69,73)-tops $f > 0.7$, all (73,73)-tops $f < 0.5$). PS-R30-4 MOOT
  (KILL did not fire); it stands as a run-31 rule-shape note (KILL
  constrains neither j1 nor j2). Next attack: re-frame the RULE
  computing its decisive region from the filed shares BEFORE freezing,
  with the KILL-side j1/j2 loophole closed. Checker 67/67 PASS.
- D-3002a (D-30b, corrected uniformized-null mechanism test, full
  diagonal profile): KILL (C/F3/I1). "The corrected construction
  $\sqrt{p_a \cdot S / N_a}$ validates in-run at 2.37e-14 / 2.39e-14
  (tol 1e-9); $R^U = 1.9161 \le 2$ and profile agreement $A = 3/8 \le
  4$ → M1 is REFUTED as sufficient — the excess NEEDS the within-shell
  power distribution; the mechanism is concentration, not shell
  totals (scoped to s13_j3)." The KILL is over-determined (five
  channels miss by > 1 dex); the (69,69) channel reads 0.5867 vs j3's
  0.0054 (108×, structural, not phase noise). PS-R30-5 CONFIRMED: MET
  was unreachable under the frozen 1% gate (mean $R^U \ge 5$ AND $A
  \ge 6$ while the same EXP requires the same mean to reproduce 1.9161
  within 1%); the dead MET branch does not unsound the KILL. The
  desk-prediction check PASSED (rel 1.006e-05). The phase-averaged
  $R_{aa}$ cross-check giving $A = 3$ on the same three channels is
  v-rec30's independent computation
  (`w-rec30/vrec30_psr306_crosscheck.py`), not a lane file. Next
  attack: quantify within-shell concentration (e.g. the
  $|\hat\psi|^2$-weighted transfer degree within shell 73), plus the
  s36_j3 counterpart test. The gate/threshold re-freeze is a LOOSENING
  question for Brandon unless it tightens. Checker 36/36 PASS.
- D-3003a (D-30c, floor mechanism: maxiter-1200 test): KILL (C/F3/I1)
  **with a narrowed grade — returned residual only**. "Returned
  residual $r_{1200} = 2.1999396041378692\times10^{-7}$ is within 10%
  of the floor $F = 2.19992\times10^{-7}$; the frozen rule fires KILL."
  **The grade covers ONLY the returned-residual fact under the frozen
  rule's letter, NOT the stagnation mechanism.** The "genuine
  stagnation" gloss is refuted by the lane's own log: at iteration 1200
  mode 4's residual was $3.45\times10^{-8}$, BELOW the MET threshold
  $1.1\times10^{-7}$, while assembled mode 1 diverged to $3.02\times
  10^{-5}$, dragging the mean so scipy kept iteration 81. Mode 4 did
  NOT stagnate at the floor; the stagnation is in the mean-based
  best-iterate SELECTION. The quantity the EXP set out to test ("does
  mode 4's residual move with $3\times$ the iterations") in fact moved
  below the MET bar. The lane result JSON still states the refuted
  gloss verbatim; the merge record (`RECORD_FIXES_run30.md` ruling 2)
  supersedes it. The "F keeps its floor interpretation" sentence is
  read as the *returned-residual* floor. Next attack: per-mode
  best-iterate selection or a single-mode re-solve of mode 4 — NOT
  preconditioner/orthogonalization. Checker 23/23 PASS.

## 2. G-E5 (decomposition / component list) — adj-r30
- D-3005a (E-30b, seed-fixed multiplicity excess $b = 0$ via the msolve
  elimination route + certified exact count): MET (C/F3/I1). "The
  seed-fixed multiplicity/count facts are the 277 exact solutions:
  msolve grevlex staircase 277, HC control 277 (seed 2805), seed-fix
  verified by an identical repeat, msolve -e 7 elimination degree 277,
  elimination polynomial univariate in b3, squarefree on factorisation
  (nfactors=2, mults=1,1, b=0, mult_sum=2). $g = 277 - 277 = 0$; $a =
  275 - 277 = -2$; $b = 0$; certified True. The tight run and the 3b
  tolerance test both lose exactly paths 135/221 with
  `terminated_accuracy_limit` — the 3b determination 'NOT (only) a
  tolerance artifact' stands." PS-R30-10 CONFIRMED: the extremal-pair
  structure is as filed (norms 1.015341e+07 / 9.723067e+06 vs next
  2.639772e+04, 368.3× gap; $|b_0|$ 1.641496e-09 / 1.726806e-09 vs
  next 1.104e-03, only two with $|b_0| < 10^{-6}$). PS-R28-9 scope
  stated: grades the seed-fixed multiplicity/count facts, NOT the
  sourcing of the original 2 (the probe's 275 stays unexplained). The
  packet's negative control (`e30b-decide-negctrl`, perturbed factor
  log b=2, verdict flips MET → KILL) is a real executed control —
  executed ~07:22 UTC during packet building, NOT in-run (the packet
  blemish omits this timing; see `RECORD_FIXES_run30.md` R2). Next
  attack: variable rescaling / extended-precision endgame for the
  extremal paths 135/221. Checker 21/21 PASS.

## 3. G-A12 (S2 residual / 716) — adj-r30
- D-3006a (A-30a, $B = 10^5$ CF test as a standalone execution packet):
  MET (C/F3/I1). "The grade covers the proposal, not a $B = 10^5$
  execution ($B = 10^5$ test NOT executed; $B = 10^7$ excluded)."
  PS-R30-11 SETTLED as a table correction, verified three ways and
  independently recomputed by v-rec30 with exact `Fraction`
  arithmetic: the filed Dirichlet table's numbers are wrong (ball 1
  $2.35\times$ too small, ball 0 $3.22\times$ too large); the OPERATIVE
  expected table is ball 1 $8.397410\times10^{-11}$, ball 0
  $1.162711\times10^{-10}$ (headrooms $84\times$/$116\times$, not
  $35.7\times$/$374\times$; cross-ball ratio $1.385\times$, not
  $10.48\times$). The $B = 10^6$ straddle sentence is FALSE — BOTH
  balls cross below $10^{-12}$ at $B = 10^6$ (ball 1
  $6.875533\times10^{-13}$, ball 0 $3.538121\times10^{-13}$), so $B =
  10^6$ is Dirichlet-typical for both. The conclusion (both balls
  above $10^{-12}$ at $10^5$) survives, so the MET stands on the
  corrected table. The packet headline still quotes the wrong numbers
  and `a30a_result.json` still carries the false straddle sentence —
  the merge record states the corrected table; the files were not
  silently edited. Next attack: execute the $B = 10^5$ CF test — still
  a queued loosening question for Brandon's word; the CF correction
  must be carried into the test execution's expected table. Checker
  33/33 PASS.

## 4. What did not move
- No gap closes; no grade rises; no B/F2 anywhere (single-operator
  cap). The manuscript's band value (11.5531% full grid) and the
  $D_4$ / $E_6$ readings are untouched by this run. The open fork
  stands: build reading (C), or change the substrate.
- PS-R18-4 is SETTLED as blocked-by-closure (its cheapest test needs
  exactly the component list closed as unaffordable). PS-R19-8 stays
  PARKED to run 31 (lives on in D-30a's $o_q$ concentration).
  AM-PENDING-R23-1 still QUEUED for Brandon's word.
- The $I_{\le 7}$ component-list question is CLOSED-unaffordable
  (PS-R27-12b, R30-7), recorded explicitly as "no route known, on
  estimates". Reopen condition (frozen): a route priced ≤ 7200 s
  producing a component list for the full system, or Brandon's word.
  The conditional filing rule (comp anchors 84/126/84) stays a dormant
  record rule.
- Lesson prefix for run 31: R31-F-1011 / R31-S-565.
