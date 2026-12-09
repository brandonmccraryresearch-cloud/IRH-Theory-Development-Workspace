# Record fixes — IRH run 39 (merge record)

**Run:** 39, closed 2026-12-09 01:49 UTC. **Baseline:** IRH main `8b2c0e9`.
**Verifier:** v-rec39, CONDITIONAL GO (report
`swarm/run39/v-rec39/VREC39_REPORT.md`, sha256
`a1a448695bdfded7bb83a22a6265b779680072fa82f0de3935c9d398f073e72c`).
**Fixes R1–R3 applied by the parent agent at merge** (see below): R1 carried
as unaccounted-for in this record; R2 recorded by a correction note
appended to the tool log (no original row edited); R3 filed here as record
correction 57. No verdict changes; no lane re-run. **Recount:**
90/45/27/14/4 UNCHANGED (twenty-sixth straight run unmoved). G-D3 and
G-E5 stay open in the ledger. **Merge:** branch `run39/record-end`,
merged --no-ff to main (see merge commit message for the hash).

## Lane verdicts (as filed and verified)

- **D-39 (EXP-3901, claim D-3901a): MET, C/F3/I1.** The (Mop, 0.6) cell,
  seed fixed 14041. j=0 setup PASS (eig diff 8.945109525622112e-10 vs the
  1e-9 ABSOLUTE bar — a thin 1.05e-10 margin, as in run 38b; hist final
  8.712400750397502e-11). Control PASS: mode 4 eig 0.02033004084414666
  (rel diff 2.01e-06), explicit residual 7.609227444221043e-11, Gram
  8.992806499463768e-15, hist min 7.575610786662387e-11; TRUE iters block
  164 / $j=0$ 95 / $j=1$ 79, all CONVERGED; rates 3.5506 / 0.8684 / 0.8848
  s/iter; overhead 22.4 s; projection 3546.5 s ≤ 7200 s; wall 757.1 s,
  peak 2400.7 MB. Target: $r_1$ = 7.609227444221043e-11 ($F$ =
  2.199920e-07, $r_1/F$ = 0.0003, far below the 1.1e-07 band) — the floor
  MOVES with $c_{pre}$; $c_{pre}$ is load-bearing and the D-37 KILL does
  not generalize to $c_{pre} = 0.6$. Both singles CONVERGED at maxiter
  1200 (TRUE iters $j=0$ 95 / $j=1$ 79, best_iter None); wall 771.2 s,
  peak 2418.9 MB. Target assembly eigvals identical to the control's to
  full precision. Checker 58/58 PASS twice (in-lane conda + system-Python
  re-execution). Packet filled (confirmed, F3), `check_record.py` rc=0.
- **D-39b (EXP-3902, claim D-3902a): MET, C/F3/I1.** Second fresh seed
  14061, $c_{pre}$ = 1.0. j=0 setup PASS (eig diff 8.945109591173763e-10,
  margin 1.05e-10; hist final 8.744993224021813e-11). Control PASS: mode 4
  eig 0.020330040844146875 (rel diff 2.01e-06), explicit residual
  8.399980186849093e-11, Gram 9.769962616701378e-15, hist min
  8.381096207320647e-11; TRUE iters block 125 / $j=0$ 118 / $j=1$ 64, all
  CONVERGED; rates 3.5920 / 0.8907 / 0.9281 s/iter; overhead 14.9 s;
  projection 3634.2 s ≤ 7200 s; wall 628.4 s, peak 2421.7 MB. Target:
  $r_1$ = 8.399980186849093e-11 ($F$ = 2.199920e-07, $r_1/F$ = 0.0004) —
  the floor MOVES again on the second fresh seed (2 of 2); the D-31c/D-37
  KILLs are seed-conditional. Both singles CONVERGED at maxiter 1200
  (TRUE iters $j=0$ 118 / $j=1$ 64, best_iter None); wall 635.7 s, peak
  2421.1 MB. The PS-R38-5 three-stream confound is in the verdict reason.
  Checker 58/58 PASS twice (in-lane conda + system-Python re-execution).
  Packet filled (confirmed, F3), `check_record.py` rc=0.

