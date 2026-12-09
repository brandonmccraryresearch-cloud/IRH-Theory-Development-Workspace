# Record fixes — IRH run 40 (merge record)

**Run:** 40, closed 2026-12-09 04:26 UTC. **Baseline:** IRH main `3c7262f`.
**Verifier:** v-rec40, CONDITIONAL GO (report
`swarm/run40/v-rec40/VREC40_REPORT.md`, sha256
`a6fd36e62aad4adbad13695eea75c12f55e5c762cda410ee735a03da8faadb2c`).
**Fixes R1–R3 applied by the parent agent at merge** (see below): R1
filed here as record correction 60; R2 filed here as record correction
61; R3 filed here as record correction 62. No verdict changes; no lane
re-run. **Recount:** 90/45/27/14/4 UNCHANGED (twenty-seventh straight
run unmoved). G-D3 and G-E5 stay open in the ledger. **Merge:** branch
`run40/record-end`, merged --no-ff to main (see merge commit message
for the hash).

## Lane verdicts (as filed and verified)

- **D-40 (EXP-4001, claim D-4001a): MET, C/F3/I1.** The (Mop, 0.8)
  cell, seed fixed 14041. j=0 setup PASS (eig diff 8.945108293056308e-10
  vs the 1e-9 ABSOLUTE bar — a thin 1.05e-10 margin, as in runs 38b/39;
  hist final 7.060801156680704e-11). Control PASS: mode 4 eig
  0.020330040844146566 (rel diff 2.01e-06), explicit residual
  7.348143737470059e-11, Gram 4.9960036108132044e-15, hist min
  7.286590587289444e-11; TRUE iters block 159 / $j=0$ 88 / $j=1$ 66.
  The block MAXITER-EXITED at 159 TRUE iters (exit warning "Exited at
  iteration 159" in `d40b_ctrl_solve.log:21`, "Use iteration 158
  instead", hist shape[0] 160) — unlike the run-39 blocks, which
  converged at 163/164; the price gate prices the block at the 400 cap
  as frozen, so the exit does not change the gate. Projection 4434.9 s
  ≤ 7200 s (recomputed exactly by v-rec40: 4434.9445792767165 s); wall
  837.7 s re-run (960.3 s first run), peak 2421.2 MB. Target: $r_1$ =
  7.348143737470059e-11 ($F$ = 2.199920e-07, $r_1/F$ = 0.0003, far below
  the 1.1e-07 band) — the floor MOVES at 0.8 as well as 0.6; the turn-on
  sits between 0.8 and 1.0 (correction 58a — narrowed, NOT a
  monotone-effect claim). Both singles CONVERGED at maxiter 1200 (TRUE
  iters $j=0$ 88 / $j=1$ 66, best_iter None); wall 844.1 s, peak
  2421.2 MB. First-run vs re-run $r_1$ identical to full precision.
  Target assembly eigvals identical to the control's to full precision.
  Checker 58/58 PASS twice (in-lane conda + system-Python
  re-execution). Packet filled (confirmed, F3), `check_record.py` rc=0.
- **D-40b (EXP-4002, claim D-4002a): MET, C/F3/I1.** Third fresh seed
  14071, $c_{pre}$ = 1.0. j=0 setup PASS (eig diff 8.945089053759796e-10,
  margin 1.05e-10; hist final 8.909409844511565e-11). Control PASS: mode
  4 eig 0.02033004084414686 (rel diff 2.01e-06), explicit residual
  7.296679413814828e-11, Gram 7.549516567451064e-15, hist min
  7.255999115442849e-11; TRUE iters block 94 / $j=0$ 77 / $j=1$ 65, all
  CONVERGED (hist shapes 96/79/67, TRUE = shape − 2); projection
  4528.5 s ≤ 7200 s (recomputed exactly: 4528.505054944537 s); wall
  618.7 s re-run (749.3 s first run), peak 2421.4 MB. Target: $r_1$ =
  7.296679413814828e-11 ($F$ = 2.199920e-07, $r_1/F$ = 0.0003) — the
  floor MOVES on 3 of 3 fresh seeds. The PS-R38-5 three-stream confound
  is in the verdict reason. Mechanism table sixth point (MET +
  converged) consistent 6/6, no grade. Both singles CONVERGED at
  maxiter 1200 (TRUE iters $j=0$ 77 / $j=1$ 65, best_iter None); wall
  636.7 s, peak 2421.5 MB. First-run vs re-run $r_1$ identical to full
  precision. Checker 58/58 PASS twice (in-lane conda + system-Python
  re-execution). Packet filled (confirmed, F3), `check_record.py` rc=0.

## Rulings

### Ruling 1 — D-40 MET stands (v-rec40 11a PASS)

v-rec40 re-derived $r_1$ = 7.348143737470059e-11 against the MET band
($r_1/F$ = 0.00033401867965517193), the control gate, and the price gate
(recomputed 4434.9445792767165 s ≤ 7200 s, TRUE denominators throughout).
Block maxiter-exit at 159 TRUE iters confirmed at the source
(`d40b_ctrl_solve.log:21`); hist shapes (160, 3) / (90,) / (68,) give
TRUE 159 / 88 / 66. The gate prices the block at the 400 cap as frozen.
The $c_{pre}$ lever is isolated (seed fixed 14041); the MET is a
returned-residual/floor reading only, with the turn-on localization
narrowing (correction 58a).

### Ruling 2 — D-40b MET stands (v-rec40 11b PASS)

v-rec40 re-derived $r_1$ = 7.296679413814828e-11 ($r_1/F$ =
0.00033167930714820664), the $j=1$ convergence (TRUE 65), and the price
gate (recomputed 4528.505054944537 s ≤ 7200 s). The gate was frozen in
`d40c_gate_reading.md` (mtime 04:12:09.647) before the target result
(04:22:46.444). The third fresh seed moves the floor; the D-31c/D-37
KILLs are seed-conditional, not retracted. The mechanism table sixth
point is present in the record as a desk analysis with NO grade — the
packet `decisionTrace` headline and adjudication R40-7 both state it
carries no grade.

### Ruling 3 — Recount 90/45/27/14/4 (v-rec40 11c PASS)

The frozen recount was re-run by v-rec40 (and independently by the
parent before v-rec40 spawned): output byte-identical to filed
`coord/recount40.log`; diff against `recount39.log` is exactly one line
— the header label (`# Recount: run40` vs `# Recount: run39`). Totals
`| All | 90 | 45 | 27 | 14 | 4 |` — 90 total / 45 open / 27 closed /
14 closed-scoped / 4 non-gap, UNCHANGED, twenty-seventh straight run
unmoved. G-D3 and G-E5 both read OPEN in the inventory (recount lines
72 and 86; both in the OPEN list at line 114); the inventory file was
not edited (repo clean). The ledger-vs-gap-closure distinction stands
(a lane MET that meets a gap's closure condition as frozen does not move
the recount until the inventory file is edited and the recount re-run).
The E-37 MET ledger update remains a separate parent action.

### Ruling 4 — Freeze fields (v-rec40 11d PASS)

Sweep of all `*.json` under `w-gd3/` (27 files): every result JSON
carries `freeze_sha256`, `freeze_utc`, `git_sha`, `versions`. The only
MISSes are exactly the run-37 R3 excluded classes: staged
`*_negctrl_input.json` (both lanes) and packet-schema `prov_*.json` /
`review.json` (both packets). Harness-written `hess_ctrl40b/` +
`hess_tgt40b/d26c_tol7_result.json` (both lanes, control and target)
carry all four fields at first run — no recurrence of the run-34/36
harness-written gap. Preserved first-run JSONs in
`coord/first_run_sys3123/` carry freeze fields. The driver-level JSONs
(`d40b/d40c_result.json`, `d40b/d40c_ctrl_result.json`) stamp python
3.12.3 — the system-Python driver signature of the R40-F-1077 incident,
as filed — with the EXP freeze sha/UTC and `git_sha` `3c7262f`. The
harness `d26c_tol7_result.json` files stamp python 3.11.16 / NumPy 2.4.6
/ SciPy 1.17.1 (the harness runs under conda) with `freeze_utc` 02:50 /
03:07 (d40b ctrl/tgt) and 03:20 / 03:30 (d40c ctrl/tgt) — the first-run
solve times.

### Ruling 5 — Tool log / THE RESTART (v-rec40 11e FAILS as filed on the "no restart" claim, resolved by R1/R3)

A restart fell at **~04:23:27 UTC, in the close phase** — the close
record's "no restart fell in run 40" claim is FALSE. Evidence, measured
by v-rec40 (not copied from prose): current boot
`bcef003f-2985-44fa-bb55-10e140e4544d` (two uptime readings agree on boot
≈ 04:23:27 UTC), NOT the run boot `bce79e95-e8b6-4313-b777-62c3a4cb5633`
(booted ~02:06 UTC); filesystem mtimes bracket it — pre-reboot
`d40c_chk.log` 04:22:53.031, `review_D-4001a/review.json` 04:22:57.741,
`review_D-4002a/review.json` 04:22:58.656, `coord/recount40.log`
04:23:22.960; post-reboot `adj/ADJUDICATION.md` 04:26:03.317,
`coord/STATE.md` 04:27:04.631, `RUN40_REPORT.md` 04:27:25.851,
`coord/tool_log.md` 04:27:28.156. The parent's 04:27:53 UTC check (new
boot, uptime 4 min) is consistent with the same boot time; the parent's
04:38:02 UTC check (boot `bcef003f…`, up 14 min) confirms no further
restart fell before the merge. All eight lane invocations ran in boot
`bce79e95` (gate uptimes 2663/4440/6064.94/7542.67 s; tool-log uptimes at
all eight launches 1694/2663/3687/4440/5220/6064/6915/7542 s) and ended
by 04:22:53, before the reboot — the PS-R39-5 re-run rule never
triggered: no restart fell between any control and its target. R40-4's
conclusion (no control re-run needed for boot reasons) still holds —
its premise sentence ("no restart fell in run 40") is false, but the
operative fact (all eight invocations in one boot, no split
control/target pair) is true. The outcome "nothing lost" is TRUE (all
artifacts present, shas match, packets re-verified rc=0 post-restart);
the stated reason ("no restart fell") is FALSE. The restart's one
material side effect outside the record was the wipe of
`/usr/local/bin/` symlinks, restored by the parent — with one defect,
see T5. The false claim appears in STATE.md, the close report (header +
"LOST: nothing lost" section), adjudication R40-4 and its failed-exec
section, and BOTH packets' `review.json` `decisionTrace` "lost" fields
("Nothing lost: no machine restart fell in run 40; no launch failed" /
"No restart fell during run 40 (single boot bce79e95 from Dec 9 ~02:06
UTC)") — the packets are frozen (`check_record.py` rc=0), so the packet
text cannot be edited; the correction lives in the merge record (R1).
Failed-exec accounting: the tool log shows 5 exit-1 rows (stage_decide_
chk40 runs 1–3 at 02:33:00 / 02:33:30 / 02:34:00; packet-fill run 1 at
03:32:39; recount no-args at 04:23:10) plus the close re-verification
run-1 rc=1 (wrong invocation, noted in the 04:27:00 row) — 6 rc=1 events
total, all accounted for in the tool log. The adjudication's failed-exec
section lists the first five (plus the reframe items) but OMITS the
close re-verification run-1 rc=1 (R3). No `recorded_execution_results`
was delivered with the coordinator's completion handoff (unlike run 39),
nor with v-rec40's task handoff — failed-exec completeness rests on the
tool log + adjudication, not on runtime records (T4). "No
output_drain_timeout occurred in any coordinator launch this run":
supported by the tool log for coordinator launches (no drain-timeout row
among coordinator rows; all eight drivers completed with launcher shells
intact, rc=0). The one drain timeout in the run — reframe
`proc_6326aa03afe1`, desk-driver launcher shell exited while the
detached driver kept running, exit 0 — is disclosed in the adjudication's
failed-exec section as a reframe item, not a coordinator launch (T8).

