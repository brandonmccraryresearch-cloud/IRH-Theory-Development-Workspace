# RECORD_FIXES_run23.md — IRH run 23 end-of-run record

Branch `run23/record-end`, cut from main `a4bd3ee` (the run-22 merge).
Adjudicated run-23 rulings: `swarm/run23/adj/ADJUDICATION.md`
(sha256 `dc7c067ae684002f663f68df68db9d0e094cd5d244647b8ad522486c3be5f60f`),
lesson-number assignment `swarm/run23/adj/LESSONS_ASSIGNMENT.md`
(sha256 `171181a00c8f22a6e0d911b31cb0db786170c30e255b2a2c4211f13c0c33070b`).
Verifier reports: `swarm/run23/w-gd3/Vgd3_REPORT.md`,
`swarm/run23/w-ge5/Vge5_REPORT.md`, `swarm/run23/w-ga12/Vga12_REPORT.md`
(single-operator re-runs, disclosed; local compute only).
Record verification: `swarm/run23/w-rec23/Vrec23_REPORT.md` (GO conditional
— no blocking finding; mechanical pre-merge fixes R1–R4 and text-only
findings T1–T3, all applied below; merge proceeds on the fixed record).
Review packets: `swarm/run23/w-gd3/review_D-2301a/review.json`,
`swarm/run23/w-gd3/review_D-2302a/review.json`,
`swarm/run23/w-ge5/review_D-2303a/review.json`,
`swarm/run23/w-ge5/review_D-2304a/review.json`,
`swarm/run23/w-ga12/review_D-2305a/review.json`,
`swarm/run23/w-ga12/review_D-2306a/review.json`
(6 packets PASS `check_record.py`, re-run by the record verifier and
again by the parent after the fixes; D-2303a, D-2304a are skeletons only
— outcome inconclusive, grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only.
**LOST (all recovered / re-run / not depended on):** the D-23b first
singles run's in-progress single (restart ~03:50Z; checkpoint resume
recovered the rest; the mode-21 single line survives only in the result
json); the E-23a/E-23b first launcher attempts after the ~05:34Z restart
(EXIT=127, symlinks wiped; failed logs deleted, re-runs are the record);
the A-23b first target run's result (superseded by the rerun; dps-50
3486.79 wrong, preserved only in the first-run log); the pre-repair
decay JSON (overwritten in place by the repair — no NaN-slope file
persists); the original coordinator's in-memory context (died 07:04:43Z
on output-token cap; no files lost). No merged record depends on lost
evidence.
**Single-operator caveat (every grade):** the run-23 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication
(the rescue coordinator finished the close from the files after the
original coordinator died on context overflow). Every run-23 grade is
same-operator (I1) and caps at F3; F2 is unreachable in a passing
packet this run. Two machine restarts fell during the run (~03:50Z,
~05:34Z); both wiped the `/usr/local/bin` symlinks (restored per
R21-F-942).

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, a4bd3ee | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run23/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Tenth consecutive run with the count unmoved; runs 14–23
have closed zero gaps. Four claims confirmed at C/F3/I1 (D-2301a
KILL-leak generalizes, D-2302a MET, D-2305a CONFIRM, D-2306a
OFF-LOCUS); two KILLs with no grade (D-2303a, D-2304a, both priced-
infeasible). No claim upgraded to B/F2 this run (single-operator cap).
All three gaps stay OPEN.

## Record corrections (this run — flag prominently)

1. **E-23b grade phrase wrong (v-rec23 R3 / 8b).** EXP-2304:55 and the
   agenda E-23b (c) said a priced-infeasible KILL carries "(C/F3/I1
   as a negative result)". **Wrong:** a priced-infeasible KILL carries
   NO grade (run-22 E-22a precedent; B1 skeleton discipline; EXP-2303's
   own no-grade kill lines; the unanimous filed record — result json
   grade null, skeleton packet, Vge5, adjudication, close report).
   The lane adjudicated KILL priced-infeasible, no grade. Dated
   correction notes were added to both frozen docs (EXP-2304.md
   correction section; agenda E-23b (c) correction paragraph); the
   wrong phrase itself is corrected here, NOT silently edited — it
   still sits verbatim in the two planning documents with the
   correction note attached. The phrase was copied from the
   substantive-KILL lanes (D-23a KILL-leak, D-23b KILL of the
   convergence reading, A-23a KILL of the agreed reading), where a
   graded negative result is correct.
2. **Lesson-tag corrections in packets (v-rec23 R1/R2).** The D-2301a
   packet decisionTrace cited nonexistent lesson "R23-F-969" (run-23
   failures end at 968) — the tag was deleted. The D-2306a packet
   decisionTrace cited "R23-F-968" for the dps-50 bug — correct is
   R23-F-963. Both tags fixed; `check_record.py` re-run on both
   packets after the fix — all PASS.