## Rulings

### Ruling 1 — D-39 MET stands (v-rec39 11a PASS)

v-rec39 re-derived $r_1$ = 7.609227444221043e-11 against the MET band
($r_1/F$ = 0.00034588655243013576), the control gate, and the price gate
(recomputed 3546.48 ≈ 3546.5 s ≤ 7200 s, TRUE denominators throughout).
TRUE iters verified by direct NumPy read of the filed `.npz` files
(control lengths 166/97/81, target 97/81). The $c_{pre}$ lever is
isolated (seed fixed 14041); the MET is a returned-residual/floor
reading only.

### Ruling 2 — D-39b MET stands (v-rec39 11b PASS)

v-rec39 re-derived $r_1$ = 8.399980186849093e-11 ($r_1/F$ =
0.0003818311659900857), the $j=1$ convergence (TRUE 64), and the price
gate (recomputed 3634.22 ≈ 3634.2 s ≤ 7200 s). The gate uses block TRUE
125 (branch `len(hist) − 2 = 127 − 2`); the "127 iters" wording is a
mislabel, filed as correction 57 below (R3). The second fresh seed
moves the floor; the D-31c/D-37 KILLs are seed-conditional, not
retracted.

### Ruling 3 — Recount 90/45/27/14/4 (v-rec39 11c PASS)

The frozen recount was re-run by v-rec39 (and independently by the
parent before v-rec39 spawned): per-entry lines byte-identical to run
38 (only the header label differs). G-D3 and G-E5 stay open in the
ledger; no lane edits the inventory. The ledger-vs-gap-closure
distinction stands (a lane MET that meets a gap's closure condition as
frozen does not move the recount until the inventory file is edited and
the recount re-run). The E-37 MET ledger update remains a separate
parent action.

### Ruling 4 — Freeze fields (v-rec39 11d PASS)

Sweep of every `*.json` under `w-gd3/` (26 files): all carry
`freeze_sha256`, `freeze_utc`, `git_sha`, `versions`, except the ruled
exclusions — the staged `*_negctrl_input.json` files (2) and the
packet-schema `prov_*.json` (8) plus `review.json` (2). The
harness-written `hess_ctrl39b/` and `hess_tgt39b/`
`d26c_tol7_result.json` files (all four) carry all four fields at first
run — no recurrence of the run-34/36 harness-written gap. The desk probe
result JSON also carries all four fields.

### Ruling 5 — Tool log (v-rec39 11e FAILS as filed, resolved by R1/R2)

The four `output_drain_timeout` items are each accounted by session id
with the job they waited on, and the D-39 control launch 1 staging-assert
failure (rc=1, 00:49 UTC, R39-F-1075) is the single exit-1 row in the
tool log. But the adjudication's assertion "No other runtime failed
items" does not stand (see R1): the runtime record lists three nonzero
coordinator exec exits, only one of which is in the tool log. And the
tool log carries a duplicate recount row (see R2): 27 data rows, not 26.
The log is otherwise complete: every lane step, the boot-identity
recording, and the close documents are present; all rows carry exact
timestamps (the v-rec38 R2 placeholder problem does not recur).

### Ruling 6 — Checker capture (v-rec39 11f PASS)

58/58 verified twice per lane from the result JSON stamps (conda 3.11.16
/ NumPy 2.4.6 in-lane; system 3.12.3 / NumPy 1.26.4 re-execution) — the
run-37 R1 error does not recur. The in-lane checker logs `d39b_chk.log`
/ `d39c_chk.log` exist in the lane dirs and are from the FINAL checker
runs (mtimes 01:19:27 / 01:46:02, after the target results) — the
v-rec38 R4 false citation does not recur. The v-rec38 R5 gate-mtime
check holds from filesystem mtimes (d39b gate 01:04:56 < result
01:17:47; d39c gate 01:32:50 < result 01:43:26). The sys checker code is
byte-identical to the in-lane checker except the output filename.
`check_record.py` rc=0 on both packets on the parent's re-run and on
v-rec39's re-run.