### Ruling 6 — Checker capture (v-rec40 11f PASS, with disclosed preservation gap; R2)

58/58 verified twice per lane from the result JSON stamps (conda 3.11.16
/ NumPy 2.4.6 in-lane; system 3.12.3 / NumPy 1.26.4 re-execution) — the
run-37 R1 error does not recur. The in-lane checker logs `d40b_chk.log`
(mtime 04:01:42.332, after `d40b_result.json` 04:01:36.079) /
`d40c_chk.log` (04:22:53.031, after `d40c_result.json` 04:22:46.444)
exist in the lane dirs and are from the FINAL checker runs — the
v-rec38 R4 false citation does not recur. The v-rec38 R5 gate-mtime
check holds from filesystem mtimes (d40b gate 03:47:31.914 < result
04:01:36.079; d40c gate 04:12:09.647 < result 04:22:46.444). The sys
checker code is byte-identical to the in-lane checker except the output
filename (`diff` shows exactly one line differing: the `OUT = ...`
path, both lanes). `check_record.py` rc=0 on both packets on the
parent's re-run and on v-rec40's re-run. Packet-building re-executions
(negctrls, sys checkers) ARE disclosed with timing in each packet's
`decisionTrace` blemish and in the run notes. PRESERVATION GAP
(disclosed, verified, R40-6): the first-run checker logs/results
(`d40b_chk.log`, `d40c_chk.log`, `d40b_chk_result.json`,
`d40c_chk_result.json`) were overwritten in place by the re-run checkers
and are NOT in `coord/first_run_sys3123/` — v-rec40 confirmed by
listing: the preserved set holds the first-run ctrl/result JSONs, driver
+ solve logs, gate readings, hist `.npz` files, and both hess outdirs
only, no checker files. Their stdout (58/58 PASS, 03:07:48 / 03:30:53
UTC) survives only in the tool-log rows. The live chk logs are the conda
re-run logs, which is what the close record cites. The gap is disclosed
in the tool log (04:26:05 row), the adjudication (R40-6), and the close
report, and it does not affect the filed verdicts (the filed artifacts
are the re-run ones, checker-passed twice). Accepted as disclosed; no
re-run needed. The preservation COUNT in the same claim is wrong — see
R2 (correction 61).

