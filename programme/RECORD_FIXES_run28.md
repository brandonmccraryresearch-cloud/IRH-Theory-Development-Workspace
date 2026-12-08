# RECORD_FIXES_run28.md — IRH run 28 end-of-run record

Branch `run28/record-end`, cut from main `a96b983` (the run-27 merge).
Adjudicated run-28 rulings: `swarm/run28/adj/ADJUDICATION.md`
(sha256 `88156ab72b2df3d62807f1c6fb9a6ed4a5c0d37dd5d7ded8ee3abb9f2e301eab`),
lesson-number assignment `swarm/run28/adj/LESSONS_ASSIGNMENT.md`
(sha256 `eea3deb18d34f90d6ee9d13c1b8e695e06de3fa753c30bf64b643e05d5b5e9a3`).
Verifier reports: `swarm/run28/w-gd3/Vgd3_REPORT.md`
(sha256 `54874564b3828ee8f11fd0f36b376d9e4cbe3add50cfa0486cdf7c2f05fa080b`),
`swarm/run28/w-ge5/Vge5_REPORT.md`
(sha256 `679ec881f6f2ec76091aedbbeee11afdc0f8f95fae784eb75e55e1d16975855f`),
`swarm/run28/w-ga12/Vga12_REPORT.md`
(sha256 `4831909914383422c237ab919fbd071fa420170f7743458fce59f3bc871ad333`)
(single-operator re-runs, disclosed; local compute only).
Record verification: `swarm/run28/w-rec28/Vrec28_REPORT.md`
(sha256 `48efcb689d3faf77bdefad05d5f6af28da5a4d734927f51c633036f815e1e32b`)
— CONDITIONAL GO: three mechanical pre-merge record fixes (R1–R3), no
blocking finding; merge proceeds on the fixed record.
Review packets: `swarm/run28/w-gd3/review_D-2801a/review.json`,
`swarm/run28/w-gd3/review_D-2802a/review.json`,
`swarm/run28/w-gd3/review_D-2803a/review.json`,
`swarm/run28/w-ge5/review_D-2804a/review.json`,
`swarm/run28/w-ge5/review_D-2805a/review.json`,
`swarm/run28/w-ga12/review_D-2806a/review.json`
(6 packets PASS `check_record.py`; D-2801a, D-2803a, D-2804a, D-2805a are
skeletons only — outcome inconclusive, grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only.
**LOST: none unaccounted.** No machine restart since launch (uptime 1:11
at 00:54 UTC → boot ~23:43 UTC, the run-27 restart). D-28a target attempt
1 killed by the FFT self-check assert (fixed in the staged library copy;
attempt 2 is the record). D-28c tol-$3\times10^{-7}$ solve not run
(frozen control gate). E-28b Singular factorisation timeout kill at the
frozen 600 s cap (exit 124); $b$ and `vdim` unmeasured. E-28a probe and
A-28a CF tests not executed (desk lanes; execution needs Brandon's word).
No merged record depends on lost evidence.
**Single-operator caveat (every grade):** the run-28 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-28 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, a96b983 | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run28/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Fifteenth consecutive run with the count unmoved; runs 14–28
have closed zero gaps. Two claims graded at C/F3/I1 (D-2802a KILL,
D-2806a MET); four NOTDONE with no grade
(D-2801a, D-2803a, D-2804a, D-2805a). No claim upgraded to B/F2 this run
(single-operator cap). All three gaps stay OPEN.

## Record rulings (this run — flag prominently)

1. **D-27c free fit — wording CORRECTED per v-rec28 R1 (R28-3).** D-27c's
   stated free fit ($F = 2.1958813290\times10^{-7}$, $p = 2.57305$,
   max|rel| = 0.3673%) is the reproducible output of the D-27c unscaled
   optimiser (which stalls there — non-converged, max-nfev termination —
   not a stationary point of the fit objective; the correctly-scaled
   profile improves monotonically in $p$ to the global optimum). It is
   NOT a local optimum of the fit problem: the correctly-scaled
   relative-SSE profile decreases monotonically in $p$
   ($2.04\times10^{-5}$ at $p = 2.573$ → $5.42\times10^{-10}$ at $p \ge 8$),
   and the stated fit is 37,545× worse in relative SSE than the global
   optimum. The global four-point least-squares optimum is $F \approx
   2.19992084\times10^{-7}$, max|rel| ≈ 0.0019% (grid min 0.001898% at
   $p = 16.7991$), with $p$ flat-undetermined above $\approx 8$ (grid
   argmins 13.5–16.8 across methods, identical $F$ and max|rel| —
   "$p \approx 16.8$" is one grid's argmin of a flat valley, not a
   determined value). The D-27c MET verdict is UNAFFECTED (the global fit
   is even better: max|rel| 0.0019%, $F$ within 0.001% of the plateau).
   The fifth-point premise (free-fit prediction $2.4005\times10^{-7}$ at
   $3\times10^{-7}$) is invalidated — the global fit predicts ≈ plateau
   $2.19992\times10^{-7}$. The run-27 files are NOT edited; this file
   and the run-28 adjudication are the audit trail. v-rec28 rules on
   the correction.
2. **D-27c $p$-identifiability correction — CONFIRMED (R28-3, PS-R28-5).**
   The reframe's correction (stated [1.11, 2.42] range and profile CI
   [2.256, 2.418] refuted as profiling artifacts; correctly-scaled
   profiling gives max|rel| 0.139% at $p = 3.0$, 0.016% at $p = 4.0$ —
   $p$ bounded below only) is verified by D-28c's control (p = 3.0 →
   max|rel| = 0.1389% < 10%) and by the pattern-seeker's independent
   recomputation (agreement to ≤ 0.002 pp; the stated range's upper end
   2.41801 equals the CI upper end exactly). v-rec28 rules the correction
   as a record fix.
