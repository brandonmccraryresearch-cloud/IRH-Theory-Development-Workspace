# RECORD_FIXES_run20.md — IRH run 20 end-of-run record

Branch `run20/record-end`, cut from main `6adb235` (the run-19 merge).
Adjudicated run-20 rulings: `swarm/run20/adj/ADJUDICATION.md`
(sha256 `39de26ad6d1f40bd89c4588515aeb98d0a45c44201891122fecf6521e14e00e1`),
lesson-number assignment `swarm/run20/adj/LESSONS_ASSIGNMENT.md`
(sha256 `77a3872a4a7a3871067949c126d32c3b95b836b08274dbc708340bfe5a031792`).
Verifier reports: `swarm/run20/w-gd3/Vgd3_REPORT.md`,
`swarm/run20/w-ge5/Vge5_REPORT.md`, `swarm/run20/w-ga12/Vga12_REPORT.md`
(single-operator re-runs, disclosed; local compute only).
Record verification: `swarm/run20/w-rec20/Vrec20_REPORT.md` (NO-GO on two
text-only findings — unfilled pattern-seeker dispositions, one
verifier-report wording slip; both fixed; merge proceeds on the fixed
record).
Review packets: `swarm/run20/w-gd3/review_D-2001{a,b}/review.json`,
`swarm/run20/w-ge5/review_D-2002{a,b,c}/review.json`,
`swarm/run20/w-ga12/review_D-2003{a,b,c}/review.json`
(7 graded packets PASS `check_record.py`, re-run by the record
verifier; D-2002b is the pre-run skeleton only — outcome inconclusive,
grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only.
**LOST: none.** No lane, verifier report, or adjudication ruling in
run 20 depends on lost VM evidence; the two pre-existing losses named
in the record (the N=48 census field files, the VM's E-2c runlogs)
are ones this close does not depend on — D-20a re-derived s02 locally
and its acceptance passed; E-20b's local crash IS its evidence.
**Single-operator caveat (every grade):** the rescue coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication
(the first run-20 coordinator died 2026-12-05 ~23:00Z of context
overflow). Every run-20 grade is same-operator (I1) and caps at F3;
F2 is unreachable in a passing packet this run. Ten machine restarts
fell during the run; no work was lost beyond queue state except the
D-20a control, recovered by per-sub-block checkpointing (AM-D20a-7).

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 6adb235 | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run20/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Seventh consecutive run with the count unmoved. Seven claims
confirmed at C/F3/I1 (D-2001a, D-2001b, D-2002a, D-2002c, D-2003a,
D-2003b, D-2003c); one KILL with no grade (D-2002b, E-20b construction
reproduction). No claim upgraded to B/F2 this run (single-operator
cap). All three gaps stay OPEN.

## Record corrections

**None filed; nothing due.** No run-20 file claims a correction to an
earlier run. The only correction mentions are conditional or same-run:
(a) the AM-R20-EXP-2 conditional ("the adjudication files a
correction … if any summary fails the linkage") — the linkage passed
38/38, so no correction was due; (b) same-run script corrections
(A-20c Q(√2) status; E-20c msolve-ctrl prov timing note, superseded by
the final packet PASS); (c) the E-20b launcher-text voiding, which is
a run-20 ruling, not a correction to an earlier run. (Verified by
v-rec20 §8.)

## Pattern-seeker dispositions (v-rec20 Finding 1, fixed 2026-12-06)

`swarm/run20/coord/PS_ANSWERS.md` close-disposition column and the
`coord/PROPOSITIONS.md` summary table were left "(lane result
pending)"/"_pending_" at close for 11 of 12 rows. Filled 2026-12-06
from the lane results, per v-rec20 §7: PS-R20-1 CONFIRMED, PS-R20-2
KILLED (flatness), PS-R20-3 CONFIRMED, PS-R20-4 KILLED (hole reading),
PS-R20-5 REBUTTED (grade conclusion; premise confirmed), PS-R20-6
CONFIRMED, PS-R20-7 REBUTTED, PS-R20-8 REGISTERED (already filled),
PS-R20-9 CONFIRMED, PS-R20-10 CONFIRMED, PS-R20-11 KILLED
(parallel-point reading), PS-R20-12 CONFIRMED. No disposition changes
any lane verdict; the fill is transcription of results already in the
adjudication.

## Verifier-report wording (v-rec20 Finding 2, fixed 2026-12-06)

`swarm/run20/w-ga12/Vga12_REPORT.md:60` read "all three lanes CONFIRM",
contradicting its own A-20c MET-same-scale verdict and the
adjudication. Reworded to "A-20a CONFIRM, A-20b CONFIRM, A-20c MET,
all C/F3/I1." No verdict changed.

## Run-21 registrations (carried, not merged as rulings)

- PS-R20-8 (PS-R19-7 lower-bound clause with the new B/F2 degree-84
  anchor: matched lift degree < cover degree kills lift-is-faithful;
  comp anchors 84/126/84).
- PS-R19-11 guard stays undischarged (E-20a).
- E-2d unblocked in the install sense (HC.jl 2.24.1 installed
  locally); the construction needs a memory-leaner build or a larger
  cap on Brandon's word.
- AM-D20a-7 checkpointing is now the standard for long local Hessian
  runs; `d20a_hess.py` should merge with an existing result file
  instead of overwriting (AM-D20a-6 lesson).
