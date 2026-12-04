# RECORD_FIXES_run18.md — IRH run 18 end-of-run record

Branch `run18/record-end`, cut from main `e936aba` (the run-17 merge).
Adjudicated run-18 rulings: `swarm/run18/adj/ADJUDICATION.md`
(sha256 `978a5a760243563823a924fda21932e3014f536719f826dfe14f0027cd34bba3`),
lesson-number assignment `swarm/run18/adj/LESSONS_ASSIGNMENT.md`
(sha256 `85d9aaac6e6bf69d6ef257d36a02e21cb9a1dffc649da82f47875656e7ad1c8c`).
Verifier reports: `swarm/run18/w-ge5/V_REPORT_E2b.md`,
`V_REPORT_E3b.md`, `V_REPORT_E3c.md`, `V_REPORT_E4b.md`;
`swarm/run18/v-gd3/VGD3_REPORT.md`; `swarm/run18/v-ga12/VGA12_REPORT.md`.
Review packets: `swarm/run18/w-ge5/review_D-1802{a,b,c,d}/review.json`,
`swarm/run18/v-gd3/d1801{a,b,c}/review.json`,
`swarm/run18/v-ga12/packets/D-1803{a,b,c,d}/review.json`
(all 11 PASS `check_record.py`, re-run by the coordinator, the
adjudicator, and the record verifier; results in
`swarm/run18/w-rec18/logs/check_record_all11.log`).

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, e936aba | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run18/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes:
- G-D3 stays OPEN-narrowed. Run-18 narrowings (D-1801a extended-Galerkin
  mechanism at B/F2/I1, D-1801b competitor stability at B/F2/I1, D-1801c
  $L=6\pi$ census matching the frozen PS-R16-5 order at C/F3/I1) are
  scoped sub-items inside G-D3, not a new gap id and not a class change.
- G-E5 stays OPEN. Comp 8's degree is 84 on two independent
  $\mathbb{F}_{25}$ cuts, two engines (B/F2/I1); the transfer test fails
  as a recorded result (no dim-4 part in the mod-5 vanishing locus);
  D-1802a and D-1802c are killed (timeouts, no grade). The interval
  $[9171, 40959]$ is unchanged. No class change.
- G-A12 S2 stays OPEN-narrowed. Coverage is re-measured at
  99.755% ± 0.011% (run-18, superseding the run-13 93.769% ± 0.054%);
  the union tiles with 13 gaps, exactly the 13 timeout nodes; boxes 877
  and 897 are closed by wall+modulus; 11 gap cells stay open. No class
  change.

## Record fixes in this commit
1. New `programme/RUN18_MANUSCRIPT_NOTES.md` (run-18 per-lane notes, with
   grades and citations).
2. New `programme/RECORD_FIXES_run18.md` (this file).
3. No edit to the gap inventory (counts unchanged, no class move — the
   same as the run-17 record). No edit to `RUN17_MANUSCRIPT_NOTES.md`:
   its statements were correct as of run 17; the two points run 18 moves
   on — the coverage figure (93.769% ± 0.054%) and the 877/897 "pending
   wall-certificate values" status — are superseded by run 18 and are
   recorded in `RUN18_MANUSCRIPT_NOTES.md`, not by rewriting the run-17
   notes.

## Lessons (global numbers assigned by the adjudicator)
119 lessons: R18-F-780…848 (69 failures), R18-S-397…446 (50 successes).
Assignment in `swarm/run18/adj/LESSONS_ASSIGNMENT.md`. Two files used
global numbers while the run was in flight and collided (A-2b and E-3b
both started at R18-F-780 / R18-S-397); A-2b filed first and keeps its
numbers, E-3b's entries were renumbered at close to R18-F-794–797 /
R18-S-415–417 (applied in `w-ge5/LESSONS_E-3b.md` and
`w-ge5/AMENDMENTS_E-3b.md` items 1 and 2; the adjudicator flagged item 1
only, the coordinator fixed item 2 as well — same stale citation). Next
run starts at R19-F-849 / R19-S-447.

## Amendments
All run-18 amendment proposals are tightening-only; none loosening was
adopted and none needs Brandon's word. The two queued loosening
amendments (AM-1, AM-L16-ge5-C) stay queued in
`research/vertex-ai-run/AMENDMENTS_PENDING_BRANDON.md`, untouched by
run 18. Tightening amendment recorded for run 19 (adjudicator issue 2):
forbid wall-clock times (and any run-varying field) in load-bearing
outputs; name `certificate` in advance where outputs cannot be
deterministic (the pre-registered `rerun` route is unpassable when
outputs embed `wall_s` — R18-F-817).

## Per-lane records (in `swarm/run18/`, not in the repo)
- G-D3: `w-gd3/D2b_REPORT.md`, `D3b_REPORT.md`, `D5_REPORT.md`;
  `v-gd3/VGD3_REPORT.md`; `v-gd3/d1801{a,b,c}/review.json`.
- G-E5: `w-ge5/E2b_REPORT.md`, `E3b_REPORT.md`, `E3c_REPORT.md`,
  `E4b_REPORT.md`; `w-ge5/V_REPORT_E2b.md`, `V_REPORT_E3b.md`,
  `V_REPORT_E3c.md`, `V_REPORT_E4b.md`;
  `w-ge5/review_D-1802{a,b,c,d}/review.json`.
- G-A12: `w-ga12/A1b_REPORT.md`, `A2b_REPORT.md`, `A3b_REPORT.md`,
  `A4b_REPORT.md`; `v-ga12/VGA12_REPORT.md`;
  `v-ga12/packets/D-1803{a,b,c,d}/review.json`.
- Adjudication: `adj/ADJUDICATION.md`, `adj/LESSONS_ASSIGNMENT.md`.
- Record verification: `w-rec18/RECOUNT.md`, `w-rec18/recount.py`,
  `w-rec18/logs/`.
- Pattern-seeker: `coord/PROPOSITIONS.md`, `coord/PS_ANSWERS.md`
  (12 propositions, all disposed; PS-R18-4 UNTESTED — the close carries
  the flag "scope challenged by PS-R18-4, untested").
- Coordination: `coord/STATE.md`, `coord/STEERING_LOG.md`,
  `coord/COMMON_BRIEF.md`, `exp/EXP-1801.md`, `EXP-1802.md`,
  `EXP-1803.md`.
- Lessons: all `LESSONS_*.md` files (lanes + verifiers), global numbers
  per `adj/LESSONS_ASSIGNMENT.md`.

## Run-19 priority carries (adjudicator §10)
PS-R18-4 test (tops-only lift faithfulness); PS-R18-9 ball-1 full
order-48 stabiliser derivation; $N=48$ re-run of D-5; E-3c block order +
re-priced msolve; E-2b CSE-bypassing construction via HC internals,
priced on prefixes first.