3. **D-28a NOTDONE — MET branch unreachable by construction (R28-1).**
   The frozen MET branch (j3 flips on neither seed) was unreachable by
   construction: j3's 30-top (69,73) is forbidden at 32 by the mod-8
   selection rule (max $U$ over forbidden pairs at 32 = 0.0 exactly,
   verified in-run), so j3 flips NECESSARILY. The same failure mode as
   D-27a (PS-R27-1). The lane ran as framed with no re-freeze — a live
   MET branch would have weakened the kill condition and needed
   Brandon's word. The mixed flip pattern is the verdict on the frozen
   branch; the test decided nothing about near-degeneracy (PS-R28-1
   CONFIRMED).
4. **D-28b KILL — SOUND (R28-2).** rho = 0.8865 $\le 2$ with both
   profile-matched nulls stable (max/min 1.2023) and both $\ge 5.08$.
   PS-R28-3 REFUTED as a claim about the lane outcome: the desk check
   argued KILL reachability from the D-27b null's ≈15488 ratios, which
   are tail-tail; the measured nulls (10.4035 / 12.5082) demonstrate
   KILL reachability directly. The nulls reproduce j3's ENTIRE diagonal
   profile, so the excess is profile-wide arithmetic, not
   (73,73)-specific. PS-R28-4 CONFIRMED as caveat (j2's $R$ varies
   5.43× across seeds, stricter than the factor-2 null-agreement
   criterion).
5. **E-28a NOTDONE — frozen rule cannot fire as written (R28-4).**
   Rule (A) names no replacement start system priced ≤ 7200 s
   (torus-only max coverage 10.5% of the affine degree; total-degree
   1,020,799.68 s) and "concentrate" is unquantified; rule (B) needs
   coordinates of the missing solutions, which the probe does not
   produce (coordinates for successes only). The probe specification
   and the price (102.00655388832092 s, re-verified exactly) are filed
   as computed quantities; the plan as a decision rule is NOTDONE.
   PS-R28-8 CONFIRMED.
