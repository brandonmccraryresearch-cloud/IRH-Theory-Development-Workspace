# Record fixes — IRH run 36 (merge record)

**Run:** 36, closed 2026-12-08 16:36 UTC. **Baseline:** IRH main `36a861a`.
**Verifier:** v-rec36, CONDITIONAL GO (report
`swarm/run36/v-rec36/VREC36_REPORT.md`, sha256
`47a52be6998d6a597c046a2e6f1925e74c28e2254f1fe5187a6c870d15ebe9b9`, 337 lines).
**Fixes R1–R3 applied by the parent agent at merge** (see below); no verdict
changes. **Recount:** 90/45/27/14/4 UNCHANGED (twenty-third straight run
unmoved). G-D3 and G-E5 stay open. **Merge:** branch `run36/record-end`, merged
--no-ff to main (see merge commit message for the hash).

## Lane verdicts (as filed and verified)

- **D-36b (EXP-3602, claim D-3602a): NOTDONE, no grade.** Block-start control
  failed at maxiter 400 (Ritz 0.708/0.711/0.735, no value near 0.02033; hist
  min 4.60 vs bar $10^{-6}$; Gram 3.11e-15 PASS; control wall 1859.0 s).
  Target NOT launched; no $r_1$ measured; D-31c KILL stands; PS-R32-8 stays
  PARKED. Checker 21/21 PASS. Packet skeleton (inconclusive, grade null),
  `check_record.py` rc=0.
- **E-36b (EXP-3603, claim D-3603a): MET, C/F3/I1, as a precision verdict
  only.** mpmath dps-120 full-277 $N_{mp}=277$, both extremals matched
  $\le 10^{-6}$ unique (y135 1.09e-07 arg 19, y221 9.31e-08 arg 20); acb
  prec-2048 rung $N=128$ (exhausted in-run). Checker 18/18 PASS (conda + venv
  re-execution). Packet filled (confirmed, F3), `check_record.py` rc=0.
  G-E5 stays open — the MET closes the full 277-count placement only, under
  the float-cast qualifier of ruling 2 below.

## Rulings

### Ruling 1 — D-36b NOTDONE stands (v-rec36 11a PASS)

v-rec36 re-derived the control failure from the filed artifacts, not from the
coordinator's gloss: filed history `d36b_hist_ctrl_j1.npz` selected column 0
read independently — shape (403, 3), min 4.6043392509671435, first
6667.6999930403435, last 4.647733939931041 — exactly the values in
`d36b_result.json`. Block Ritz 0.708/0.711/0.735; assembled spectrum
$-7.46\times10^{-8}$, $5.55\times10^{-13}$, $1.34\times10^{-12}$, 0.708, 0.720;
mode 4 by value is eig $1.342864\times10^{-12}$ (rel diff $\sim$1.0): MISS.
Rate 1545.6 s / 403 = 3.8352 s/iter; projection
$24.0103 + 3.8352357 \times 1200 = 4626.293270600937$ s < 7200 s (gate would
pass, moot). `hess_tgt36b` absent (verified); `d36b_result.json` has
`"r1": null`; the `"F": 2.19992e-07` field is the frozen KILL-band reference
constant (`d36b_decide.py:12`), not a run-36 measurement. The trajectory
overlay holds to iter 403 (0.98×) — start-independence confirmed at full
length, and EXP-3602's "changes the trajectory entirely" is contradicted
on-channel. The D-36b control observation is NOT presented as a stagnation
finding anywhere in the run-36 record.

### Ruling 2 — E-36b MET stands as frozen, and ONLY as a float-cast-route verdict (v-rec36 11h PASS — the most consequential ruling)