3. **A-23b packet control is cross-lane (v-rec23 8a, ACCEPTABLE).** The
   close draft cited the invalidated first run as a failed-input
   control, but its pre-fix driver script no longer exists, so its
   inputs cannot be fully attested. The packet on disk instead cites
   the A-23a target execution as a cross-lane changed-input control
   (same binary, different input/output; the canned-output check,
   UM-2.4s, nothing more). `check_record.py` requires the control to
   exist, differ in inputSha, and share binarySha — all satisfied,
   and the cited `a23a_target.log` sha256 on disk matches the packet
   entry exactly. Disclosed in the packet note, decisionTrace,
   ADJUDICATION.md, RUN23_REPORT.md, LESSONS.md (R23-S-526) and the
   Vga12 report.
4. **PS-R23-8 adopted (no post-close packet fill).** All cited
   executions in the graded packets are in-run (logs 02:41–07:05 UTC,
   before the V reports 07:06–07:07, packets 07:13, adjudication/close
   07:17). Unlike run 22, no packet was filled by post-close
   executions. Verified by v-rec23 from the log timestamps.

## v-rec23 findings (fixed 2026-12-07, before merge)

- **R1 — lesson tag:** D-2301a packet decisionTrace cited nonexistent
  "R23-F-969". Tag deleted; `check_record.py` re-run — PASS.
- **R2 — lesson tag:** D-2306a packet decisionTrace cited "R23-F-968"
  for the dps-50 bug; correct is R23-F-963. Tag fixed;
  `check_record.py` re-run — PASS.
- **R3 — grade phrase:** EXP-2304:55 + agenda E-23b (c) "(C/F3/I1 as
  a negative result)" wrong per item 1 above. Dated correction notes
  added to both frozen docs; recorded here.
- **R4 — merge-record files:** this file and
  `programme/RUN23_MANUSCRIPT_NOTES.md` (written in the merge commit).
- **T1 — text-only, stale tag:** Vga12 report kept provisional
  "(R23-F-966)" for the dps-50 bug; correct is R23-F-963. Fixed.
- **T2 — text-only, narrative completeness:** Vga12 report never
  mentioned the A-23b cross-lane control basis. A paragraph added to
  the A-23b section (packet/adjudication already carried it).
- **T3 — text-only, LOST wording:** the pre-repair decay JSON was
  overwritten in place by the repair; no NaN file persists. Wording
  corrected in RUN23_REPORT.md and ADJUDICATION.md.

## Pattern-seeker dispositions (filled at close)

`swarm/run23/coord/PS_ANSWERS.md` close-disposition column and the
`coord/PROPOSITIONS.md` summary table are filled for all 12 rows at
close (verified by v-rec23; no PENDING remains): PS-R23-1 CONFIRMED,
PS-R23-2 KILLED (tol-$10^{-8}$ test, ratio $1.08\times10^{-5}$ still
above $10^{-5}$), PS-R23-3 KILLED (as a challenge to the verdict; the
$1/2$ threshold itself stays unvalidated), PS-R23-4 KILLED, PS-R23-5
REGISTERED, PS-R23-6 KILLED, PS-R23-7 KILLED (first half) + ADDRESSED
IN NUMBERS (second half), PS-R23-8 REGISTERED + ADOPTED, PS-R23-9 MOOT
(msolve half) + CONFIRMED (F3-cap half), PS-R23-10 (A) REBUTTED + (B)
REGISTERED, PS-R23-11 REGISTERED, PS-R23-12 REGISTERED.

## Run-24 registrations (carried, not merged as rulings)

- PS-R23-12 — numerical irreducible decomposition pilot (run-24
  priority lane for G-E5): priced pilot witness set for one generic
  linear section of the dim-6 part of $I_{\le 7}$ (HC.jl, monodromy).
- PS-R23-11 — SUB_K $= 2$ re-solve of modes 21–23 (run-24 priority):
  discriminating test for the subspace-starvation mechanism.
- PS-R23-5 — chunking-independence check (run-24 priority): rebuild
  the full-system maxes from a different chunking.
- PS-R23-10 (B) — inter-shell coupling computation: transfer-vector
  distribution between the 42- and 73-shells on the saved s13/s36
  odd eigvecs, specification written first.
- Tol-$10^{-10}$ re-solve of mode 4 (PS-R23-2 follow-up candidate).
- PS-R20-8 / PS-R19-7 lift-vs-cover clause carries to run 24.
- **Defective-condition note (AM-PENDING-R23-1, queued for Brandon's
  word, NOT applied):** the close-condition residual reading
  (R22-F-962) as written demands an absolute residual/$\lambda_{\min}
  < 10^{-5}$ that the solver cannot reach at tol $10^{-8}$ (ratio
  $1.08\times10^{-5}$). Queued in `coord/AMENDMENTS_PENDING_BRANDON.md`
  and the agy-config copy.
- Lesson prefix for run 24: R24-F-969 / R24-S-528.
