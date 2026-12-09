# Record fixes — IRH run 38 (merge record)

**Run:** 38, closed 2026-12-09 00:09 UTC. **Baseline:** IRH main `4937c2a`.
**Verifier:** v-rec38, CONDITIONAL GO (report
`swarm/run38/v-rec38/VREC38_REPORT.md`, sha256
`73f283284e0389c2cd0e4eda94d72f1b213af8a784e282b715b1e80a705918d9`).
**Fixes R1–R5 applied by the parent agent at merge** (see below): R1 filed the
run-37 correction file; R2 reconciled in this record; R3–R5 are run-39
process rules carried into the reframe brief and recorded here. No verdict
changes; no lane re-run. **Recount:** 90/45/27/14/4 UNCHANGED (twenty-fifth
straight run unmoved). G-D3 and G-E5 stay open in the ledger. **Merge:**
branch `run38/record-end`, merged --no-ff to main (see merge commit message
for the hash).

## Lane verdicts (as filed and verified)

- **D-38 (EXP-3801, claim D-3801a): MET, C/F3/I1.** Setup PASS (first-five
  eigvals reproduce the run-37 control's filed values EXACTLY, resid rel
  diffs all 0, Gram 1.02e-14). Control PASS: mode 5 eig
  0.07224997847869725, resid 3.76e-07, hist min 3.76e-07, Gram 1.02e-14;
  TRUE iters 400, rate 1.0403 s/iter, projection 1281.0 s ≤ 7200 s. Target:
  $e_5$ = 0.07224997847869725 ($e_5/0.02033$ = 3.5539, above the 1.01 band),
  resid 3.76e-07, Gram 1.02e-14, duplicate None, best iter 60, TRUE iters
  1200; wall 1257.5 s, peak 1407.4 MB. Count below 0.02033 is 4 — the
  $Y$-constraint set is complete. Checker 49/49 PASS twice (in-lane conda +
  system-Python re-execution). Packet filled (confirmed, F3),
  `check_record.py` rc=0.
- **D-38b (EXP-3802, claim D-3802a): MET, C/F3/I1.** j=0 setup PASS (eig
  −2.889388e-13, diff 8.93e-10 vs the 1e-9 absolute bar — a thin 1.07e-10
  margin, as filed; hist final 1.91e-10). Control PASS: mode 4 eig
  0.020330040844146507 (rel diff 2.01e-06), resid 7.80e-11, Gram 1.62e-14,
  hist min 7.73e-11; TRUE iters block 163 / j=0 400 / j=1 70; rates 3.1969 /
  0.8958 / 0.9043 s/iter; projection 3460.1 s ≤ 7200 s. Target: $r_1$ =
  7.799437826543726e-11 ($F$ = 2.199920e-07, $r_1/F$ = 0.0004, far below the
  1.1e-07 band) — the floor MOVES with the seed; $j=1$ CONVERGED (TRUE iters
  70) where run-37's did not. Wall 1688.1 s, peak 2398.7 MB. Mechanism + the
  PS-R38-5 three-stream confound are in the verdict reason. Checker 57/57
  PASS twice (in-lane conda + system-Python re-execution). Packet filled
  (confirmed, F3), `check_record.py` rc=0.

## Rulings

### Ruling 1 — D-38 MET stands (v-rec38 11a PASS)

v-rec38 re-derived $e_5$ = 0.07224997847869725 against the band 0.0205333
(ratio 3.5539), the count below 0.02033 (4), the setup reproduction, and the
price gate (recomputed 1281.0142464160922 s ≤ 7200 s). The true-iters
sidecar correction is accepted (see R1 below): the checker derives TRUE
1200 independently from the log, the verdict reads only $e_5$, and the gate
used the control's correct TRUE 400.

### Ruling 2 — D-38b MET stands (v-rec38 11b PASS)

