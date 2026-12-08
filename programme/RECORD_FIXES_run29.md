# RECORD_FIXES_run29.md — IRH run 29 end-of-run record

Branch `run29/record-end`, cut from main `911caba` (the run-28 merge).
Adjudicated run-29 rulings: `swarm/run29/adj/ADJUDICATION.md`
(sha256 `fbbf39d08de5db01f2e1980cac50fea2165d9a6d1f5f4d2effb9e8901e74a5df`).
Verifier reports: `swarm/run29/w-gd3/Vgd3_REPORT.md`
(sha256 `767dc9945c48a3c5972db8f3a1b6a36f0b11ce61a099ab888fc35e23732cf1b6`),
`swarm/run29/w-ge5/Vge5_REPORT.md`
(sha256 `df3907f8e21bec852cfaa7cafd03d7bacb20513921d9bdee379e1bff28dc7eb1`).
Pattern-seeker dispositions: `swarm/run29/coord/PS_ANSWERS.md`
(sha256 `276c5fa041cc1f9d07eb1fd6d85b185adc3f75d3edfacc1e8bb863a28fe6910e`).
Record verification: `swarm/run29/w-rec29/Vrec29_REPORT.md`
(sha256 `1d197de5e024d9ab9a34b2b24b2857c933f17a12601aea41c21e74c2baa74feb`)
— CONDITIONAL GO: four mechanical pre-merge record fixes (R1–R4), no
blocking finding; merge proceeds on the fixed record.
Review packets: `swarm/run29/w-gd3/review_D-2901a/review.json`,
`swarm/run29/w-gd3/review_D-2902a/review.json`,
`swarm/run29/w-gd3/review_D-2903a/review.json`,
`swarm/run29/w-ge5/review_D-2904a/review.json`,
`swarm/run29/w-ge5/review_D-2905a/review.json`
(5 packets PASS `check_record.py`; D-2901a, D-2902a, D-2905a are
skeletons only — outcome inconclusive, grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only.
**LOST: none unaccounted.** One machine restart fell ~01:46 UTC
2026-12-08 (post-run-28-close, during v-rec28); symlinks were restored
and tool versions re-verified before launch; no restart during run 29.
D-29b v1 uniformized nulls are not the intended object (construction
invalid; numbers kept as computed quantities + corrected diagnostic).
E-29b FGLM factorisation unmeasured (v1/v2 timeout kills, v3 refutation);
$b$ and `vdim` UNMEASURED. E-29a probe not executed (desk lane;
execution needs Brandon's word). D-29a has no target attempt history;
D-29c solve completed with no loss. No merged record depends on lost
evidence.
**Single-operator caveat (every grade):** the run-29 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-29 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 911caba | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run29/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Sixteenth consecutive run with the count unmoved; runs 14–29
have closed zero gaps. Two claims graded at C/F3/I1 (D-2903a MET,
D-2904a MET); three NOTDONE with no grade
(D-2901a, D-2902a, D-2905a). No claim upgraded to B/F2 this run
(single-operator cap).

## Record rulings (this run — flag prominently)

1. **D-2903a MET — five-point fit, C/F3/I1 (R29-3).** The five-point
   free fit $(F, A, p) = (2.1874654146\times10^{-7},
   4.542544\times10^{-7}, 2.02408)$ fits all five points within 10%
   (max|rel| $= 1.3702\%$), $F$ within 1% of the plateau (rel diff
   0.5652%), and the five-point 10% $p$-range lower bound $1.44$ exceeds
   the 1.15 bar. The fifth point ($2.593333399910976\times10^{-7}$) is
   the in-run solve (tol $3\times10^{-7}$, even block, 674.7 s, exit 0).
   The grade covers the five-point fit as a fitted quantity under R25-1
   — stated as a fit, not a re-measurement of the four points; the $p$
   claim is lower-bound-only. The free-fit prediction
   $2.4005\times10^{-7}$ is RETIRED. The redesigned control passes
   (global four-point optimum reproduced; fitted $p = 13.5446$, NO $p$
   demand) — the run-28 failure mode is fixed. The control's no-$p$-demand
   is vacuous on $p$ (PS-R29-8 CONFIRMED in part: control passed while
   the five-point $p$ differs from the control's four-point $p$ by
   $6.7\times$) — the control validates the fit value, not the exponent.
   The plateau-landing prediction ($p \approx 18.5$) did NOT occur.
2. **D-2904a MET — re-frozen post-probe rule, C/F3/I1 (R29-4).** The
   grade covers the plan/price, not a solve. The probe script is carried
   forward byte-identical; the probe is NOT executed (execution needs
   Brandon's word). The price re-verifies EXACTLY (probe
   102.00655388832092 s; solve (i-b) upper bound 173.11915105259848 s;
   torus-only 22.87749522971042 s). The re-frozen rule closes all three
   PS-R29-10 settling-test gaps in the filed plan: the partition is
   closed (every probe outcome → CONCENTRATE-diagnostic / (B)-intrinsic /
   NOTDONE-with-reason, including the previously uncovered case as a
   frozen NOTDONE branch); (B) is stated as a CONSISTENCY SIGNATURE with
   the on-torus alternative live; the $10^{-6}$ tolerance is bounded
   ($\ge 4$ orders above HC.jl endgame accuracy $\sim 10^{-10}$;
   ambiguous band ($10^{-10}$, $10^{-6}$) named as a stated limitation).
   (A) is STATED CANNOT-FIRE in writing. Structural caveats remain
   (one-branch by construction; 90%/10% underived; circular price
   control) — recorded as caveats, not blocking defects. PS-R29-10
   REFUTED on its settling test.
3. **D-2901a NOTDONE — mixed flip pattern at 34 (R29-1).** j0 flips
   both seeds, but so do j2 and j3 (j4 flips s36 only; j1/j5 flip
   neither); all decisive 34-gaps $\ge 0.01$. The transfer set was
   verified in-run (`len(transfer_set(34)) = 432`, all norms 34). Third
   run of this rule shape deciding nothing (PS-R29-2 CONFIRMED). Pair
   reachability is not share dominance (PS-R29-1 CONFIRMED in substance);
   fragility is not j0-specific (PS-R29-3 CONFIRMED in substance).
4. **D-2902a NOTDONE — frozen construction dimensionally defective
   (R29-2).** The frozen EXP-2902 v1 formula replaces $|\hat\psi(n)|$
   by $\sqrt{p_a/N_a}$ with $p_a$ a FRACTION of named+tail power, while
   $|\hat\psi|$ is absolute-scale — the uniformized magnitudes are
   $\sim 2{,}300\times$ too large and tail/other power is suppressed
   $\sim 10^6$ in relative weight. Construction validation FAILED
   ($3.64\times10^{-4}$ vs tol $10^{-9}$) → NOTDONE per the frozen EXP.
   The recorded v1 numbers ($R^U = 1.9220$) are computed quantities only,
   NOT lane evidence. The corrected-construction diagnostic
   ($\sqrt{p_a \cdot S / N_a}$, $S = 1.881175508\times10^{-7}$;
   validation $\sim 2.4\times10^{-14}$; $R^U = 1.9161$) is explicitly NOT
   lane evidence and does not change the verdict. No EXP re-freeze was
   applied mid-run. PS-R29-5 CONFIRMED in part (no desk prediction of
   $R^U$ was frozen); PS-R29-6 CONFIRMED in substance (uniformized nulls
   miss j3's diagonal profile by up to $\sim 1000\times$ on other
   channels); PS-R29-7 PARTIALLY CONFIRMED (j2 straddle PARKED).
5. **D-2905a NOTDONE — FGLM conversion timeout kill (R29-5).** The
   seed-fix verification PASSES ($N_{sol}(2805) = 277 = D_{ms}$, $g = 0$)
   and sub-test 3b determines the $-2$ is NOT (only) a tolerance artifact
   (paths 135/221 STILL fail with `terminated_accuracy_limit` at the
   raised accuracy) — but the Singular FGLM conversion timed out at the
   frozen 600 s cap twice (v1/v2, exit 124, wall 600 s each, in the
   `fglm` conversion itself; the `// ** I is no standard basis` line is
   a non-fatal attribute warning, verified on a toy ideal; the msolve GB
   is genuine), and v3 was refuted in 0.6 s. $b$ and `vdim` are
   UNMEASURED, so $a + b = g$ cannot be evaluated. The frozen EXP-2905
   sec (c) $a=-2$/$b=2$ MET inclusion was NOT reached. The ELIM=7
   diagnostic (NOT lane evidence) gives the b3 elimination polynomial
   squarefree, degree 277 $= D_{ms}$, so $b = 0$ — the MET would NOT have
   fired ($a + b = -2 \ne g = 0$). PS-R29-11 CONFIRMED on the
   unmeasured-route point. PS-R28-9 scope condition stands.
6. **33-cut wording CORRECTED (R29-8, PS-R29-4 SETTLED).** The close
   record states the 33-cut as "all named-named 30-tops flip necessarily
   at 33 by parity (0 of 1,969,152 (n,q) pairs land in a named shell), so
   the MET branch (controls stay) is unreachable" — WITH the tail
   exception: (73,tail) at 33 has 227,328 pairs (pattern-seeker DC-2,
   independently verified by v-rec29 by brute-force $\mathbb{Z}^4$
   enumeration), so j0's s36 top (73,tail) survives at 33. The cut's conclusion holds (the controls' tops are
   named-named); its stated reason is corrected to named-named only.
   Deciding number for any future tail-top claim: the (73,tail) pair
   count at the perturbation value.
7. **R25-1 extension — recorded NEW, v-rec29 must rule (R29-9).** The
   D-2903a packet records R25-1 explicitly as a NEW named extension
   specific to D-2903a (4 cited/prior-run + 1 new in-run point) with
   per-input provenance (file + sha). Nothing in the packet cites R25-1
   (or the D-27c/D-28c extensions) as already covering the four cited
   points. v-rec29 rules on the extension; if run 30 cites five points
   under the same exception, the exception is a general licence and must
   be re-litigated, not carried silently.
8. **PS-R27-12b closure — CLOSED-unaffordable, on estimates (R29-7).**
   The $I_{\le 7}$ component-list question stays CLOSED-unaffordable,
   recorded explicitly as "no route known, on estimates". Reopen
   condition (frozen): a route priced ≤ 7200 s producing a component list
   for the full system, or Brandon's word. No new route was priced this
   run.

## v-rec29 findings (fixed 2026-12-08, before merge)

- **R1 — `adj/LESSONS_ASSIGNMENT.md` was missing.** The run-29
  lessons assignment file did not exist (`swarm/run29/adj/` held only
  `ADJUDICATION.md` and `recount_run29.txt`). The lessons themselves
  ARE filed in LESSONS.md (R29-F-1001..1004 / R29-S-556..559, each
  exactly once as a lesson bullet) and the next-run line IS in
  LESSONS.md and STATE.md — only the assignment companion was missing.
  Fixed: `swarm/run29/adj/LESSONS_ASSIGNMENT.md` written in the run-28
  form (lesson table + next-run line R30-F-1005 / R30-S-560).
- **R2 — Branch header.** The header's "Branch `run29/record-end`"
  described a branch that did not exist. Fixed: `run29/record-end`
  created from main `911caba` with this file committed there, per the
  run-26/27/28 precedent; the header now describes a real branch.
- **R3 — v-rec29 citation line.** The record-verification line and the
  "v-rec29 findings" placeholder are filled with
  `swarm/run29/w-rec29/Vrec29_REPORT.md` (sha256 `1d197de5…`,
  CONDITIONAL GO), as the parent did for run 28.
- **R4 — Ruling 6 DC-2 number now independently verified.** v-rec29
  verified the (73,tail)-at-33 pair count 227,328 by brute-force
  $\mathbb{Z}^4$ enumeration, exactly — the "grade D claim, not
  independently verified" qualifier is superseded. Fixed: ruling 6
  above now records the count as independently verified by v-rec29.
  The same qualifier in the close report's "Key decisions" line and in
  `PS_ANSWERS.md` (PS-R29-4) stands as filed; the merge record
  governs, and the v-rec29 report is the audit trail.
- **Flagged items 11a–11j ruled (v-rec29 §11):** 11a D-29a NOTDONE
  RIGHT; 11b D-29b NOTDONE RIGHT (v1 numbers computed quantities
  only, corrected diagnostic excluded, no mid-run re-freeze correct);
  11c D-29c MET + R25-1 extension SOUND — **v-rec29 rules the
  extension NEW and specific to D-2903a as recorded** (five-point fit
  recomputed exactly; per-input provenance complete, all four cited
  shas re-hashed and matching; grade covers the fit only, $p$
  lower-bound-only; free-fit prediction properly RETIRED;
  plateau-landing prediction did NOT occur); if run 30 cites five
  points under the same exception, the exception is a general licence
  and must be re-litigated, not carried silently. 11d E-29a MET SOUND
  (re-freeze closes all three PS-R29-10 gaps in the filed plan; price
  circularity honestly recorded); 11e E-29b NOTDONE RIGHT (ELIM=7
  diagnostic properly excluded; "would NOT have fired" sound as a
  diagnostic conditional); 11f 33-cut correction CORRECT with the
  deciding number now independently verified (R4); 11g A-lane
  re-registration SETTLED by registration; 11h PS-R27-12b PROPERLY
  RECORDED as CLOSED-unaffordable; 11i STATE.md VERIFIED CLOSED (the
  v-rec28 R2 lesson carried; the missing companion was
  LESSONS_ASSIGNMENT.md, R1); 11j this file ADOPT WITH EDITS (R2–R4).
  No verdict, grade, count, or packet outcome changes.
- **T1 — text-only:** `coord/PROPOSITIONS.md` summary-table fill
  (03:14:03) postdates the close report (03:13:14); the table content
  matches `PS_ANSWERS.md` exactly. Process blemish, no content error.
  Future runs should fill the table before writing the close report.
- **T2 — text-only:** `PS_ANSWERS.md` has two "PENDING" hits, not one
  (line 5: "all PENDING at landing" as historical wording, plus "none
  PENDING"). No undisposed proposition.
- **T3 — text-only:** skeleton packets list executed E-lane runs as
  not-executed. Same as run-26/27/28 precedent; no grade depends on
  it; note for a future packet-builder revision.
- **T4 — text-only:** the two first-run failure counts (D-2903a "first
  failed rc=1", E-29b "first ran 34/36") have no surviving log line;
  the FIXES are verified in code (eligibility scoping in
  `build_packets29.py:321-326`; decider string+detail dict in
  `e29b_decide.py:324-325`). Future runs should keep the failing
  first-run log as an artifact.
- **T5 — text-only:** D-29c max|rel| 1.3702% is relative to the
  PREDICTED value (frozen `max_rel`); data-relative it is 1.3892% —
  both ≪ 10%, MET unaffected. Filed $F$-vs-plateau 0.5652% uses the
  frozen PLATEAU constant $2.1999\times10^{-7}$; against the precise
  plateau it is 0.5662% — immaterial vs the 1% bar.
- **T6 — text-only:** EXP freeze stamp is file-evidenced this run
  (stamp 02:08 UTC matches EXP mtimes 02:08:17 UTC exactly) — unlike
  run 28's T3. No action.
- **T7 — text-only:** the four-point global $p$ is flat-undetermined
  (v-rec29's multi-start four-point fit reaches $p \approx 622$ with
  identical $F$ and max|rel|). "Moved $p$ from 13.5 to 2.02" reads the
  control's argmin vs the five-point fit, not a determined exponent
  moving; the lower-bound-only framing already handles it. Do not cite
  "13.5" as a determined exponent in future runs.

## Pattern-seeker dispositions (filled at close)

`swarm/run29/coord/PS_ANSWERS.md` and the `coord/PROPOSITIONS.md`
summary table are filled for all 12 rows at close (no PENDING remains):
PS-R29-1 CONFIRMED in substance, PS-R29-2 CONFIRMED, PS-R29-3 CONFIRMED
in substance, PS-R29-4 SETTLED (wording fix), PS-R29-5 CONFIRMED in part
/ remainder PARKED, PS-R29-6 CONFIRMED in substance, PS-R29-7 PARTIALLY
CONFIRMED / straddle PARKED, PS-R29-8 CONFIRMED in part, PS-R29-9
SETTLED as a recorded extension / ruling PARKED to v-rec29, PS-R29-10
REFUTED on its settling test / CONFIRMED-in-part as structural caveat,
PS-R29-11 CONFIRMED (unmeasured route), PS-R29-12 (a) CONFIRMED /
(b) SETTLED by re-registration.

## Run-30 registrations (carried, not merged as rulings)

- D-29a next attack: a rule with a larger decisive region (share-margin
  flip, or a per-mode fragility score) — not a fourth transfer set. Any
  future "reachable BY CONSTRUCTION" claim must be a share-dominance
  computation on the actual eigvecs, not a witness count. The j1/j2
  qualification loophole must be closed before any future MET on this
  rule shape.
- D-29b next attack: re-run the uniformized-null mechanism test with the
  CORRECTED construction $\sqrt{p_a \cdot S / N_a}$ ($S$ = absolute
  named+tail power; diagnostic passes validation at $\sim 2.4\times10^{-14}$,
  $R^U = 1.9161$) AND freeze a desk prediction of $R^U$ before the
  re-run. The verdict rule must read the FULL diagonal profile, not the
  (73,73) channel alone. If the corrected re-run KILLs ($R^U \le 2$), the
  next attack is quantifying within-shell concentration. The j2-straddle
  question (0.99 s13 / 5.38 s36) is carried.
- D-29c next attack: the saturating family is confirmed as a description
  with $p$ constrained from below; the next attack is the mechanism
  behind the floor (why $F \sim 2.2\times10^{-7}$).
- E-29a next attack: when Brandon authorises the probe, run it under the
  frozen specification; a CONCENTRATE outcome names the concentrated
  family as the next attack.
- E-29b next attack: re-freeze sub-test 4 on the msolve elimination route
  (`-e 7`, 16.9 s) for the b3 elimination polynomial + factorisation,
  verifying the diagnostic $b = 0$ through the frozen route; also the
  certified exact count to settle the distinct count (275 vs 277).
- A-28a $B = 10^5$ CF test: RE-REGISTERED as a lane for run 30 (priced
  0.000743 s under the frozen specification) — not a quiet drop.
  G-A12's Dirichlet-boundary qualification remains untested pending
  Brandon's word. $B = 10^7$ stays scaling-assumption-dependent with
  $\theta$ precision INSUFFICIENT.
- PS-R27-12b reopen condition (frozen): a route priced ≤ 7200 s
  producing a component list for the full $I_{\le 7}$ system, or
  Brandon's word.
- Lesson prefix for run 30: R30-F-1005 / R30-S-560.