The overlap numbers were verified exactly from the filed overlap files
(`e36b_overlap_result.json`, `e36b_overlap.log` agree exactly): float-cast
route mpmath vs acb 128/128 within $10^{-6}$ (max 1.0896e-07, median
7.42e-14, worst arg 19); full-precision-midpoint route max 1.9036e-06, worst
arg 20, 127/128 within $10^{-6}$; float-cast effect (full vs float midpoints,
all 277) max 1.9968e-06; extremal input sensitivity dps-independent at
120/200/300 (arg 19: float 1.09e-07, full 4.54e-07; arg 20: float 9.31e-08,
full 1.90e-06). The full-precision-input variant would read 1.90e-06 at
arg 20 and would NOT match within $10^{-6}$. The route's input-sensitivity
noise at the extremals (~2e-6) exceeds the $10^{-6}$ bar.

**The MET stands as frozen** because (i) the frozen verdict rule is executed
by the staged code, and the staged code IS the float-cast route
(`e36b_ladder.py`: `tmid = mpf(float(roots[k].real)) + 1j*mpf(float(roots[k].imag))`,
complex128 arrays throughout; the same float-cast numbers were the run-35
desk numbers that populated the desk prediction; the checker re-derives them
18/18 — there is no mis-execution to correct); (ii) the full-precision
variant is a different, stricter procedure introduced post-freeze by the
pattern-seeker (PS-R36-11) — re-reading the verdict under it now would rewrite
the frozen rule after the run; (iii) the caveat is filed in all four places it
must be: the packet, the adjudication, the report, and STATE.md.

**The limit that travels with the MET:** the $10^{-6}$ bar is finer than the
route's own ~2e-6 input-sensitivity noise, so the MET's extremal leg is
decided by double-rounding, not by the mathematics. Read as a statement about
the points themselves (rather than about their double-roundings), "both
extremals match within $10^{-6}$" is FALSE at arg 20 at full precision. **The
E-36b MET must never be cited without the float-cast qualifier.** See ruling 9
(R3 carry-forward, mandatory for run 37).

### Ruling 3 — Recount byte-identical (v-rec36 11c PASS)

v-rec36 ran the frozen recount script (`swarm/run19/w-rec19/recount.py`,
run 19) fresh against the programme inventory: rc=0, output byte-identical
to `coord/recount36.log`. Totals 90/45/27/14/4; per-group A 35/15/10/10/0,
B 9/4/3/2/0, C 23/13/7/1/2, D 12/10/0/1/1, E 11/3/7/0/1. The OPEN list
independently counts to 45 (A 15, B 4, C 13, D 10, E 3). G-D3 and G-E5 both
OPEN. No gap closed. (The co-scientist-tasks copy of the inventory gives a
different tally and is not the programme source.)

### Ruling 4 — Freeze-fields gap: record correction 39 (v-rec36 R1, 11d FAIL narrow)

One harness-written result file lacks all four freeze fields
(`freeze_sha256`, `freeze_utc`, `git_sha`, `versions`):
`swarm/run36/w-gd3/d36b/hess_ctrl36b/d26c_tol7_result.json` (written in-run
2026-12-08 16:25:24 UTC by the control solve; keys present only `baselines`,
`blocks`, `cluster_files`, `control`). The parent verified by a sweep over
every `*.json` under `swarm/run36/w-gd3/` and `swarm/run36/w-ge5/` that this
is the ONLY lane/auxiliary JSON missing the fields (packet-schema files
`review.json` / `prov_*.json` excluded, per run-35 precedent — they are
validated by `check_record.py`, not lane result JSONs, and are not a
regression). All 11 other named lane/aux JSONs carry the fields at first run.

**Applied at merge:** filed `swarm/run36/coord/RECORD_CORRECTION_39.md`
(dated 2026-12-08 ~16:47 UTC) stating the gap; the filed JSON was NOT
rewritten and NOT backfilled, per v-rec36 R1 (rewriting would break its filed
identity; a re-run solely to stamp fields is disproportionate against a
~1,859 s control solve with 212 MB of binaries). Its provenance is
established by its siblings (`d36b_ctrl_result.json`, same run, same
producer, carries all four fields). The reframe desk's probe copy carries the
same gap; it is a reframe desk artifact, not a run-36 lane file, and no lane
verdict depends on it.