6. **E-28b NOTDONE — Singular factorisation timeout kill (R28-5).**
   The seed-fix verification PASSES (two seed-2805 controls identical;
   $N_{sol}(2805) = 277 = D_{ms}$, $g = 0$) and the msolve re-run
   reproduces $D_{ms} = 277$ — but the Singular lex elimination timed
   out at the frozen 600 s cap (exit 124), so $b$ and `vdim` are
   UNMEASURED and $a + b = g$ cannot be evaluated. Per the frozen stop
   rule a timeout kill is NOTDONE, never a result; the factorisation
   was NOT retried in this lane. The tight run lost 2 solutions
   ($a = -2$, paths 135/221, `terminated_accuracy_limit`) and recovered
   none. PS-R28-9 PARKED as the standing scope condition (any future
   $g = 0$ MET must state it grades the seed-fixed agreement, NOT the
   sourcing of the original 2; the probe's 275 stays unexplained).
   PS-R28-10 NOT TRIGGERED in the MET direction.
7. **A-28a MET grades a proposal — SOUND (R28-6).** Frozen in
   EXP-2806: MET iff the refined proposal is complete + priced
   ≤ 7200 s; the grade covers the proposal/scoping, not a solve. The
   Dirichlet-boundary analysis is computed in-run from the byte-verified
   A-26a best errors: ball 1 $e(10^6) = 3.57\times10^{-13}$ (below the
   $10^{-12}$ tolerance), ball 0 $e(10^6) = 3.74\times10^{-12}$ (above)
   — the balls straddle the boundary. PS-R28-11 CONFIRMED in substance
   (crossing margins 2.8×/3.7× vs observed 10.5× variation); the
   "rational found at $B = 10^6$" outcome is assigned per ball. The
   $B = 10^7$ candidate is NOT in the specification
   (scaling-assumption-dependent; recorded precision INSUFFICIENT).
   Execution still needs Brandon's word.
8. **PS-R27-12b closure — CLOSED-unaffordable, on estimates (R28-8).**
   The $I_{\le 7}$ component-list question is CLOSED-unaffordable,
   recorded explicitly as "no route known, on estimates" (173 h
   timed-out pilot; ~6536 s extrapolation pricing a degree, not a
   component list; Singular timeouts). Reopen condition (frozen): a
   route priced ≤ 7200 s producing a component list for the full system,
   or Brandon's word. The conditional filing rule (comp anchors
   84/126/84) stays a dormant record rule. PS-R28-12 CONFIRMED.

## v-rec28 findings (fixed 2026-12-08, before merge)

- **R1 — Ruling 1 "LOCAL optimum" wording corrected.** The D-27c
  correction's substance is verified (global optimum $F \approx
  2.19992084\times10^{-7}$, max|rel| ≈ 0.0019%; MET unaffected;
  fifth-point premise invalidated), but "LOCAL optimum" is false as a
  mathematical claim: the correctly-scaled relative-SSE profile decreases
  monotonically in $p$ ($2.04\times10^{-5}$ at $p = 2.573$ →
  $5.42\times10^{-10}$ at $p \ge 8$; the stated fit is 37,545× worse than
  the global optimum), the D-27c optimiser terminated on max-nfev
  (status 0, nfev = 300), not a convergence criterion, and the stated
  fit IS the exact reproducible output of the unscaled procedure
  (replicated exactly: $F = 2.1958813289\times10^{-7}$,
  $p = 2.573053$). The global $p$ is flat-undetermined above $\approx 8$
  (grid argmins 13.54/16.54/16.80 across methods, identical $F$ and
  max|rel|). Fixed: ruling 1 above rewords the stated fit as the
  reproducible output of the unscaled optimiser (non-converged,
  max-nfev termination — not a stationary point) and notes the flat-$p$
  valley. The run-28 files (V report, adjudication, close report) keep
  the "LOCAL optimum" wording as filed at close; the merge record
  governs, and the v-rec28 report is the audit trail. No lane verdict,
  grade, count, or packet outcome turns on the wording.
- **R2 — `coord/STATE.md` updated to the closed state.** STATE.md was
  never updated at close (still "Not closed", E-28b "IN PROGRESS", no
  next-run line). Fixed: all six lanes DONE with verdicts + checker
  counts, all six packets PASS, adjudication written, recount
  90/45/27/14/4 unchanged, lessons R28-F-995..1000 / R28-S-552..555,
  all 12 propositions disposed, merge readiness NOT READY — and the
  next-run line R29-F-1001 / R29-S-556 added.
- **R3 — Branch header + v-rec28 citation line.** The header's
  "Branch `run28/record-end`" now describes a real branch: created
  from main `a96b983` with this file committed there, per the run-26/27
  precedent. The record-verification line now cites
  `swarm/run28/w-rec28/Vrec28_REPORT.md` (sha256 `48efcb68…`,
  CONDITIONAL GO).