### Ruling 7 — True-iters discipline holds; no sidecar (v-rec40 11h PASS)

Both deciders define `true_iters()` with per-call attribution by log
segment (`d40b_decide.py:80`, `d40c_decide.py:82`), and both checkers
assert the helper's per-call attribution (`d40b_chk.py:81` defines
`true_iters_interval`, parsing `Exited at iteration N` within the
segment between anchors and otherwise returning `len(hist) − 2`; the
checker asserts re-derived TRUE iters equal filed for the control and
for the target singles). Both checkers pass 58/58, so the assertions
held — including the D-40 block's exit-message denominator (159, not
the sliced 160). Lane drivers frozen at checker pass (every lane `.py`
mtime 02:26–02:34, predating checker passes 04:01:40 / 04:22:45); the
only `.py` files with later mtimes are the `chk_sys.py` packet-building
copies (04:22:56/04:22:57), which are not lane drivers. No driver
postdates its checker pass; no sidecar true-iters correction file was
needed (none exists; the deciders were fixed pre-run, per the checker
comments citing R38-F-1069/1070). The FREEZE tool-log row is
timestamped 04:24:00, i.e. post-reboot (see Ruling 5) — the freeze is a
record action; its substance (drivers unmodified since checker pass) is
verified from the mtimes and is unaffected by the reboot.

