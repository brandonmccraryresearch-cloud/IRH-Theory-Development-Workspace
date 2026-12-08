# RECORD_FIXES_run27.md — IRH run 27 end-of-run record

Branch `run27/record-end`, cut from main `9ac4f41` (the run-26 merge).
Adjudicated run-27 rulings: `swarm/run27/adj/ADJUDICATION.md`
(sha256 `0ec36152108b5f9e0236fcd55a456b0e45243626bece3fde7433016961793f1c`),
lesson-number assignment `swarm/run27/adj/LESSONS_ASSIGNMENT.md`
(sha256 `a74231a408c3a281f6ab505762e8232c0526c2ca2e866b2b39dc85a380fca767`).
Verifier reports: `swarm/run27/w-gd3/Vgd3_REPORT.md`
(sha256 `5cefa1165cf602fb618a05c3edc3cb7d2a2ebfc4c8dd008ab13464396fe91e6b`),
`swarm/run27/w-ge5/Vge5_REPORT.md`
(sha256 `4fc3c7c8caaf7900a46c8a003e3f0795a3666d5da11f4454cf6216795f340779`),
`swarm/run27/w-ga12/Vga12_REPORT.md`
(sha256 `e8a79438df1c135e80500ebf006a6c869f06a56a99aeb67d3b93f0ba73a1ead8`)
(single-operator re-runs, disclosed; local compute only).
Record verification: `swarm/run27/w-rec27/Vrec27_REPORT.md`
(sha256 `fd2583f87968f3eb677c398d52afdb839037cea463d6397d12196513917e91c8`)
— CONDITIONAL GO: three mechanical pre-merge record fixes (R1–R3), no
blocking finding; merge proceeds on the fixed record.
Review packets: `swarm/run27/w-gd3/review_D-2701a/review.json`,
`swarm/run27/w-gd3/review_D-2702a/review.json`,
`swarm/run27/w-gd3/review_D-2703a/review.json`,
`swarm/run27/w-ge5/review_D-2704a/review.json`,
`swarm/run27/w-ge5/review_D-2705a/review.json`,
`swarm/run27/w-ga12/review_D-2706a/review.json`
(6 packets PASS `check_record.py`; D-2704a, D-2705a are skeletons
only — outcome inconclusive, grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only.
**LOST: none unaccounted.** One machine restart 2026-12-07 ~23:43 UTC
(mid-run, during the D-27b target): no lane work lost — the target
resumed from its checkpoint and finished; all six lane results/checkers
are in files with EXIT=0. `/usr/local/bin` symlinks wiped; restored and
tool versions re-verified (julia 1.11.7, msolve 0.9.5, Singular 4.4.1,
conda Python 3.11.16, system Python 3.12.3). Attempt logs preserved, no
data lost. No merged record depends on lost evidence.
**Single-operator caveat (every grade):** the run-27 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-27 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 9ac4f41 | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run27/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Fourteenth consecutive run with the count unmoved; runs 14–27
have closed zero gaps. Four claims graded at C/F3/I1 (D-2701a KILL,
D-2702a KILL, D-2703a MET, D-2706a MET); two NOTDONE with no grade
(D-2704a, D-2705a). No claim upgraded to B/F2 this run
(single-operator cap). All three gaps stay OPEN.

## Record rulings (this run — flag prominently)

1. **RUN26_REPORT 4/12 — CORRECTED (R27-9).** RUN26_REPORT's statement
   that (73,73) was "top in 4/12 modes" is REFUTED as a report error.
   `d26b_result.json` shows 6/12 on both `top_stat` and `top_full`
   (s13_j1, s13_j4, s13_j5, s36_j1, s36_j4, s36_j5), and the run-27
   in-run recomputation gives 6/12 on both binnings. The corrected
   figure is 6/12. s36_j0's top remains binning-dependent (73-tail
   stat vs 73-other full); D-27a froze tops to $U_{\mathrm{stat}}$.
2. **D-27a KILL with unreachable MET branch — SOUND (R27-1).** The
   pattern-seeker's BLOCKING finding (PS-R27-1: the MET branch cannot
   fire if the control passes) was confirmed by the coordinator's own
   desk check on the recorded values before the target ran, and the
   lane ran as framed with no re-freeze — a live MET branch would have
   weakened the kill condition and needed Brandon's word. The KILL
   (3/6 pass, j0/j1 failing exactly as predicted, control passed) is
   the settling test and CONFIRMS the proposition. The KILL says
   nothing beyond what the recorded numbers already said; the lane's
   value is the recomputation check itself.
