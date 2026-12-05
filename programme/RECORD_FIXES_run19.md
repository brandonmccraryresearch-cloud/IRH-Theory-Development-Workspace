# RECORD_FIXES_run19.md — IRH run 19 end-of-run record

Branch `run19/record-end`, cut from main `e5b92cb` (the run-18 merge).
Adjudicated run-19 rulings: `swarm/run19/adj/ADJUDICATION.md`
(sha256 `c07387f582f9e50925ca20427604edb41aac222a9f46f4d63c57716dff52542c`),
lesson-number assignment `swarm/run19/adj/LESSONS_ASSIGNMENT.md`
(sha256 `0b1cbaf359013c01dcb93eccc697836e4f1b4e376cae844ba13d833caf5ecb81`).
Verifier reports: `swarm/run19/w-ga12/Vga12_REPORT.md`,
`swarm/run19/w-ge5/Vge5_REPORT.md`, `swarm/run19/w-gd3/Vgd3_REPORT.md`
(resume session, local compute only).
Record verification: `swarm/run19/w-rec19/Vrec19_REPORT.md` (NO-GO on two
text-only findings; both fixed; merge proceeds on the fixed record).
Review packets: `swarm/run19/w-gd3/review_D-1901{a,b,c}/review.json`,
`swarm/run19/w-ge5/review_D-1902{a,b,c,d,e}/review.json`,
`swarm/run19/w-ga12/review_D-1903{a,b,c}/review.json`
(all 11 PASS `check_record.py`, re-run by the coordinator and the record
verifier; results in `swarm/run19/w-rec19/logs/check_record_all11.log`).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only. The v-gd3
original verifier's VM runlogs and checker outputs are LOST (Wolfram
queue, Julia jobs, d3c-project-check, six rerun/control runlogs, the
d5b-ctrl census record, the 38 `.npy` field files of the D-5b census);
the resume verifier re-ran the local Python verification from local
data. No merged record depends on the lost evidence. B/F2 is dead for
D-1901b/c (the Wolfram/Julia independent routes are gone); D-1901a's
certificate route can never complete as filed.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, e5b92cb | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run19/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Sixth consecutive run with the count unmoved. Two claims upgraded
to B/F2 (D-1902d, D-1902e); five claims confirmed at C/F3/I1 (D-1901b,
D-1901c, D-1903a, D-1903b, D-1903c); one adjudicator-ruled C/F3/I1 on the
joint record (D-1901a); two KILL-CONFIRMED with no grade (D-1902a,
D-1902c); one NOT RUN (D-1902b):
- G-D3 stays OPEN-narrowed. The N=48 census kills the N=32
  scaling-mechanism reading (D-1901a, C/F3/I1 on the joint record —
  launcher log + 38 per-key runlogs, packet inconclusive); the converged
  branch reaches analytic energy (D-1901b, C/F3/I1); the soft-direction
  reading is killed decisively (D-1901c, C/F3/I1). B/F2 is dead for
  D-1901b/c — the Wolfram/Julia independent routes are LOST with the VM.
- G-E5 stays OPEN. The degree of J-comp 1 is 84, settled on two engines
  (D-1902d, B/F2/I1 — the EXP literal pass condition, two affine cuts
  agreeing, is NOT MET as written (83 vs 84), but the disagreement is a
  computed geometric fact with a complete explanation; C/F3 is the named
  fallback if the literal-pass reading governs); all three missed points
  are regular (D-1902e, B/F2/I1 — PS-R18-11 regularity leg CLOSED);
  D-1902a and D-1902c are killed (probe timeout EXIT=137; msolve
  segfault EXIT=139, no grade); D-1902b never ran (blocked by E-2c).
  The interval $[9171, 40959]$ is unchanged. No class change.
- G-A12 S2 stays OPEN-narrowed. Ball-1 argmin is ON the fixed locus
  (D-1903a, C/F3/I1 reduced strength — AM-1 caps B/F2); the aggregate
  enclosure fails (D-1903b, FAIL confirmed, C/F3/I1); the six
  I-tilde-crossing cells do not tile (D-1903c, GAP 6/6, residual 11
  stands, C/F3/I1). No class change.

## Record fixes in this commit
1. New `programme/RUN19_MANUSCRIPT_NOTES.md` (run-19 per-lane notes, with
   grades and citations).
2. New `programme/RECORD_FIXES_run19.md` (this file).
3. No edit to the gap inventory (counts unchanged, no class move — the
   same as the run-18 record). No edit to `RUN18_MANUSCRIPT_NOTES.md`:
   its statements were correct as of run 18; the two points run 19 moves
   on — the run-18 "2.944° B3-locus distance" and the "proven in run 18"
   line (both corrected below) — are superseded by run 19 and are
   recorded in `RUN19_MANUSCRIPT_NOTES.md`, not by rewriting the run-18
   notes.
4. Run-18 record corrections (from A-3c / PS-R19-12, adjudication §D-1903a):
   (a) the 2.944° "B3-locus distance" was measured against planes that
   are not fixed planes of the true linearised action — the true nearest
   fixed plane is $w_1+w_2-w_3=0$ at 0.673°; (b) the PRIOR "proven in run
   18" line is false (the stabiliser action was not proven in run 18).