**Run-37 staging amendment (carried, tightening, no approval needed):** the
run-37 staging must write the four freeze fields into `d26c_tol7_result.json`
— and into every harness-written result file — at FIRST RUN, from the
producer script itself; the run-37 coordinator's `verify_inputs` and the lane
checkers must assert the fields on harness-written files too (the run-36
checkers did not cover this file, which is how the gap escaped). This
amendment is in the run-37 reframe brief.

### Ruling 5 — Tool-log corrections (v-rec36 R2, 11e CONDITIONAL)

All five claimed failure modes are explained in LESSONS.md (R36-F-1044–1048)
and the report's Incidents section. The log itself mis-recorded exit codes
and omitted two rows. **Applied at merge** (appended dated corrections; no
original row edited):

- Overlap 1st run exit 0 → **1** (traceback, R36-F-1047; a Python process
  dying on an uncaught exception exits 1). Same correction appended to
  `RUN36_REPORT.md` (its Incidents line "exit 0 with traceback" was
  self-contradictory).
- Added missing rows: `stage_d36b.py` 1st run, exit 1 (~15:5x UTC, R36-F-1044:
  `text.count("14041") == 1` failed, count was 2); `stage_e36b.py` 1st run,
  exit 1 (~15:52 UTC, R36-F-1045: `str.index()` on a twice-occurring
  sentinel). Exact minute for the d36b staging run is not recoverable from
  the filed record and is stated as such.
- 3rd overlap run: the row's exit 0 is the `grep -c` exit code, not the
  script's, and its "sensitivity stored" is false — per R36-F-1046 the run
  printed the sensitivity log lines but never stored them in the result JSON
  (KeyError on read-back), and a 4th run was required. The 3rd run is
  recorded as **FAILED (incomplete artifact)**. Its process exit code is NOT
  asserted: no filed log preserves it (`e36b_overlap.log` holds only the
  final run), and the evidence is consistent with the script exiting while
  writing an incomplete JSON, the failure surfacing on the coordinator's
  read-back check — so exit 1 is not claimed for it. v-rec36 11e concurs
  that the true exit code is not recoverable from the log as written.

With the appendix the tool log is complete as far as the filed record allows;
the 3rd overlap run's process exit code remains the one unrecoverable item.
The five runtime exitCode-1 execs from the coordinator's session map onto the
explained failure modes as far as the close record allows (v-rec36 could not
independently enumerate them; the ad-hoc 53-bit script exited 0 with wrong
numbers and an edit is not an exec, so the mapping is not one-to-one).

### Ruling 6 — PS-R36-8 filing correct; D-36a cut recorded with the corrected reason (v-rec36 11i PASS)

The value-position numbers in `PS-R36-8_FILING.md` (record correction 38)
match the parent-verified numbers exactly (s36_j3: $a_{484}$ rank 574/576,
$a_{16}$ rank 576/576, joint 45.61%; s36_j4: 574/575, 46.88%; s13_j3:
117/228, ~0.0003%). The agenda's blanket claim is corrected to "No
separation signature; the value-position candidate is case-unstable (s36 top
carriers, s13 not)" — the agenda file itself is frozen and unedited; the
correction lives in the filing. The sharpest reduced problem is the
case-instability of the $a_q$ top-carrier pattern, not a new lane.
PROPOSITIONS.md (mtime 16:33:35 UTC) was filled before RUN36_REPORT.md
(16:35:07 UTC); all 12 propositions have dispositions (11 register, 0 park,
1 kill — PS-R36-2 killed). PS-R36-8 was the only BLOCKING proposition and it
blocked no launch.

### Ruling 7 — PS-R35-7's spectral half CLOSED (v-rec36 11i PASS)

Closed only on the run-31 record: 0.02033 is the 5th assembled mode, next
after the $Y$-set (PS-R36-6), so the D-35b eigsh $k=4$ BY-VALUE criterion was
unmeetable by construction. The solver half is left open — D-36b tests it and
the control failed, so it stays open. The D-36b LOBPCG BY-VALUE criterion is
well-posed (the block seeks the smallest eigenvalues orthogonal to the same
$Y$-set, and 0.02033 is the next smallest after it).

### Ruling 8 — Standing narrowings and incident accounting (v-rec36 11j PASS)