### Ruling 8 — PS-R40-1..12 (v-rec40 11i PASS)

PROPOSITIONS.md sha verified (`060b6df3…`). 12 propositions, disposition
table filled: 12 register / 0 park / 0 kill; 0 BLOCKING, 2
BLOCKING-adjacent (PS-R40-2, PS-R40-6), 10 non-blocking. PS-R40-2
actioned as correction 58a before the close; PS-R40-6 as correction 58b;
PS-R40-8 → 58c and PS-R40-11 → 58d (all verified in Ruling 9). The other
10 are registered as filed, spot-checked: PS-R40-1 — desk projections
recompute exactly (P6 3206.8160633246107 / 5118.816063324611; P7
3822.427339951197 / 5734.427339951197; minimum headroom $7200 - 5734.43
= 1465.57$ s); PS-R40-3 — the same-$Y_{prev}$ fresh-$j=1$-only desk
probe is registered as a run-41 item (adjudication R40-10, close
report), costed ~36.8 s from `probes.p7.j1.wall_s`; PS-R40-4 —
mechanism table sixth point read as specified, no grade (see Ruling 2);
PS-R40-5 — band total and disjoint, thin setup margin as the expected
NOTDONE path; PS-R40-7 — stage assert verified directly
(`stage_d40c.py:124` asserts `c.count("14061") == 2`; counted 2 in
`d40c_ctrl.py`, 2 for `14041`; staged target sha `77389e23…` matches the
frozen list); PS-R40-9 — boot identity carried (the proposition predates
the close-phase restart, which its "no split pair" conclusion
survives); PS-R40-10 — no loosening (see Ruling 9); PS-R40-12 —
HERE-absolute outdirs (confirmed in the staged scripts' `OUTDIR`
construction).