### Ruling 7 — True-iters discipline holds; no sidecar (v-rec39 11h PASS)

Both deciders define `true_iters()` with per-call attribution by log
segment (exit-warning search restricted to the interval between anchors;
at most one exit warning per call asserted; else `len(hist) − 2` with the
branch string), and both checkers assert the helper's per-call
attribution. Lane drivers frozen at checker pass (tool-log FREEZE rows
01:19 / 01:46); filesystem mtimes confirm no driver postdates its
checker pass. No sidecar true-iters correction file was needed or exists
(tree search for `*sidecar*` / `*correction*.json` returns nothing). The
run-37/38 sidecar defect does not recur: the deciders filed TRUE iters
correctly at first run.

### Ruling 8 — PS-R39-5 boot identity (v-rec39 11i PASS)

All 12 propositions disposed (12 register, 0 park, 0 kill); disposition
table filled. PS-R39-5 (BLOCKING-adjacent) was actioned before any target
launched (tool-log rows 00:52 precede the 01:05 / 01:32 launches). Single
boot `e5566294-20f7-491a-b128-aea57d88a65d` (btime 1796775249 = 2026-12-09
00:14:09 UTC); uptimes monotonic (32 min at 00:46 verify, 38 min at
00:52, 3047 s at the D-39 gate, 4721 s at the D-39b gate); no restart
fell. Filed target blocks bit-identical to controls (eigvals equal to
full precision; history lengths identical — D-39 sub-block 166 both,
D-39b 127 both). The "127 iters" wording is R3; the bit-identity claim
itself is true.

### Ruling 9 — Desk discipline; corrections 52–56 verified (v-rec39 11g PASS)

- **52 (PS-R39-4):** iter-30 overlay support for the EXP-3902 WEAK KILL
  lean withdrawn — closest pair 2.32/2.26 = 1.0265 ≈ 1.02×, opposite
  outcomes (run-31 d31c KILL vs run-38b d38c MET). The D-39b packet
  records the withdrawal and does not cite the overlay as support.
- **53 (PS-R39-2/PS-R39-3):** uncapped prices 6973.6 s / 7154.6 s
  recompute from probe rates linear to 1200 iters; under the 163-exit
  prior the true uncapped prices are 2915.3 s / 2943.2 s. The 12.30
  s/iter failure threshold recomputes (3.03× the probe block rate). No
  gate affected; the caps are insurance, not necessity.
- **54 (PS-R39-11):** `restore_symlinks.sh` contains no 7z self-check
  (only the `for t in Singular 7z lean lake` link loop); the conda-path
  7z mitigation is correct and sufficient; no lane step calls 7z.
- **55 (PS-R39-5 evidence):** `RECORD_FIXES_run38.md` Ruling 2's
  parenthetical "(target block TRUE iters 148 < control 163)" cites the
  KILLED post-restart-1 launch's 148 as "target block"; the FILED
  target's block is 163. Non-load-bearing.
- **56 (PS-R39-9 quibble):** direction verified; exact value
  fit-dependent (late-window log-linear fits give 54.4–59.7, so
  "$\sim$55–60" is conservative and the filed 53.7 sits at the low edge).
  No threshold moves.
- **51 carried:** verified exactly — 0.975931745859169.
- No kill condition, band, cap, tolerance, or grade was loosened.

### Ruling 10 — Narrowings and incidents preserved (v-rec39 11j PASS)

No "stagnation" claim appears anywhere in the report, adjudication, or
packets (grep: zero hits). Both METs are presented as
returned-residual/floor readings only. The D-30c narrowing (returned
residual only) and D-31c narrowing (single-mode trajectory only) are
preserved; no E-lane exists this run, so no E-36b float-cast qualifier
issue arises. R39-F-1075 confirmed (fix at `d39b_ctrl.py:104`, no solve
ran, nothing lost). All queued loosenings ($H$ 1% gate removal, E-29a
probe, A-36a $B=10^5$ CF test, D-30b re-freeze, PS-R38-2 widening, two
run-16 amendments, pattern-seeker quick-check allowance) NOT executed.
STATE.md is CLOSED with the literal "NOT READY" and the next-run line.