- No "local optimum" wording for the D-27c fit anywhere in the run-36 record
  (recursive grep: zero hits except the agenda's own line asserting the grep
  is absent).
- D-30c/D-31c narrowings preserved: D-31c KILL stands as $r_1$ in-band on
  mode 4's own single-mode trajectory only; D-30c is not re-presented,
  broadened, or retracted anywhere in the run-36 record.
- Restart ~15:52 UTC (boot ~15:52:43): fell between the E-36b ladder and the
  D-36b control launch, no compute running, no data lost; symlinks restored
  via `restore_symlinks.sh` and versions re-verified 15:56 UTC.
- Lessons R36-F-1040..1048 / R36-S-588..590 present in `agy-config/LESSONS.md`,
  each exactly once, with the next-run line "Next run starts at R37-F-1049 /
  R37-S-591".
- STATE.md carries CLOSED (2026-12-08 16:36 UTC), the literal phrase "NOT
  READY", and the next-run line.
- Checker-stdout capture from the FINAL run (v-rec36 11f PASS): `d36b_chk.log`
  mtime == `d36b_chk_result.json` mtime, 21/21 PASS; `e36b_chk.log` mtime ==
  `e36b_chk_result.json` mtime, 18/18 PASS; `e36b_chk_venv.log` mtime ==
  `e36b_chk_venv_result.json` mtime, 18/18 PASS on a genuinely different
  interpreter (system Python 3.12.3, NumPy 2.5.5).
- PS-R24-9 discipline (v-rec36 11g PASS): D-36b a genuine branch test (not a
  D-35a predetermined-verdict repeat); the desk prediction stated as a lean
  from the decay-rate collapse, not a demonstration; E-36b MET stated
  live-but-undemonstrated beyond the 5/5 sample. Disclosed procedural
  difference: no separate PS-R24-9 deskcheck script was filed in run 36
  (unlike run 35); the report points to PS-R36-4 / PS-R36-9 as carrying the
  analysis.

### Ruling 9 — Run-37 registrations (v-rec36 R3 mandatory carry-forward + run-36 registrations)

- **R3 (verbatim, mandatory for the run-37 agenda, for any G-E5 lane):** "the
  E-36b MET is a float-cast-route verdict only; the next gate freezes
  full-precision-midpoint (or exact rational) evaluation, since the $10^{-6}$
  bar sits below the route's ~2e-6 input-sensitivity noise." No future
  citation of the E-36b MET may drop the float-cast qualifier. (Already
  registered in RUN36_REPORT.md "Run-37 registrations"; R3 makes the
  carry-forward mandatory.)
- **R1 staging amendment** (ruling 4): run-37 staging writes freeze fields at
  first run into every harness-written result file; checkers assert them.
- **D-36b:** preconditioner restoration ($M=Mop$, $c_{\mathrm{pre}}=1.0$,
  run-31 value) with run-34 seed 14041, separating $M$ from the seed
  (EXP-3602 §(e)). Caveat (PS-R36-7): the lever leaves $M$ confounded with
  $c_{\mathrm{pre}}$ — a convergent run-37 attributes to "restoration at
  $c_{\mathrm{pre}}=1.0$" jointly, not to $M$ alone; a fully clean separation
  would need a $2\times2$. Shift-invert stays CUT (dense LU 205.0 TiB).
- **E-36b:** the gap-closure condition for G-E5, not reachability (EXP-3603
  §(e)). If a future KILL fires with $N_{mp} < 128$, read it as "mpmath no
  better than (in fact worse than) acb" (PS-R36-12). A future lane should
  evaluate with full-precision midpoints or exact rational evaluation
  (PS-R36-11).
- **D-36a:** NONE — the cut stands with the corrected reason (record
  correction 38); sharpest reduced problem is the case-instability of the
  $a_q$ top-carrier pattern, not a new lane. **D-34a:** NONE frozen.
- Queued loosenings needing Brandon's word (unchanged): $H$ 1% gate removal,
  E-29a probe execution, A-36a $B=10^5$ CF test execution, D-30b
  gate/threshold re-freeze, the two run-16 rule-loosening amendments,
  pattern-seeker quick-check allowance (1→10 CPU-min, 1→4 GB).