### Ruling 9 — Desk discipline; corrections 58–59 verified (v-rec40 11g PASS)

- **58a (turn-on narrowing, PS-R40-2):** verified. The D-40 decider's
  reason (from `d40b_result.json`) uses the narrowed wording — "the move
  is present at 0.8 and 0.6, and the turn-on sits between 0.8 and 1.0" —
  and `grep -i monotone` over all four result JSONs returns no match.
  The frozen EXP-4001 line 23 still carries the original "monotone
  $c_{pre}$ effect" sentence; it is correctly NOT edited (frozen input),
  and the narrowing lives in the verdict reason + correction 58a in the
  adjudication and close report. The 0.9 / 0.7 cells are the filed next
  attacks.
- **58b (`touch -d` disclosure, PS-R40-6):** verified from the
  filesystem. `stat`: agenda `2026-12-09 02:27:30.000000000`, EXP-4001
  `2026-12-09 02:26:30.000000000` (exactly zero nanoseconds on both),
  EXP-4002 `2026-12-09 02:25:47.368481783` (natural). Content freeze
  survives via sha256 (agenda and EXP-4001 shas verified at the top of
  the v-rec40 report). The files were NOT re-touched. Disclosure is
  filed in the adjudication (R40-3) and the close report.
- **58c (rounding slips, PS-R40-8):** verified numerically from the
  filed desk JSON. $0.00023205539144284914 / 0.00022647022330685263 =
  1.0246618211191012 \approx 1.0247$ (not 1.0265 — the filed value
  divides rounded prose $2.32/2.26$). $1 / 0.17357010923300392 =
  5.761360665260517 \approx 5.7614$ (not $5.74\times$; the source ratio is
  `probes.p6.j1_over_run39p4_at_iter30` in `desk40_probe_result.json`).
  Both are rounding-level only; correction 52's conclusion stands; no
  threshold moves.
- **58d (assembly-inclusive block rate, PS-R40-11):** verified. Desk
  pricing: P6 `block_wall_s` 167.69686179161073 (≈ 167.70), P7
  213.86770753860475 (≈ 213.87); the residual formula recomputes exactly
  — P6 $(254.2548 - 34.9 - 36.8 - 14.8579)/30 = 5.5899$ s/iter, P7
  $(300.4256 - 34.9 - 36.8 - 14.8579)/30 = 7.1289$ s/iter. The $1.99\times$
  is $7.1289/3.592$ (P7 block rate vs the d39b in-run prior). The
  disclosure is present in both gate readings' and both result JSONs'
  `block_wall_method`: "CONSERVATIVE: block-phase wall minus j0/j1
  walls; includes the assembly wall, so the block rate is overstated
  and the projection is an upper bound". Projections remain valid upper
  bounds.
- **59 (driver-binary incident, R40-F-1077):** the fix was a full conda
  re-run of all four drivers, not a packet patch; $r_1$ reproduced
  exactly on both lanes. See Ruling 10.
- No kill condition, band, cap, tolerance, or grade was loosened:
  EXP-4001/EXP-4002 vs EXP-3901/EXP-3902 — the frozen numbers are
  identical (MET iff $r_1 < 1.1\times10^{-7}$; KILL iff $r_1 \in
  [1.98\times10^{-7}, 2.42\times10^{-7}]$; gap → NOTDONE; control gate;
  tol $= 10^{-10}$; maxiter 400 control / 1200 target; block capped at
  400; cap 7200 s; grade caps C/F3/I1; priced-infeasible KILL carries no
  grade; timeout/OOM/restart NOTDONE). Only the lever values differ
  ($c_{pre}$ 0.6 → 0.8; seed 14061 → 14071) plus the interpretation
  sentences (PS-R40-2).

### Ruling 10 — Narrowings and incidents preserved (v-rec40 11j PASS)

- **Driver-binary incident (correction 59 / R40-F-1077):** the four lane
  drivers were first launched with bare `python3` (system Python 3.12.3
  in this boot) while the solves run under conda 3.11.16 — first packet
  fill failed `check_record.py` rc=1 on both packets (03:32:39); fixed
  by a full conda re-run of all four drivers (tool-log rows 03:33:26 /
  03:47:31 / 04:01:42 / 04:12:05, all under
  `/home/hatch/miniconda3/envs/jacobian-conjecture-2d/bin/python`); $r_1$
  reproduced exactly on both lanes; first-run artifacts preserved in
  `coord/first_run_sys3123/` (complete for the non-checker artifacts;
  count corrected in R2; checker gap disclosed in R40-6). First-run
  JSONs stamp python 3.12.3 (the incident signature); re-run JSONs stamp
  3.11.16.