3. **D-27b KILL — SOUND (R27-2).** Median $R = 0.6848 \le 1.25$ with
   $R_{\mathrm{null}} = 0.9092$ (within 0.10 of 1, so the PS-R27-4
   loose-calibration NOTDONE does not fire). The power-proportional
   null is refuted as a general coupling detector (tail-pair $R \approx
   15488$ on the null itself) but the (73,73) channel specifically
   calibrates well, so the frozen verdict on the diagonal stands,
   qualified by this finding. The (69,73) median (1.4390) exceeds its
   null MORE than the diagonal does — no diagonal-specific excess.
4. **D-27c MET — R25-1 EXTENSION, v-rec27 to rule (R27-3).** The fit
   cites ALL FOUR tol points under R25-1: the tol $10^{-6}$, $10^{-8}$
   and $10^{-10}$ points are cited with file + sha, and the tol
   $10^{-7}$ point is a prior-run (run-26) point, also cited with file
   + sha. R25-1 as recorded for D-2503a covered 1 new + 2 cited
   points; this is a NEW named extension (3 cited + 1 prior-run
   point), recorded explicitly as specific to D-2703a in the packet's
   decisionTrace (`citation` field) and in the target input manifest.
   Deciding number: the 3-cited-only fit moves $F$ by only 0.176% —
   the prior-run point is NOT load-bearing. The grade covers the fit
   as a fitted quantity, not a re-measurement.
5. **E-27a NOTDONE — SOUND (R27-4).** The probe logs carry zero
   per-path failure lines, so no diagnosis is possible from the
   record; the lane files NOTDONE with the missing evidence named and
   a diagnostic probe priced ($\sim$102 s) for Brandon's word. The
   90% completeness bar is recorded as ARBITRARY (no derivation on
   file; the run-26 checker's corrected non-frozen gate R26-3
   resurrected as a frozen threshold); the verdict is stated in raw
   fractions.
6. **E-27b NOTDONE — SOUND (R27-5).** The HC control failed to
   reproduce the probe (277 distinct / 13 failed vs 275 / 15 failed),
   so per the frozen EXP the lane stops NOTDONE without the tight
   re-run or the factorisation — neither was executed. The control
   repeat (ctrl2) also gives 277 with the same solution set but a
   completely disjoint failed-path set: per-path failures are
   seed-dependent, the solution set is stable at 277, and the probe's
   275 is the outlier. Sub-finding (not a verdict): the source of the
   2 is most likely (B) failed paths, not multiplicity.
7. **A-27a MET grades a price — SOUND (R27-6).** Frozen in EXP-2706:
   MET iff a candidate route prices ≤ 7200 s; the grade covers the
   price/scoping, not a solve. The $B = 10^5$ / $10^6$ price (0.001 s)
   is measured, not scaled. The $B = 10^7$ candidate spans the 7200 s
   boundary across scaling forms and is scaling-assumption-dependent;
   the scaling law is recorded as UNVERIFIED. No certified
   transcendence argument applies (no exact $\theta$ on file).
8. **PS-R20-8/PS-R19-7 clause RETIRED (R27-8).** The per-run carry is
   RETIRED after nine carries with no component list and no affordable
   route. The conditional filing rule (comp anchors 84/126/84) is
   preserved as a dormant record rule in the reframe and
   `coord/STATE.md`, reactivating only if a genuine producing lane is
   ever registered. No tenth carry. Run 28 must either name an
   affordable component-list route with a price, or record the
   component-list question as CLOSED-unaffordable rather than dormant
   (PS-R27-12b).

## v-rec27 findings (fixed 2026-12-08, before merge)