## Fixes applied at merge (v-rec39 R1–R3)

### R1 — Two unaccounted nonzero coordinator exec exits (carried in this record; non-blocking)

The runtime record for the run-39 coordinator (agent
`4d4ba7ac-578e-4eb4-b2d7-673722004b8f`) lists three nonzero exec exits:
event 273720 exitCode 1, event 273810 exitCode 2, event 273914 exitCode
1. The filed tool log accounts for only one — the 00:49 UTC D-39 control
launch 1 staging-assert failure (R39-F-1075). The remaining exitCode 1
and exitCode 2 are identifiable from **no filed record**: v-rec39's grep
of the filed logs for `Traceback`/`AssertionError` across all lane,
coordinator, builder, and desk logs finds only the desk-probe run-1
parse errors (T3 below), and every other filed `rc=` / exit mention is
rc=0. The parent's own pre-v-rec grep found the same. The
adjudication's assertion "No other runtime failed items" therefore does
not stand as filed. Carried as **unaccounted-for** in the run-32 (exitCode
2), run-35 (process.poll unknown; exec exitCode 2), and run-38 (9 of 10
runtime items unaccounted by session id) pattern. Non-blocking to the
lane verdicts: no lane log, checker, or result shows any corresponding
failure, and every filed lane step is rc=0. **Run-40 rule carried into
the reframe brief:** the coordinator's failed-exec accounting must
enumerate every runtime failed item by session id **as the run executes**
— a nonzero exit that is not in the tool log at the time it occurs is
unrecoverable afterwards, because the runtime record names only exit
codes and event ids, never commands.

### R2 — Tool-log duplicate recount row; 27 data rows, not 26 (correction note appended; no original row edited)

`coord/tool_log.md` carries the 01:47 recount row twice — file lines 28
and 33 (data rows 21 and 26); the second copy lacks the `recount39.log`
sha `a8725bb1…`. The file therefore has **27 data rows**, not 26, and the
coordinator handoff's claim that the duplicate was removed is **false as
filed**. A dated correction note to this effect was appended to the end
of `coord/tool_log.md` by the parent at merge time (2026-12-09 ~02:0x
UTC); no original row was edited or removed. The duplicate is a
recording blemish only: the recount itself ran once (one
`recount39.log`, sha `a8725bb1…`, exit 0) and the recount result is
unaffected.

### R3 — Record correction 57: "block 127 iters" mislabel (wording only)

Adjudication R39-4 and close report §Boot identity call the D-39b
target block "127 iters". $127$ is `len(hist)`; TRUE iters is $125 =
127 - 2$. The gate arithmetic uses TRUE $125$ throughout (verified by
v-rec39: `price_gate.control_true_iters.block`, rates, projection, and
checker all use 125). Wording only, same class as correction 55
(non-load-bearing mislabel of a filed number). The run-39 lane files
are NOT edited; this correction lives in the merge record. **Run-40
rule carried into the reframe brief:** a block iteration count must be
stated as TRUE iters with the `len(hist)` figure alongside where both
appear, never as a bare "iters" that could be read as either.

## T-notes (v-rec39; recorded, no action required before merge)

- **T1:** Drain-timeout rows are appended out of chronological order
  after the 01:49 row (timestamps exact; ordering blemish only). Run-40
  rule: append tool-log rows in time order; late-arriving drain-timeout
  rows are inserted at their timestamp, not appended at the end.
- **T2:** The launch-1 assert traceback survives only as prose — the
  `d39b_ctrl.log` was overwritten by the relaunch under the same
  filename, so no separate log file holds the launch-1 failure output.
  Run-40 rule: a failed launch's log is preserved under a distinct
  filename (e.g. `.launch1.log`) before any relaunch overwrites it.
- **T3:** The desk probe run 1 failed (P4 parse `AssertionError`, P5
  SIGTERM rc=-15) and is filed only in `desk39_probe_driver.log`; the
  close record does not narrate it. Pre-freeze reframe work; the frozen
  desk result is run 2's (both probes rc=0); not a lane item.