- **Lesson prefix for run 37:** R37-F-1049 / R37-S-591.

## v-rec36 observations O1–O5 (carried, none verdict-affecting)

- **O1.** The KILL-band constant $F = 2.199920\times10^{-7}$
  (`d36b_decide.py:12`) differs from the run-31 $r_1$ quoted in EXP-3602
  ($2.199978\times10^{-7}$) by a relative $2.6\times10^{-5}$. Immaterial: no
  $r_1$ was measured in run 36 and both values sit inside the 10% band. Run
  37 should state the band centre's provenance.
- **O2.** The negative control is filed honestly but is weak at mpmath
  precision: with references exchanged, the dps-120 matching still reads
  matched=True for both extremals (the dists and args swap, as the `expected`
  field states); only the filed-precision route discriminates (neither
  matches). The gate's discriminating power at mpmath precision rests on the
  second-distance separation ($3.51\times10^{5}$), not on the exchange
  control.
- **O3.** The acb prec-2048 rung's "fullprec" extremal errors (3.91e-10 /
  4.25e-10) are error-ball quantities, not the full-precision
  midpoint-vs-reference distances the overlap run measures (4.54e-07 /
  1.90e-06); the two must not be compared as if they were the same statistic.
  The record does not conflate them.
- **O4.** The $j=0$ single reproduced its filed eigenvalue to 7.22e-12 relative
  in the run-36 control (0.7203905566951939 vs filed 0.7203905566899956) while
  the desk probe reproduced it exactly (rel diff 0.0). Unexplained, recorded
  in adjudication R36-1, immaterial (no gate reads $j=0$).
- **O5.** EXP-3602 §PS-R24-9 writes "192.03 at iter 30" for the probe block
  residual; the filed probe data (`desk36b_probe_result.json`) give iter 30 =
  203.08 and iter 32 = 192.03 (final). The FAIL population is unaffected
  (both $\gg 10^{-6}$), but the iteration label is off by two. Correct in the
  run-37 record if the probe is cited.

## Record corrections carried (reframe, 26–39)

26–35: as carried in the run-36 agenda (see `RUN36_AGENDA_REFRAMED.md`). 36:
the run-31/run-34 single-trajectory difference is a 4-line solver diff
($c_{\mathrm{pre}}$ 1.0→0.6, seed 14031→14041, $M=Mop$→$M=None$ at both
sites); fields/checkpoints byte-identical — $M$ confounded with seed. 37:
EXP-3502 "info = 0" phrasing imprecise (v-rec35 T2); eigsh has no info
return. 38 (PS-R36-8 filing): D-36a value-position numbers filed; agenda's
blanket claim corrected to "no separation signature; the value-position
candidate is case-unstable (s36 top carriers, s13 not)". 39 (v-rec36 R1):
harness-written `hess_ctrl36b/d26c_tol7_result.json` lacks all four freeze
fields; filed as a dated correction, not rewritten; run-37 staging amendment
carried (ruling 4).

## Fixes applied at merge (parent agent, 2026-12-08 ~16:47–16:49 UTC)

- **R1:** `swarm/run36/coord/RECORD_CORRECTION_39.md` filed (see ruling 4).
  The filed `d26c_tol7_result.json` was NOT rewritten. Scope verified by a
  parent sweep over every `*.json` under `swarm/run36/w-gd3/` and
  `swarm/run36/w-ge5/`: the only lane/aux JSON missing the fields.
- **R2:** dated correction appended to `swarm/run36/coord/tool_log.md` and to
  `research/vertex-ai-run/RUN36_REPORT.md` (see ruling 5). No original row or
  line edited. `check_record.py` re-run by the parent on both packets after
  the fixes: rc=0 each.
- **R3:** no run-36 file change (the qualifier is already in the packet,
  adjudication, report, and STATE.md). Carried verbatim into the run-37
  reframe brief as a mandatory agenda requirement (ruling 9).
