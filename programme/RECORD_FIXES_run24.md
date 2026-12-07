# RECORD_FIXES_run24.md — IRH run 24 end-of-run record

Branch `run24/record-end`, cut from main `1b30223` (the run-23 merge).
Adjudicated run-24 rulings: `swarm/run24/adj/ADJUDICATION.md`
(sha256 `f9a65d5f98c45e05dec1535ccc20941592a9ab15cbe0a03a15bf316f0e738f7c`),
lesson-number assignment `swarm/run24/adj/LESSONS_ASSIGNMENT.md`
(sha256 `adcb1de286adacb9c0f3c50c89cd14c1aec15abaad8574197609db76fb358034`).
Verifier reports: `swarm/run24/w-gd3/Vgd3_REPORT.md`,
`swarm/run24/w-ge5/Vge5_REPORT.md`, `swarm/run24/w-ga12/Vga12_REPORT.md`
(single-operator re-runs, disclosed; local compute only).
Record verification: `swarm/run24/w-rec24/Vrec24_REPORT.md`
(sha256 `744d7e405658a87f5ed4307e88644a71fb58f7dc987931d81c8268c98b2a8c65`)
— GO CONDITIONAL, no blocking finding; mechanical pre-merge fixes
R1–R2 and text-only findings T1–T6, all applied below; merge proceeds
on the fixed record.
Review packets: `swarm/run24/w-gd3/review_D-2401a/review.json`,
`swarm/run24/w-gd3/review_D-2402a/review.json`,
`swarm/run24/w-gd3/review_D-2403a/review.json`,
`swarm/run24/w-ge5/review_D-2404a/review.json`,
`swarm/run24/w-ge5/review_D-2405a/review.json`,
`swarm/run24/w-ga12/review_D-2406a/review.json`
(6 packets PASS `check_record.py`, re-run by the record verifier and
again by the parent after the R1 fix; D-2401a, D-2402a, D-2404a are
skeletons only — outcome inconclusive, grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only.
**LOST: none unaccounted.** Four runtime restarts (~07:44, ~09:39,
~11:57, ~13:49Z, roughly every 2 h) each wiped the `/usr/local/bin`
symlinks (restored, rc=0 each time) and killed queued/running jobs;
losses were only in-progress partial work (D-24c attempt-1 sub-block;
E-24a stage-1 attempts 1–2; E-24b first flock) — all attempt logs
preserved, all verdicts survived via resumable checkpoints. No merged
record depends on lost evidence.
**Single-operator caveat (every grade):** the run-24 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-24 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 1b30223 | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run24/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Eleventh consecutive run with the count unmoved; runs 14–24
have closed zero gaps. Three claims graded at C/F3/I1 (D-2403a KILL,
D-2405a MET, D-2406a OFF-LOCUS/certified); three NOTDONE with no grade
(D-2401a staging error, D-2402a statistic degenerate, D-2404a timeout).
No claim upgraded to B/F2 this run (single-operator cap). All three
gaps stay OPEN.

## Record corrections (this run — flag prominently)

1. **E-24a affine finding — NEW record fact, corrects nothing.**
   The $I_{\le 7}$ system is AFFINE, not homogeneous: `e24a_system.json`
   degree sets include 0 (generator 0: degrees $[0,5]$; all 25
   generators span 0..7), and the pilot handles it in-run
   (`e24a_pilot.jl`: "System is AFFINE … sections are affine
   (`rand_subspace affine=true`)"). Verified by v-rec24 (8f). It
   corrects NO earlier record statement — no prior claim that
   $I_{\le 7}$ is homogeneous exists (PS-R23-12 says only "dim-6
   part"; EXP-2404 does not claim homogeneity; the run-23
   "homogeneous" hits concern the different E-system of 7169 polys).
   It does not affect the run-21 dim-6 result or the PS-R23-12
   premise, neither of which rests on homogeneity. The run-25
   re-price must carry it (affine sections, affine witness sets).
2. **EXP-header claim-ID slips.** EXP-2404/2405/2406 headers say
   E-2401a / E-2402a / A-2401a vs the D-2404a / D-2405a / D-2406a
   convention used everywhere else. Frozen EXPs are NOT edited; noted
   here.
3. **PS-R18-4 count stale in the agenda.** The run-24 agenda says
   "sixth run running", carried verbatim from run 23. Run 24 is the
   seventh run running with PS-R18-4 still UNTESTED.
4. **A-24a drop-rule clarification.** EXP-2406 §(c) and the prereg say
   the finer certification "is what can drop them (OFF-LOCUS at
   $10^{-8}$ + dps-50)", while EXP-2406 §(a) itself acknowledges the
   run-22 standing rule (R22-S-519: boundary points reclassified as
   arc-mechanism do NOT drop the S2 cell residual). The frozen texts
   are in tension with each other; the run-24 verdict follows the
   standing rule — A-24a certifies the arc-mechanism classification
   at a strictly finer precision ($10^{-8}$ + dps-50 vs A-23b's
   $10^{-6}$) rather than overturning it, so the S2 residual is
   unchanged (3 boundary points, all ARC-CONFIRMED). The §(c)
   sentence does not apply to boundary arc-mechanism points.
   Verified by v-rec24 (8e): the numbers are consistent; only the
   wording was confusing.
5. **EXP-2405 v2 location.** EXP-2405.md on disk still carries the
   superseded v1 text (frozen 07:28Z). The v2 re-freeze — the
   independent re-implementation of the max-reduction, adopted after
   PS-R24-9 CONFIRMED the E-24b kill condition unreachable by
   construction — lives only in `coord/AMENDMENTS/AM-R24-E24b-refreeze.md`
   (07:39:30Z, before E-24b ran 14:03Z). A reader opening EXP-2405.md
   alone sees the superseded lane. Consistent with the amendment
   pattern (AM-R24-D24a-2of3 is likewise a separate file).

## v-rec24 findings (fixed 2026-12-07, before merge)

- **R1 — A-24a packet route wording:** `w-ga12/review_D-2406a/review.json`
  decisionTrace grade reason read "Rerun route discharged locally: …"
  while the route field value is `certificate` (and the adjudication
  and prov files all say `certificate`). Fixed to "Certificate route
  discharged locally: …" (first two words only). `w-ga12/Vga12_REPORT.md`
  "Packet route `rerun`" fixed to "Packet route `certificate`".
  `check_record.py` re-run on the D-2406a packet after the fix — PASS.
- **R2 — this file** (`programme/RECORD_FIXES_run24.md`, entries
  (a)–(e) above) and `programme/RUN24_MANUSCRIPT_NOTES.md`, written in
  the merge commit.
- **T1 — D-24b freeze-order inversion:** the D-24b target executed
  (~07:47Z) before the skeleton packets were built (~07:51Z). Already
  disclosed as incident 10 in RUN24_REPORT.md; the D-2402a packet is
  a planned-only skeleton, so no false execution record exists.
- **T2 — Close-report / PS-file write order:** RUN24_REPORT.md was
  written 15:08:06Z, PS_ANSWERS.md 15:08:24Z, PROPOSITIONS.md
  15:08:55Z — the close report cites dispositions finalized on disk
  seconds later. Contents match exactly; no false claim.
- **T3 — A-24a prereg mislabels the run-23 A-23b cross-lane control
  as an "error".** v-rec23 ruled it ACCEPTABLE (RECORD_FIXES_run23
  item 3). The A-24a lane used an in-lane control anyway, so nothing
  turns on it. Frozen prereg not edited; noted for the record.
- **T4 — EXP-2405.md still carries the v1 text** (see item 5 above).
- **T5 — No degenerate-statistic branch in frozen EXP-2402.** The
  identically-zero outcome is outside the agenda's "diffuse → KILLED"
  branch; the run-25 D-24b EXP should name the degenerate branch
  explicitly.
- **T6 — "Closed 15:02Z" is the last-lane-completion time** (a24a
  target log 15:02:29Z), not the close-report write time
  (RUN24_REPORT.md 15:08:06Z). Read it as the last verdict landing.

## v-rec24 flagged-item rulings (8a–8f, all accepted)

- **8a — E-24b re-freeze SOUND.** Confirmation + tightening amendment
  (AM-R24-E24b-refreeze, 07:39:30Z) precede E-24b running (14:03Z);
  the 1-ulp wobble cited in the amendment verified in the run-22
  files. The re-implementation is genuinely independent (new Python
  parser/evaluator; Julia only regenerates $x_r$ via stdlib Random;
  checker independently reproduces it, maxdiff 0). MET, C/F3/I1 stands.
- **8b — D-24a NOTDONE CORRECT.** Staging diagnosis verified against
  both runs' orderings (run-22 sorted 21st eigval $=
  0.2352746432232671$; run-23 singles eigvals[20] $= 0.235274635354$,
  eigvals[21] $= 0.2352746432232671$; the LOBPCG solve lines contain
  only the passing pair member). No stronger verdict is available.
