# RECORD_FIXES_run17.md — IRH run 17 end-of-run record

Branch `run17/record-end`, cut from main `bd279cb` (the run-16 merge).
Adjudicated run-17 rulings: `swarm/run17/adj/a-gd3_RULING.md`,
`a-ge5_RULING.md`, `a-ga12_RULING.md`. Verifier reports:
`swarm/run17/v-gd3/V_REPORT_D1.md`, `V_REPORT_D2.md`, `V_REPORT_D3.md`,
`V_REPORT_D4.md`; `swarm/run17/v-ge5/V_REPORT_GE5.md`;
`swarm/run17/v-ga12/V_REPORT_GA12.md`. Review packets:
`swarm/run17/w-gd3/review_D-1701{a,b,c,d}.json`,
`w-ge5/review_D-1702{a,b,c}.json`, `w-ga12/review_D-1703{a,b,c,d}.json`
(filled from the rulings; check_record.py results in
`swarm/run17/adj/CHECK_RECORD_RESULTS.md`).

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, bd279cb | (see log) | 90 / 45 / 27 / 14 / 4 |
| tip, run17/record-end | (see log) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes:
- G-D3 stays OPEN-narrowed. Run-17 narrowings (D-2 triad-leak
  classification, D-1 grid answer, D-3/D-4 confirmations) are scoped
  sub-items inside G-D3, not a new gap id and not a class change.
- G-E5 stays OPEN. Comp 2's degree (126) is confirmed on three cuts;
  comp 8's degree (84) is unresolved; E-3 is blocked; E-2 step (3) was
  not executed. No class change.
- G-A12 S2 stays OPEN. Coverage 93.769% ±0.054% (run-13); 990/1003 node
  tally unchanged; A-4 killed (11/13 boxes not coverable, 2 candidates);
  A-3 not attempted. No class change.

## Record fixes in this commit
1. `programme/RUN16_MANUSCRIPT_NOTES.md` line 25: replaced "S2 is OPEN;
   the overall G-A12 grade stays F3 (S1 part unchanged)" with "S2 is OPEN
   (a-ga12 §R10); G-A12's first Status line (CLOSED-scoped, run 11) is
   unchanged." (Leftover from the run-16 record-verifier pass; the
   original phrasing implied a grade for G-A12 that the S2 part does not
   carry. The literal phrase replacement would have doubled "S2 is OPEN",
   so the whole clause was replaced.)
2. New `programme/RUN17_MANUSCRIPT_NOTES.md` (run-17 per-lane notes, with
   grades and citations).
3. New `programme/RECORD_FIXES_run17.md` (this file).

## Per-lane records (in `swarm/run17/`, not in the repo)
- G-D3: `w-gd3/D1_REPORT.md`, `D2_REPORT.md`, `D3_REPORT.md`,
  `D4_REPORT.md`, `CLAIMS_D1.md`, `CLAIMS_D2.md`, `CLAIMS_D3.md`;
  `v-gd3/V_REPORT_D1.md`, `V_REPORT_D2.md`, `V_REPORT_D3.md`,
  `V_REPORT_D4.md`; `w-gd3/review_D-1701{a,b,c,d}.json`.
- G-E5: `w-ge5/E2_PILOT_REPORT.md`, `E4_REPORT.md`;
  `v-ge5/V_REPORT_GE5.md`; `w-ge5/review_D-1702{a,b,c}.json`.
- G-A12: `w-ga12/A1_REPORT.md`, `A2_REPORT.md`, `A4_REPORT.md`;
  `v-ga12/V_REPORT_GA12.md`; `w-ga12/review_D-1703{a,b,c,d}.json`.
- Adjudication: `adj/a-gd3_RULING.md`, `a-ge5_RULING.md`,
  `a-ga12_RULING.md`, `adj/CHECK_RECORD_RESULTS.md`,
  `adj/fill_review.py`.
- Pattern-seeker: `coord/PROPOSITIONS.md`, `coord/DISPOSITIONS.md`,
  `coord/PS_ANSWERS.md`, `coord/PS_R16_5_FREEZE.md`.
- Coordination: `coord/STATE.md`, `coord/STEERING_LOG.md`,
  `coord/LESSONS_DRAFT.md`, `coord/ADDENDUM_D1_RESCOPE.md`,
  `coord/ADDENDUM_E2_PILOT.md`, `coord/ADDENDUM_A3_S2_AT_V.md`.