- **Staging-script runs 1–3 rc=1 (R40-F-1078):** per-file assertion
  mismatches in `stage_decide_chk40.py`, fixed in the stage script, run
  4 rc=0. Recorded in the tool log, adjudication, and close report.
  (The reframe's `stage_d40c.py` run-1 rc=1 — assert miscounted "14061",
  corrected to 2, re-run rc=0 — is disclosed in the agenda line 111 and
  the adjudication's failed-exec section.)
- **Recount no-args rc=1 (04:23:10):** IndexError, no output written;
  the correct invocation rc=0. Recorded.
- **METs as returned-residual/floor readings only:** the close report
  states "the MET is a confirmed reading, not an extrapolation";
  EXP-4001/EXP-4002 state "This is NOT presented as a stagnation
  finding"; no stagnation claim appears in any verdict reason. No
  E-lane ran in run 40, so no E-36b float-cast qualifier issue arises.
  The D-30c narrowing (returned residual only) and D-31c narrowing
  (single-mode trajectory only) are preserved; the D-32c/D-33c/D-34c/
  D-35b/D-36b/D-37 control observations are not presented as stagnation
  findings.
- **Queued loosenings NOT executed:** $H$ 1% gate removal, E-29a probe
  execution, A-36a $B=10^5$ CF test, D-30b gate/threshold re-freeze,
  PS-R38-2 widening, the two run-16 rule-loosening amendments, and the
  pattern-seeker quick-check allowance all appear as queued/cut in the
  agenda §3, adjudication R40-10, and close report; no kept lane
  touches any of them. The only lanes executed are D-40, D-40b, and the
  desk probes.
- STATE.md is CLOSED with the literal "NOT READY" and the next-run line.

## Fixes applied at merge (v-rec40 R1–R3)

### R1 — Record correction 60: the false "no restart fell in run 40" claim

A restart fell at **~04:23:27 UTC on 2026-12-09, in the close phase**
(new boot `bcef003f-2985-44fa-bb55-10e140e4544d`, verified by v-rec40
from two uptime readings and by the parent at 04:27:53 UTC and 04:38:02
UTC). True statement to file: a restart fell at ~04:23:27 UTC in the
close phase, after the packet fill (04:22:58) and recount (04:23:22.960)
and before the freeze (04:24:00) and all final record writes; all eight
lane invocations ran in boot `bce79e95-e8b6-4313-b777-62c3a4cb5633`; no
control/target pair was split; no lane verdict is affected; nothing was
lost (artifacts present, shas match, packets re-verified rc=0
post-restart by the parent and by v-rec40). This corrects: STATE.md
("No machine restart fell in run 40"), the close report (header +
"LOST: nothing lost. No restart fell during run 40" line), adjudication
R40-4 and its failed-exec section ("no restart fell during run 40;
nothing is LOST"), and — by this merge-record note, NOT by editing the
frozen packets — both packets' `review.json` "lost" fields. The run-40
lane files are NOT edited. **Run-41 rule carried into the reframe
brief:** check `boot_id` + uptime AT CLOSE, not just at launch; restore
`/usr/local/bin/` symlinks after any restart before launching — and
verify each restored symlink executes via its `/usr/local/bin` path
(see T5: `/usr/local/bin/7z` is broken via the symlink — verified by
the parent at merge: `/usr/local/bin/7z` fails "can't cd to
/usr/local/bin/../libexec/7zip" and "exec: /7z: not found"; the direct
conda path works, 7-Zip 26.06; `restore_symlinks.sh` has no execute-check,
correction 54 confirms). The run-41 reframe files this rule as lesson
R40-F-1079 (next free number).

### R2 — Record correction 61: the preservation count "30 files + 4 outdirs" is wrong

`coord/first_run_sys3123/` holds **50 files** (26 top-level files + 24
files inside the 4 hess outdirs) in 4 outdirs — i.e. 26 files + 4 outdirs
= 30 top-level entries. The record's "30 files + 4 outdirs" (STATE.md,
close report, adjudication R40-3/R40-9, tool-log 03:33:00 row)
conflates entries with files. The preservation itself is complete for
the non-checker artifacts (all expected first-run files present); only
the count was wrong. Also recorded: the parent's own pre-v-rec
verification count ("26 files + 4 outdirs = 30 entries") made the same
error — it counted top-level entries only and missed the 24 files inside
the hess outdirs. Verified by the parent at merge: `find
coord/first_run_sys3123/ -type f | wc -l` = 50 (26 top-level, 24
nested). Corrected by this merge-record note; no run-40 file edited.

### R3 — Record correction 62: the close re-verification run-1 rc=1 omitted from the failed-exec list

The 04:27:00 tool-log row records a first close re-verification run
with a `review.json` path, rc=1 (wrong invocation — the checker takes
the packet directory), followed by run 2 with the directory, rc=0 on
both. It is in the tool log but missing from the adjudication's
failed-exec list. Added here in the merge record. Total rc=1 events in
run 40: 6 (stage_decide_chk40 runs 1–3; packet-fill run 1; recount
no-args; close re-verification run 1), all accounted for in the tool
log. No run-40 file edited.

## T-notes (v-rec40; recorded, no action required before merge)

- **T1:** Tool-log ordering blemish: the 02:34:41 D-40 control-launch
  row appears AFTER the 02:35:00 hand-edits row (19 s out of order;
  v-rec39 T1 repeat). Run-41 rule: append tool-log rows in time order.
- **T2:** Timestamp slop in the tool log: the recount run-2 row is
  stamped 04:23:30 vs `recount40.log` mtime 04:23:22.960 (7 s); the
  close re-verification row is stamped 04:27:00 vs STATE.md mtime
  04:27:04.631. File mtimes are authoritative; no content impact.
- **T3:** chk-sys wall figures differ by measurement point: packet note
  0.5 s / 0.2 s (outer exec wall) vs JSON `wall_s` 0.0697 s / 0.0145 s
  vs log line 0.1 s / 0.0 s. All < 1 s; the disclosure requirement is
  satisfied.
- **T4:** No runtime record delivered: no `recorded_execution_results`
  arrived with the coordinator's completion handoff (unlike run 39) nor
  with v-rec40's task handoff. Failed-exec completeness therefore rests
  on the tool log + adjudication, not on runtime records. Run-41 rule:
  the coordinator's completion handoff must carry its runtime record.
- **T5:** `/usr/local/bin/7z` is broken via the symlink: the conda 7z
  wrapper resolves `dirname($0)/../libexec/7zip` through the symlink to
  `/usr/local/libexec/7zip`, which does not exist. Direct conda path
  works (7-Zip 26.06, rc=0). All other restored symlinks execute
  (Singular 4.4.1, gcloud 593.0.0, gsutil 5.38, bq, lean 4.34.0, lake
  5.0.0, julia 1.11.7, msolve 0.9.5). `restore_symlinks.sh` has no
  execute-check (correction 54 confirms). No run-40 impact (no 7z use in
  the run); the verify-after-restore step is folded into R1's run-41
  rule.
- **T6:** First-run checker logs/results not preserved (disclosed gap,
  R40-6): stdout survives only in the tool log (58/58 PASS, 03:07:48 /
  03:30:53 UTC). Accepted as disclosed; the filed artifacts are the
  re-run ones. Run-41 rule: preserve a first run's checker log/result
  under a distinct filename before any re-run overwrites it — same rule
  as failed launch logs (v-rec39 T2).
- **T7:** Close report's "eig diff 8.945e-10 vs $-8.93\times10^{-10}$"
  is the ctrl scripts' own log format (`EIG1 = -8.93e-10` constant,
  `d40b_ctrl.py:56` / `d40c_ctrl.py:55`) — not an error.