- **R1 — PS-R27-11 "smallest gap" premise is FALSE; disposition
  corrected to QUALIFIED.** The SUPPORTED disposition rested on the
  sentence (in `coord/PS_ANSWERS.md` §PS-R27-11, `w-gd3/Vgd3_REPORT.md`
  ~l.38, and `d27a_result.json` `ps_r27_11.finding`) that j0's gaps
  "are the smallest s13 gap among modes". On the lane's own numbers
  this is false: j3 has the smallest s13 gap (0.0389 < j0's 0.0923)
  and j2 the smallest s36 gap (0.0378 < j0's 0.1687); j0's s36 gap is
  the second-largest. Worse, j3 is a direct counterexample to the
  simple reading — the smallest gaps on both seeds, yet its label is
  stable. The near-degeneracy mechanism for j0 is not refuted, but it
  is NOT ESTABLISHED by the gap comparison as stated. Fixed: the
  disposition in `coord/PS_ANSWERS.md` §PS-R27-11 and the summary
  table in `coord/PROPOSITIONS.md` now read QUALIFIED — not
  established by the gap comparison; deciding test pending (run 28)
  — with the corrected gap numbers in the text. The evidence files
  (`d27a_result.json`, `Vgd3_REPORT.md`) are NOT edited; this erratum
  and the v-rec27 report are the audit trail. No lane verdict, grade,
  count, or packet outcome turns on PS-R27-11.
- **R2 — `d27b_result.json` `ps_r27_3.reading` is a stale template
  string contradicting its own numbers (erratum).** `d27b_target.py`
  (l.164) writes `ps_r27_3.reading` as a hardcoded static string
  ("null ratios cluster near 1 on every pair -> null SUPPORTED as a
  coupling detector for this statistic...") unconditionally,
  regardless of the computed values. The computed field in the same
  object is `null_R_all_max_dev_from_1 = 15486.68` — the null is
  REFUTED as a general detector. The packet, both verifier reports,
  the adjudication (R27-2), the close report, and this file state the
  correct reading, and the checker checks only the numeric field, so
  no verdict, grade, or packet outcome depends on the stale string.
  The result JSON is NOT edited; the packet / adjudication reading
  governs.
- **R3 — Branch header + v-rec27 citation line.** The header's
  "Branch `run27/record-end`" now describes a real branch: created
  from main `9ac4f41` with this file committed there, per the run-26
  precedent. The record-verification line now cites
  `swarm/run27/w-rec27/Vrec27_REPORT.md` (sha256 `fd2583f8…`,
  CONDITIONAL GO).
- **T1 — text-only:** D-27b checker attempt-1 log overwritten by the
  re-run; only the correction record in Vgd3_REPORT.md preserves it.
  Disclosed in the adjudication. No action; future runs should
  preserve attempt logs under distinct names.
- **T2 — text-only:** skeleton packets D-2704a / D-2705a record their
  planned runs as "not executed yet", although the E-lane controls,
  targets, decides, and checkers did execute in-run (logs + result
  JSONs, all EXIT=0). Identical to the run-26 skeleton precedent; no
  grade depends on it. No fix required; note for a future
  packet-builder revision.
- **T3 — text-only:** `d27c_result.json` `p_identifiability` is a
  disclosed static rule string (packet blemish, R27-F-993); the
  computed numbers (CI, 10% range, fixed-$p$ fits) are the evidence.
  No fix required.
- **T4 — text-only:** A-27a "0.001 s" is the measured CF-test wall at
  $B = 10^4$ (0.000704 s) rounded up, applied as the $B = 10^5/10^6$
  price on the stated same-order basis, not a direct timing at those
  bounds. The basis is explicit in `a27a_result.json` `prices` and in
  the packet. No fix required.

## Pattern-seeker dispositions (filled at close)

`swarm/run27/coord/PS_ANSWERS.md` and the `coord/PROPOSITIONS.md`
summary table are filled for all 12 rows at close (no PENDING remains):
PS-R27-1 CONFIRMED, PS-R27-2 CONFIRMED (report error; binning frozen),
PS-R27-3 CONFIRMED in general, qualified for the diagonal, PS-R27-4
REFUTED for this lane, PS-R27-5 REFUTED in its strong form, PS-R27-6
SETTLED as a recorded extension (v-rec27 to rule), PS-R27-7 CONFIRMED,
PS-R27-8 CONFIRMED as recorded-arbitrary bar, PS-R27-9 MOOT for this
run (matching requirement stands for run 28), PS-R27-10 REFUTED for
$B = 10^5/10^6$ and CONFIRMED for $B = 10^7$ and transcendence,
PS-R27-11 QUALIFIED — not established by the gap comparison; deciding
test pending (run 28) (corrected per v-rec27 R1; see v-rec27 findings
below), PS-R27-12 SETTLED ((a) recorded; (b) registered
for run 28).

## Run-28 registrations (carried, not merged as rulings)

- PS-R27-1 finding: D-27a's MET branch is dead as framed — reframe run
  28's per-mode test with a live MET branch or drop it (needs Brandon's
  word if it weakens a kill condition).
- D-27b next attack: the j3 diagonal excess ($R \approx 10$ in both
  seeds) — the sharpest reduced problem for the leak's origin.
- D-27c next attack: a fifth discriminating point at tol $3\times10^{-7}$.
- E-27a next attack: the diagnostic probe (per-path return codes +
  coordinates on (i-b), priced $\sim$102 s) for Brandon's word.
- E-27b next attack: seed-fixed re-run (control + tight at the SAME
  explicit `solve` seed) + the msolve/HC 277-vs-275 question now
  reframed by the seed finding; PS-R27-9 matching requirement stands.
- A-27a next attack: larger-bound CF tests at $B = 10^5$ / $10^6$
  (priced, Brandon's word to execute).
- PS-R27-12b: name an affordable $I_{\le 7}$ component-list route with
  a price, or record the component-list question as CLOSED-unaffordable.
- PS-R27-11: perturbed-j0 test (perturb j0's statistic; check whether
  its top flips while j3/j4/j5's do not).
- Restarts: restore symlinks + verify versions after every restart;
  read uptime from the machine before claiming no restart fell.
- Lesson prefix for run 28: R28-F-995 / R28-S-552.