v-rec38 re-derived $r_1$ = 7.799437826543726e-11 ($r_1/F$ = 0.0004), the
$j=1$ convergence (TRUE 70), the $j=0$ setup diff 8.927110612024853e-10,
and the price gate (recomputed exactly 3460.0943614982707 s ≤ 7200 s). Both
restarts killed target launches that filed nothing; the filed solve is the
second relaunch from scratch. R38-F-1072 stands: the si-0 block is NOT
bit-reproducible across restarts (control + killed-run-1 both 119 iters /
exit 163 bit-identical; post-restart-1 launch 149 iters / exit 148, first
eigval −7.547025e-08 vs −7.547016e-08; filed post-restart-2 launch 119
again, bit-identical to the control). PS-R38-6's staged block-cap
bit-identity is refuted across boots but held within a boot; the filed
record is unaffected and the price gate survives as an upper bound (target
block TRUE iters 148 < control 163). The D-38b control re-run was
deterministic (assembly identical to run-1 after the R38-F-1071 fix).

### Ruling 3 — Recount 90/45/27/14/4 (v-rec38 11c PASS)

The frozen recount was re-run by v-rec38: per-entry lines byte-identical
to run 37. G-D3 and G-E5 stay open in the ledger; no lane edits the
inventory. The ledger-vs-gap-closure distinction stands (a lane MET that
meets a gap's closure condition as frozen does not move the recount until
the inventory file is edited and the recount re-run).

### Ruling 4 — Freeze fields (v-rec38 11d PASS)

All 37 result JSONs carry all four freeze fields — no recurrence of the
run-36/37 harness-written gap. The correction file
`d38b_trueiters_correction.json` is freeze-stamped too.

### Ruling 5 — Tool log (v-rec38 11e CONDITIONAL PASS, resolved by R2)

9 of the 10 runtime failed items are unaccounted by session id (see R2
below). Only 1 of the 3 exitCode-1 items is accounted (the 22:27 R38-F-1071
control-driver crash). The tool log also carries 9 placeholder-timestamp
rows (see R2). The log is otherwise complete: every lane step, both
restarts, the relaunch accounting, and the close documents are present.

### Ruling 6 — Checker capture (v-rec38 11f CONDITIONAL PASS, resolved by R4)

49/49 and 57/57 verified twice each from the result JSONs (conda 3.11.16 /
NumPy 2.4.6 in-lane; system 3.12.3 / NumPy 1.26.4 re-execution) — the
run-37 R1 error does not recur. But the packets' claim that the in-lane
checker logs `d38b_chk.log` / `d38c_chk.log` are "filed in the lane dir"
is false (see R4): no such files exist. The counts are corroborated, so
the packets stand.

### Ruling 7 — The true-iters sidecar is accepted (v-rec38 11h PASS)

The sidecar correction (`d38b_trueiters_correction.json`: filed 62 → TRUE
1200) is accepted: the checker derives TRUE 1200 independently from the
log, the verdict reads only $e_5$, and the gate used the control's correct
TRUE 400. No decider re-run is needed. The run-37 pre-existing defect is
filed by R1 below.

### Ruling 8 — Narrowings and incidents preserved (v-rec38 11j PASS)

No "local optimum" wording anywhere. The D-30c narrowing (returned
residual only), D-31c narrowing (single-mode trajectory only), and D-37
control-observation scoping are preserved. Both restarts are accounted as
LOST (~25 min + ~12 min partial compute, partials preserved). STATE.md is
CLOSED with the literal "NOT READY" and the next-run line. The PS-R38-2
duplicate-rule widening is QUEUED as a loosening needing Brandon's word,
not executed. Minor note from v-rec38: the literal string "D-30c" occurs
nowhere in the run-38 tree (the D-31c/D-37 narrowings are preserved; the
control-observation line names D-34c/D-35b/D-36b/D-37).

## Fixes applied at merge (v-rec38 R1–R5)

### R1 — Run-37 true-iters defect filed