- **T8:** Reframe drain timeout verified from a filed record:
  `proc_6326aa03afe1` (`output_drain_timeout`, exit 0) is disclosed in
  `RUN40_AGENDA_REFRAMED.md:111` and carried in the adjudication's
  failed-exec section. The scoped claim "no output_drain_timeout in any
  coordinator launch" stands on the tool log.

## Re-verification after the fixes

`check_record.py` (canonical UM-1 copy,
`/home/hatch/workspace/custom-skills/um-1/scripts/check_record.py`) was
re-run by the parent on both packet directories before v-rec40 spawned:
rc=0 on `w-gd3/review_D-4001a` and rc=0 on `w-gd3/review_D-4002a`.
v-rec40 re-ran it independently: rc=0 on both. The R1/R2/R3 fixes add
no file to the run-40 lane tree; no run-40 lane file was edited in place.
No verdict changes; no lane re-run. v-rec40's handoff carried two
`process.kill` results (SIGTERM) on its own exec sessions
(`proc_1e4172217bef`, `proc_5eb7b29d1f20`) — those are the verifier's own
session items, not run-40 coordinator items, and do not affect the
run-40 record.

## Incidents carried

- Driver-binary incident (correction 59 / R40-F-1077): bare `python3`
  resolved to system Python 3.12.3 in this boot while the solves run
  under conda 3.11.16; first packet fill failed `check_record.py` rc=1
  on both packets; fixed by a full conda re-run of all four drivers;
  $r_1$ reproduced exactly on both lanes.