- **8c — D-24b NOTDONE CORRECT; KILL would be unsound.** Parity proof
  verified (direct roll sums exactly 0.0 on all 256 transfers, both
  sectors). The statistic is zero for every state regardless of
  coupling, so it cannot discriminate; the "diffuse → KILLED" branch
  presupposes a varying distribution. Matches the programme's own
  precedent for degenerate controls (R22-F-961 / R23-F-965).
- **8d — E-24a NOTDONE CORRECT under frozen EXP-2404.** Timeout is
  explicitly NOTDONE; the $>10\times$ rule needs a stage-1 wall
  $>12000$ s, only $>1800$ s measured (EXIT=124, 30:02.11).
- **8e — A-24a NUMBERS CONSISTENT, wording confusing** (see item 4).
- **8f — E-24a affine SUPPORTED, corrects nothing** (see item 1).

## Pattern-seeker dispositions (filled at close)

`swarm/run24/coord/PS_ANSWERS.md` close-disposition column and the
`coord/PROPOSITIONS.md` summary table are filled for all 12 rows at
close (verified by v-rec24; no PENDING remains): PS-R24-1 CARRIED,
PS-R24-2 KILLED, PS-R24-3 SPLIT (criterion KILLED / transfer-set
CONFIRMED defective), PS-R24-4 VOID, PS-R24-5 CONFIRMED, PS-R24-6
KILLED, PS-R24-7 SPLIT (criterion KILLED / dimension premise
UNMEASURED), PS-R24-8 SPLIT (criterion KILLED / $10\times$ UNGROUNDED),
PS-R24-9 CONFIRMED, PS-R24-10 ADDRESSED, PS-R24-11 KILLED for all
three points, PS-R24-12 VOID.

## Run-25 registrations (carried, not merged as rulings)

- D-24a re-stage + re-run (exclude $0.235274643223$; PS-R24-1 carries;
  AM-R24-D24a-2of3 rule applies).
- D-24b next attack: parity-allowed observable (even $|q|^2$, e.g. 30,
  32); for 72↔73, a different observable entirely.
- D-24c next attack: residual-vs-tol floor curve ($10^{-6}, 10^{-8},
  10^{-10}$ fitted for a floor).
- E-24a re-price: stage 1 with a longer cap (up to 7200 s) and/or a
  cheaper solve route; the $10\times$ rule stands frozen. Carry the
  affine finding (item 1): affine sections, affine witness sets.
- PS-R20-8/PS-R19-7 clause carries to run 25 (no component list
  produced).
- AM-PENDING-R23-1 still QUEUED for Brandon's word (D-24c KILLed, so
  its premise-correction entry does not apply).
- E-24b next attack for the systematic-error question: an independent
  re-implementation of the system construction.
- Lesson prefix for run 25: R25-F-975 / R25-S-532.