5. A-2c: AM-VGA12-2's literal $|\Delta\mathrm{num\_lo}| \le 10^{-9}$
   absolute agreement is unmeetable in double precision at magnitude
   $9.26\times10^{9}$ (measured $1.9\times10^{-6}$); relative agreement
   $2.1\times10^{-16}$ (machine epsilon) is the correct scale. The lane's
   own a2c-ctrl prov record is structurally defective (input/output shas
   identical to the target's); the verifier's independent control rerun
   is the valid negative control.
6. D-3c: the negative control as executed drops a ± pair, not the single
   mode the frozen plan described (the single-mode drop raised
   KeyError; the first attempt log was overwritten by the rerun). The
   control still satisfies the canned-output check.
7. E-4c: two superseded lane error runlogs were overwritten by re-runs
   (runlog.sh truncates on re-run); the surviving record is sufficient
   (all 12 final lane logs EXIT=0, 0 `?` error lines).
8. D-5b: `prov_d5b-target.json` records absolute VM session paths
   (check_record.py cannot archive); the bundle archives the launcher log
   with the same bytes/sha `e0c81e50…`. The d5b-ctrl census record
   (CONTROL_PASS, 5/5 $D_4$ per the interim status) is LOST and is not
   filed as executed.
9. A-1c: the run-18 `/dev/shm` inputs were deleted 2026-12-04 08:24:17Z
   by an unknown process (record note); the rerun used sha-verified
   persistent copies recovered from the run-15 package and the run-16
   lane package.

## Lessons (global numbers assigned by the adjudicator)
115 lessons: R19-F-850…917 (68 failures), R19-S-447…493 (47 successes).
Assignment in `swarm/run19/adj/LESSONS_ASSIGNMENT.md`. Every lane file
independently started at R19-F-850 / R19-S-447 and collided; all were
renumbered at close by `swarm/run19/adj/renumber_lessons.py` in
lane-completion order (E-4c first, keeps its numbers). Next run starts at
R20-F-918 / R20-S-494.

## Amendments
All run-19 amendment proposals are tightening-only or neutral; none
loosening was adopted and none needs Brandon's word. The two queued
loosening amendments (AM-1, AM-L16-ge5-C) stay queued in
`research/vertex-ai-run/AMENDMENTS_PENDING_BRANDON.md`, untouched by
run 19. AM-E2c-4 is a deviation record (lane refined a frozen
construction once past the EXP kill clause; ruled within mandate), not an
amendment. The D-1902d literal-pass ruling is an adjudicator judgment
call on the filed claim, not an amendment — C/F3 is the named fallback.

## Per-lane records (in `swarm/run19/`, not in the repo)
- G-D3: `w-gd3/D5b_REPORT.md`, `D-3c_REPORT.md`, `D2c_REPORT.md`;
  `w-gd3/Vgd3_REPORT.md` (resume session, local compute only);
  `w-gd3/review_D-1901{a,b,c}/review.json`.
- G-E5: `w-ge5/E2c_REPORT.md`, `E3d_REPORT.md`, `E3e_REPORT.md`,
  `E4c_REPORT.md`; `w-ge5/Vge5_REPORT.md`;
  `w-ge5/review_D-1902{a,b,c,d,e}/review.json`.
- G-A12: `w-ga12/A1c_REPORT.md`, `A2c_REPORT.md`, `A3c_REPORT.md`;
  `w-ga12/Vga12_REPORT.md`;
  `w-ga12/review_D-1903{a,b,c}/review.json`.
- Adjudication: `adj/ADJUDICATION.md`, `adj/LESSONS_ASSIGNMENT.md`,
  `adj/renumber_lessons.py`.
- Record verification: `w-rec19/Vrec19_REPORT.md`,
  `w-rec19/recount.py`, `w-rec19/logs/check_record_all11.log`.
- Pattern-seeker: `coord/PROPOSITIONS.md`, `coord/PS_ANSWERS.md`
  (12 propositions, all disposed; PS-R19-7 MOOT/BLOCKED with E-2d;
  PS-R18-4 flag carried forward again — E-2d never ran).
- Coordination: `coord/STATE.md`, `coord/STEERING_LOG.md`,
  `coord/COMMON_BRIEF.md`, `exp/EXP-1901.md`, `EXP-1902.md`,
  `EXP-1903.md`.
- Lessons: all `LESSONS_*.md` files (lanes + verifiers), global numbers
  per `adj/LESSONS_ASSIGNMENT.md`.

## Run-20 priority carries (adjudicator §10 / close)
PS-R18-4 test (lift-is-faithful tabulation — blocked two runs running
on E-2c; needs a local HC route or a re-scoped construction);
PS-R19-11 guard ($\dim J_s \bmod 7$ — a future decomposition's GB
gives the dimension exactly); the D-5b census re-filed with the
aggregation as a new target (fresh prov over the 38 summaries +
aggregate only, local checker) if the adjudicator's joint-record ruling
is to be replaced by a packet verdict; E-2d tabulation once a component
list exists; D-1901b/c at F3 (no local route to F2 — no second engine
exists on this machine). All run-20 lanes are local-compute only;
no VM-return lanes ever.