- **T1 — text-only:** PS_ANSWERS.md (01:33:26) and the PROPOSITIONS.md
  table fill (01:33:35) predate the E-28b checker (01:38:25), decide
  (01:38:04), and Vge5 (01:38:40). Dispositions were written from
  target evidence (01:26:45) + Singular log (01:27:07); every cited
  number re-derived and matching. Process blemish, no content error.
  Future runs should hold the disposition fill until the checkers and
  verifier reports land, per the run-27 ordering.
- **T2 — text-only:** skeleton packets list executed runs as
  not-executed. Same as run-27 T2; no grade depends on it.
- **T3 — text-only:** EXP freeze stamp (00:41 UTC) vs file mtimes
  (00:47–00:50 UTC). Same pattern as run 27; freeze-then-run still
  holds (first execution 00:58:32). Provenance blemish only.
- **T4 — text-only:** E-28a `Meta.parseall` check has no log line.
  v-rec28 re-verified it directly (Julia 1.11.7, toplevel Expr,
  PARSE_OK; sha matches). No content error.
- **T5 — text-only:** D-28a desk's "MET branch live" claim is
  superseded in-run (MET branch unreachable by construction); the merge
  record governs.
- **T6 — text-only:** AM-PENDING-R23-1 is the only non-"none PENDING"
  grep hit — a carried queue item, not an undisposed proposition. No
  action.

## Pattern-seeker dispositions (filled at close)

`swarm/run28/coord/PS_ANSWERS.md` and the `coord/PROPOSITIONS.md`
summary table are filled for all 12 rows at close (no PENDING remains):
PS-R28-1 CONFIRMED, PS-R28-2 CONFIRMED in substance, PS-R28-3 REFUTED,
PS-R28-4 CONFIRMED as caveat, PS-R28-5 CONFIRMED, PS-R28-6 CONFIRMED in
substance, PS-R28-7 MOOT, PS-R28-8 CONFIRMED, PS-R28-9 PARKED (standing
scope condition), PS-R28-10 NOT TRIGGERED (NOTDONE direction holds),
PS-R28-11 CONFIRMED in substance, PS-R28-12 CONFIRMED.

## Run-29 registrations (carried, not merged as rulings)

- D-28a next attack: a perturbation preserving cross-mod-8 pairs
  ($|q|^2 = 33$ or 34), where the 30-tops are not forbidden by the
  selection rule — the frozen MET branch must be reachable by
  construction, not merely live by framing.
- D-28b next attack: the leak's origin is not a re-run with a different
  transfer set or shell list — the (73,73) excess is arithmetic; the
  sharpest reduced problem is the mechanism that makes the
  $p_{69}$-dominant profile produce a diagonal excess of this size.
- D-28c next attack: re-freeze with the fifth-point prediction from the
  GLOBAL fit (≈ plateau $2.19992\times10^{-7}$) and a correctly-scaled
  optimizer in the control; the $p$ claim is lower-bound-only. R25-1
  must be re-frozen if the lane is re-registered (NEW extension, 4
  cited/prior-run + 1 new, specific to D-2803a).
- E-28a next attack: run-29 re-freeze of the post-probe rule
  (quantified concentrate/spread; (A) stated cannot-fire or a named
  priced replacement start system; (B) locus test restated on failure
  return codes + torus-membership of recovered solutions).
- E-28b next attack: FGLM route for sub-test 4 (grevlex GB → lex via
  `fglm`, eliminate to b3, factorise) under the same 600 s cap; and a
  tight re-run with the accuracy limit raised for the 2 lost paths (135,
  221) to determine whether the $-2$ is a tolerance artifact.
  Reconcile the frozen `Random.seed!(2805)` form with the registered
  `solve(..., seed=<fixed>)` form.
- A-28a next attack: when Brandon authorises the $B = 10^5$ test, run it
  under the frozen specification; the $B = 10^6$ verdict carries the
  Dirichlet-boundary qualification filed here. A $B = 10^7$ test needs
  re-derived $\theta$ precision filed first (currently INSUFFICIENT).
- PS-R27-12b reopen condition (frozen): a route priced ≤ 7200 s
  producing a component list for the full $I_{\le 7}$ system, or
  Brandon's word.
- Lesson prefix for run 29: R29-F-1001 / R29-S-556.