- **T4:** Correction 56's recomputed 53.7 is fit-dependent
  (late-window log-linear fits to $F$ give 54.4–59.7); the correction's
  direction ("$\sim$55–60" is conservative) is verified and it is
  non-load-bearing.
- **T5:** Top-level result JSON `versions` carries only `python`;
  NumPy/SciPy versions live in `harness_result_freeze_fields` and the
  checker result JSONs. The freeze-field rule requires the key, which is
  present (same disclosed pattern as run-34 R1).
- **T6:** The frozen gate readings still carry the superseded
  uncapped-price narrative (6973.6 / 7154.6 s); correction 53 lives in
  the close record, by design (frozen artifacts are not rewritten).
- **T7:** The desk result JSON's `versions` stamp is system Python
  3.12.3 / NumPy 1.26.4 / SciPy 1.11.4 (desk driver ran under system
  Python); the lane solves ran under conda Python 3.11.16 / NumPy 2.4.6 /
  SciPy 1.17.1. No conflict — the desk is a prior, not a lane input.

## Re-verification after the fixes

`check_record.py` (canonical UM-1 copy,
`/home/hatch/workspace/custom-skills/um-1/scripts/check_record.py`) was
re-run by the parent on both packet directories before v-rec39 spawned:
rc=0 on `w-gd3/review_D-3901a` and rc=0 on `w-gd3/review_D-3902a`.
v-rec39 re-ran it independently: rc=0 on both. The R1/R2/R3 fixes add
no file to the run-39 lane tree except the appended correction note in
`coord/tool_log.md` (a dated note, no original row edited); no run-39
lane file was edited in place. No verdict changes; no lane re-run.

## Incidents carried

- D-39 control launch 1 (00:49 UTC) failed at the staging assert
  (R39-F-1075: the run-38 template's stale-seed assert was wrong for an
  unchanged-seed lane); fixed and relaunched at 00:50 UTC; control
  PASSED at 01:02 UTC. LOST: nothing — no solve ran, no result filed.
- No machine restart fell in run 39 (single boot `e5566294`, booted Dec
  9 00:14 UTC). No lane verdict depends on lost material. All
  computation local; nothing depended on lean-build-4.
- R39-F-1072 (block boot-sensitivity) carried: block-identity claims
  must be scoped to a single boot; PS-R39-5's boot-identity recording
  per invocation is the procedure that enforces it.

## Run-40 registrations

- **D-39 MET → the $c_{pre}$-dependence curve:** a $c_{pre} = 0.8$ cell
  (monotone move vs threshold effect) — and whether the moved floor is a
  convergence or a stall.
- **D-39b MET → the trajectory-shape mechanism, or a third fresh seed**
  (the seed-dependence curve is now 2 of 2 fresh seeds moving).
- **Standing:** PS-R27-12b CLOSED-unaffordable; PS-R18-4 blocked-by-closure;
  AM-PENDING-R23-1 QUEUED; the PS-R38-2 duplicate-rule widening is QUEUED
  as a loosening needing Brandon's word; A-36a $B=10^5$ test, E-29a probe,
  D-30b gate re-freeze, $H$ 1% gate removal still need Brandon's word.
  Lesson prefix R40-F-1076 / R40-S-601.
- **Process requirements carried into run 40:** freeze fields at first
  run into every harness-written file; a price-gate denominator is the
  solver's TRUE iteration count (exit message), never `len(hist)` on
  maxiter-exit; the decider derives TRUE iters via `true_iters()` with
  per-call attribution, asserted by the checker; freeze lane drivers at
  checker pass — any touch forces a checker re-run + note; the checker
  asserts gate-reading mtime < target-result mtime, write-once; the
  builder captures in-lane checker stdout to `d39*_chk.log` or drops the
  citation; every tool-log row carries an exact timestamp; **failed-exec
  accounting enumerates every runtime failed item by session id as the
  run executes (R1)**; **a failed launch's log is preserved under a
  distinct filename before any relaunch overwrites it (T2)**; **tool-log
  rows are appended in time order (T1)**; **a block iteration count is
  stated as TRUE iters with the `len(hist)` figure alongside (R3)**.