- Close-phase restart ~04:23:27 UTC (correction 60): new boot
  `bcef003f-2985-44fa-bb55-10e140e4544d`; `/usr/local/bin/` symlinks
  wiped, restored by the parent; `/usr/local/bin/7z` broken via the
  symlink (T5) — conda-path 7z works, 26.06. No lane verdict affected;
  nothing lost.
- No machine restart fell during the run-40 lane phase (single boot
  `bce79e95`, booted Dec 9 ~02:06 UTC); the restart fell in the close
  phase only. No lane verdict depends on lost material. All computation
  local; nothing depended on lean-build-4.
- R38-F-1072 (block boot-sensitivity) carried: block-identity claims
  must be scoped to a single boot; PS-R39-5's boot-identity recording
  per invocation is the procedure that enforces it — and the run-40
  close shows the procedure must extend to the close phase itself
  (correction 60).

## Run-41 registrations

- **D-40 MET → the $c_{pre} = 0.9$ cell + in-run $j=1$ convergence flag
  vs the mechanism table** (turn-on sits between 0.8 and 1.0 — is the
  move monotone or a step?).
- **D-40b MET → the stall mechanism on the KILL seeds — or the
  $c_{pre}$ curve at 0.9.**
- **PS-R40-3 desk item:** same-$Y_{prev}$ fresh-$j=1$-only probe,
  ~36.8 s.
- **Standing:** PS-R27-12b CLOSED-unaffordable; PS-R18-4 blocked-by-closure;
  AM-PENDING-R23-1 QUEUED; the PS-R38-2 duplicate-rule widening is QUEUED
  as a loosening needing Brandon's word; A-36a $B=10^5$ test, E-29a probe,
  D-30b gate re-freeze, $H$ 1% gate removal still need Brandon's word.
  Lesson prefix R40-F-1079 / R40-S-602 (reframe consumes F-1079 first:
  the close-phase boot-check + symlink-verify rule, correction 60).
- **Process requirements carried into run 41:** freeze fields at first
  run into every harness-written file; a price-gate denominator is the
  solver's TRUE iteration count (exit message), never `len(hist)` on
  maxiter-exit; the decider derives TRUE iters via `true_iters()` with
  per-call attribution, asserted by the checker; freeze lane drivers at
  checker pass — any touch forces a checker re-run + note; the checker
  asserts gate-reading mtime < target-result mtime, write-once; the
  builder captures in-lane checker stdout to `d40*_chk.log` or drops the
  citation; every tool-log row carries an exact timestamp in time order;
  **failed-exec accounting enumerates every runtime failed item by
  session id as the run executes (v-rec39 R1)**; **a failed launch's log
  is preserved under a distinct filename before any relaunch overwrites
  it (v-rec39 T2)**; **a first run's checker log/result is preserved
  under a distinct filename before any re-run overwrites it (T6)**;
  **tool-log rows are appended in time order (T1)**; **a block iteration
  count is stated as TRUE iters with the `len(hist)` figure alongside
  (correction 57)**; **check `boot_id` + uptime AT CLOSE, not just at
  launch (correction 60)**; **restore `/usr/local/bin/` symlinks after
  any restart before launching, and verify each restored symlink
  executes via its `/usr/local/bin` path (correction 60 / T5)**;
  **launch lane drivers with the explicit conda Python path, never bare
  `python3` (R40-F-1077)**; **never normalize mtimes on frozen files
  (correction 58b — `touch -d` breaks the file-evidenced freeze-stamp
  claim)**; the coordinator's completion handoff must carry its runtime
  record (T4).