`d37b_result.json` still files `true_iters` 61 (sliced; TRUE 1200),
disclosed in the run-38 correction file but uncorrected. Filed now as a
new correction file (no lane edit — the run-37 lane is closed and merged):
`swarm/run37/w-gd3/d37b/d37b_trueiters_correction.json`. Verified by the
parent from the run-37 record before filing: `d37b_result.json`
`true_iters` 61; `d37b_target_solve.log:35` "UserWarning: Exited at
iteration 1200 with accuracies"; line 38 "Use iteration 59 instead"; line
46 "lobpcg single-mode even 1 j 1 iters 61 eigval 0.020330040843692596".
The filed 61 is the $j=1$ (mode-4) single's sliced history length (best 59
+ 2); the TRUE value is 1200 (exit message). Impact NONE on the run-37
verdict (KILL reads only $r_1$ = 2.1999928254742363e-07) or the price gate
(control TRUE 400, rate 1.11375 s/iter, projection 1371.6 s). The file
mirrors the run-38 correction format (filed/corrected values, evidence,
rule correction 42, freeze fields EXP-3701v2 `b2472c2597cf…`, 17:30 UTC,
git `4937c2a` — the merge the correction is filed under).

### R2 — The 10 runtime items reconciled in this record; placeholder timestamps ended in run 39

The runtime record shows 10 failed items from the coordinator's session.
Reconciliation (verified by the parent; the coordinator's tool log does
not enumerate them by session id):

- **6× exec `output_drain_timeout` (exitCode 0): UNACCOUNTED by session
  id.** Long waits on background solves; the jobs themselves appear in the
  tool log (exit "-" launch rows / exit 0 finish rows), but the
  drain-timeout sessions are not named there.
- **3× exec exitCode 1: 1 ACCOUNTED, 2 UNACCOUNTED.** Accounted: the 22:27
  R38-F-1071 control-driver crash (tool-log row, exit 1; solve ok, driver
  assert failed, no result filed, re-run deterministically). The other two
  are not identifiable from any filed record — most likely first-run
  failures of staging/verify/checker steps that the coordinator re-ran,
  but no filed record names them (run-32/run-35 precedent: carried as
  unaccounted-for).
- **1× `process.kill` SIGTERM (session `proc_2fae305ad53c`):
  UNACCOUNTED.** The id appears NOWHERE in the run-38 tree or the report
  (verified by the parent with a tree-wide grep). The tool log names a
  different id, `proc_73ac071b12b6`, as the wait session SIGTERM'd in
  restart #2. Whether `proc_2fae305ad53c` is the same session under a
  runtime-side id or a separate kill cannot be established from the filed
  record.
- **Placeholder timestamps: 9 rows, not 5.** v-rec38's count is correct:
  21:2x ×2 (staging rows 8–9), 22:0x ×2 (rows 15–16), 22:3x ×2 (rows
  18–19), 00:0x ×3 (rows 30–32). The parent's pre-v-rec count of 5 was
  wrong — it counted only the ":0x" rows and missed the "2x"/"3x" rows.
  (Correction to the parent's own count, recorded here.)
- **Run-39 rules carried into the reframe brief:** every tool-log row
  carries an exact timestamp (no "x" placeholders); the coordinator's
  failed-exec accounting enumerates every runtime failed item by session
  id (drain-timeouts included, with the job they waited on).

### R3 — Unexplained `d38c_ctrl.py` touch after the checker pass (no run-38 file change; run-39 rule)

`d38c_ctrl.py` mtime 00:05:36 postdates the checker final run
(`d38c_chk_result.json` 00:03:25), unexplained in the filed record. The
parent verified the content IS the fixed version (line 176 `n_b0 =
int(hb0["hist"].shape[0])`, line 175 crash comment, line 245
`len_hist_block` wart) — but no filed hash proves byte-identity with the
22:44 version that the checker passed. No run-38 file was changed: the
touch cannot be retroactively proven benign or harmful, and the checker
result (57/57) stands on the filed artifacts. **Run-39 rule carried into
the reframe brief:** freeze lane drivers at checker pass; any touch after
that forces a checker re-run + a note in the tool log.

### R4 — Packets falsely cite in-lane checker logs that do not exist (no run-38 file change; run-39 rule)

Both packets claim the in-lane checker logs `d38b_chk.log` /
`d38c_chk.log` are "filed in the lane dir". Verified by the parent: no
such files exist in either lane dir (`ls`: No such file or directory).
Only the tool-log rows and the checker result JSONs attest the in-lane
runs; `check_record.py` rc=0 missed the false citation. The counts are
corroborated (49/49 and 57/57 from the result JSONs, plus the
system-Python re-executions), so the packets stand and no packet was
rebuilt. **Run-39 rule carried into the reframe brief:** the builder must
capture in-lane checker stdout to `d38*_chk.log` or drop the citation
from the packet.

### R5 — Gate-reading ordering is existence-only (no run-38 file change; run-39 rule)

The checker asserts the gate reading exists, not that it predates the
target. The `d38c` gate reading mtime (23:12:47) postdates the first
killed launch (22:45). Verified by the parent: the FILED target result
(`d38c_result.json`, 23:40:55) postdates the gate reading, and the
`d38b` gate reading (21:31:33) predates its target result (21:52:31) —
so the gate stands for run 38 (the filed relaunch postdates the gate
reading). **Run-39 rule carried into the reframe brief:** the checker
must assert gate-reading mtime < target-result mtime, write-once.

## Re-verification after the fixes

`check_record.py` (canonical UM-1 copy) was re-run by the parent on both
packet directories before v-rec38 spawned: rc=0 on
`w-gd3/review_D-3801a` and rc=0 on `w-gd3/review_D-3802a`. The R1 fix
adds one new file to the run-37 tree (a correction record, not a lane
edit); no run-38 file was edited in place. No verdict changes; no lane
re-run.

## Incidents carried

- Restart 1 (~22:59 UTC) killed the first D-38b target launch (decider pid
  6335 gone; target log ends at the si-0 block checkpoint, sub-blocks done
  1 of 8). LOST: ~25 min of partial target compute. Symlinks restored and
  versions re-verified before the relaunch from scratch.
- Restart 2 (~23:11 UTC) killed the second D-38b target launch (decider
  pid 1816 gone; wait session SIGTERM'd). LOST: ~12 min of partial target
  compute. Partial outdir + logs preserved, not resumed.
- R38-F-1072: the si-0 block is boot-sensitive (119 vs 149 iters across
  restarts with identical code, seed, and inputs). Bit-identity holds
  within a boot, not across boots. The filed target's block IS
  bit-identical to the control's.

## Run-39 registrations

- **D-38 MET → the (Mop, 0.6) cell:** the $M$-vs-$c_{\mathrm{pre}}$
  separation (PS-R36-7's open path; EXP-3801 §(e) next attack).
- **D-38b MET → the floor's seed-dependence curve:** a second fresh seed,
  or the $j=1$ trajectory shape as a function of seed.
- **Standing:** PS-R27-12b CLOSED-unaffordable; PS-R18-4 blocked-by-closure;
  AM-PENDING-R23-1 QUEUED; the PS-R38-2 duplicate-rule widening is QUEUED
  as a loosening needing Brandon's word; A-36a $B=10^5$ test, E-29a probe,
  D-30b gate re-freeze, $H$ 1% gate removal still need Brandon's word.
  Lesson prefix R39-F-1073 / R39-S-599.
- **Process requirements carried into run 39:** freeze fields at first run
  into every harness-written file; a price-gate denominator is the solver's
  TRUE iteration count (exit message), never `len(hist)` on maxiter-exit;
  per-arg partial intermediates are outside the freeze-fields amendment
  (run-37 R3 ruling); a checker re-execution claimed under a second binary
  must be verified from the result JSON's `versions` stamp; a common
  denominator is `lcm()`, never `max()`; never nest `flock` on the same
  lock file; long builders run with `python3 -u`; `flock` wrappers use
  `flock … bash -c`; **freeze lane drivers at checker pass — any touch
  forces a checker re-run + note (R3)**; **the checker asserts
  gate-reading mtime < target-result mtime, write-once (R5)**; **the
  builder captures in-lane checker stdout to `d38*_chk.log` or drops the
  citation (R4)**; **every tool-log row carries an exact timestamp and the
  failed-exec accounting enumerates every runtime failed item by session
  id (R2)**.
