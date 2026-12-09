# Record fixes — IRH run 41 (merge record)

**Run:** 41, lanes closed 2026-12-09 14:39:56 UTC. **Baseline:** IRH main `ca93dec`.
**Verifier:** v-rec41, CONDITIONAL GO (report `swarm/run41/v-rec41/VREC41_REPORT.md`, sha256 `6737f91218c0519cb0563fc7212ce4460894ad15e260a21b762e23c10a1b9dfa`). Required fixes R1–R4 applied by the coordinator before merge (wording/claim scope only). No verdict changes; no lane re-run.
**Recount:** 90/45/27/14/4 UNCHANGED (twenty-eighth straight run unmoved). G-D3 and G-E5 stay open in the ledger. **Merge:** branch `run41/record-end`, merged --no-ff to main.

## Lane verdicts (as filed and verified)

- **D-41 (EXP-4101, claim D-4101a, $(Mop, 0.9)$, seed 14041, fresh block): MET, C/F3/I1.** $j=0$ setup PASS (eig diff 8.945e-10 vs the 1e-9 ABSOLUTE bar — thin; hist final 6.77e-11). Control PASS: mode 4 eig 0.020330040844146875 (rel diff 2.01e-06), explicit residual 7.902e-11, Gram 5.11e-15, history minimum 7.83e-11; TRUE iters block 147 (maxiter-exit, "Exited at iteration 147", hist shape[0] 145) / $j=0$ 86 / $j=1$ 64 (both CONVERGED); rates 5.1878 / 1.3651 / 1.3906 s/iter; overhead 21.6 s; projection 5403.6 s ≤ 7200 s; solve wall 990.6 s, peak 2399.2 MB. Target (maxiter 1200): $r_1$ = 7.902384787096417e-11 ($F$ = 2.199920e-07, $r_1/F$ = 0.000359); both singles CONVERGED ($j=0$ 86, $j=1$ 64); wall 1000.5 s, peak 2419.8 MB; target $r_1$ equals the control's mode-4 residual to full precision. Checker 58/58 PASS twice (in-lane conda 3.11.16 / NumPy 2.4.6; system Python 3.12.3 / NumPy 1.26.4). Negative control ($F' = r_1$) flips MET → KILL. Packet `review_D-4101a` filled (confirmed, F3, [C]); `check_record.py` rc=0.
- **D-41b (EXP-4102, claim D-4102a, $(Mop, 1.0)$, seed 14041, fresh block, target maxiter 1600): MET, C/F3/I1.** $j=0$ setup PASS (eig diff 8.933e-10 — thin; hist final 9.95e-11). Control PASS: mode 4 eig 0.02033004084414684 (rel diff 2.01e-06), explicit residual 7.649e-11, Gram 8.22e-15, history minimum 7.63e-11; TRUE iters block 266 (maxiter-exit, "Exited at iteration 266") / $j=0$ 86 / $j=1$ 62 (both CONVERGED); rates 3.7511 / 1.1233 / 1.2226 s/iter; overhead 20.9 s; projection 5274.7 s ≤ 7200 s; solve wall 1191.1 s, peak 2421.1 MB. Target: $r_1$ = 7.648623168689291e-11 ($r_1/F$ = 0.000348); both singles CONVERGED ($j=0$ 86, $j=1$ 62); wall 1185.8 s, peak 2421.9 MB; target $r_1$ equals the control's to full precision. Checker 58/58 PASS twice (conda + system Python). Negative control flips MET → KILL. Packet `review_D-4102a` filled (confirmed, F3, [C]); `check_record.py` rc=0.
- **Tamper controls:** each packet copied to `/tmp`, the checker run's version set equal to the producer's (3.11.16) → `check_record.py` rc=1 on both ("certificate checker is not separate from the producing tool"); logs `coord/tamper41_D-4101a.log`, `coord/tamper41_D-4102a.log`.

## Rulings

### R41-1 — D-41 MET stands (C/F3/I1)

The frozen rule fires MET: $r_1 = 7.902\times10^{-11} < 1.1\times10^{-7}$. Control, price gate (frozen in `d41b_gate_reading.md` at 12:33:30 UTC, before the target result at 12:50:10), checker (58/58 twice), and negative control all pass. **Reading, as corrected pre-launch (PS-R41-1/PS-R41-6, record correction 68):** the floor is absent at $c_{pre}=0.9$ with a fresh block. No $c_{pre}$ turn-on is claimed: the only filed 1.0 points that floored resumed the stale run-31-era block, and the fresh 1.0 point (D-41b) is MET. The EXP-4101 frozen readings "turn-on between 0.9 and 1.0" / "between 0.8 and 0.9" are both void for interpretation; the band verdict is unaffected. Note (verifier R4): the frozen `d41b_result.json` reason string, quoted as the packet's headline reason, still opens with the pre-correction clause "the turn-on sits between 0.9 and 1.0 (seed fixed 14041, so the lever is c_pre alone)"; that leading clause is SUPERSEDED by the correction appended in the same string and by this ruling. The JSON is frozen and is not edited.

### R41-2 — D-41b MET stands (C/F3/I1); the move is attributed to block origin

The frozen rule fires MET: $r_1 = 7.649\times10^{-11}$. In-run $j=1$ TRUE iters = 62 < 1200, so under the pre-launch PS-R41-2 rule the move attributes to BLOCK ORIGIN, not maxiter: the 1600 budget was causally idle (the target finished in 1185.8 s against a 5274.7 s projection). This is the first fresh $(Mop, 1.0, 14041)$ point. The D-37 KILL at the same $(Mop, 1.0, 14041)$ cell is therefore **block-origin-conditional**. The EXP-4102 frozen readings ("MET ⇒ the D-37 stall was maxiter-conditional"; "KILL ⇒ true stall") are void for interpretation; the band verdict is unaffected.

### R41-3 — Three NOTDONE launches are not results

D-41 target launch 1 (restart ~09:55:20 UTC, boot 576adce5), D-41 control launch 2 (EDQUOT ~10:15:40 UTC, boot c4322108, checkpoint truncated at 144,138,240 bytes) and D-41b target launch 1 (restart ~13:58 UTC, boot 67b860cd) are NOTDONE. Their controls (D-41 launch 1 PASS; D-41b launch 1 PASS) are superseded under PS-R39-5. All partials are preserved by move, never resumed: `coord/restart1_576adce5/`, `coord/edquot2_c4322108/`, `coord/restart3_67b860cd/` (19 files). The `d41c_ctrl.done` sentinel from the dead boot was moved with them so the chain re-ran the control (R40-F-1081).

### R41-4 — Mechanism reading for G-D3: the floor $F$ tracks block provenance on every filed point (C/I1 interpretation; no gap moves)

With run 41, fresh-block points are 7/7 MET (d38c, d39b, d39c, d40b, d40c, d41b, d41c) across $c_{pre}\in\{0.6, 0.8, 0.9, 1.0\}$, and stale-resumed-block points are 3/3 at $F$ (d30c, d31c, d37b; D-37 resumed `hess_trunc32c`, D-30c and D-31c resumed their own run-era checkpoints — verifier A2). PS-R41-1's prediction (both run-41 lanes MET) held, 2 of 2. The fresh/stale split now covers the same $(Mop, 1.0, 14041)$ cell both ways (D-37 stale KILL vs D-41b fresh MET), which is the cleanest single-cell contrast on file. **What this does NOT establish:** that $F$ is a harness artifact. Provenance and the levers it co-varied with are separated only in one direction; the reverse swap (stale block at $c_{pre}=0.8$, PS-R41-11) has not run, and PS-R41-5's leakage term accounts for only $0.437F$. G-D3 stays OPEN; the closure wording is a parent ledger action, and the decisive test is registered for run 42.

### R41-5 — Cross-boot non-reproducibility (record correction 70)

The superseded boot-67b860cd D-41b control and the filed boot-50481963 control differ (block 221 vs 266; $j=1$ 400 maxiter-exit vs 62 converged; residual 4.187e-10 vs 7.649e-11), while the D-41 control reproduced across two boots. Cause UNVERIFIED. Within a boot, each target reproduces its control to full precision. Ruling: the filed verdicts stand (each pair is single-boot); the observation is recorded with no verdict weight and is registered as a run-42 diagnostic (determinism check across a forced re-exec). It bears on PS-R41-8 as a suggestion only: a gate-passing control with a NON-converged $j=1$ sat at 4.19e-10, inside the MET band ($<1.1\times10^{-7}$) and nowhere near $F$. On the 10 filed points both $j=1$ convergence and block provenance line up 10/10 with the verdict; the only counterexample to "non-converged ⇒ $r_1\approx F$" is this superseded control, which carries no verdict weight. So it is suggestive, not proof, that convergence is a symptom rather than the mechanism (verifier R3).

### R41-6 — Event 274788 accounted (record correction 67)

Read-only diagnostic exec at 04:50:15 UTC, exitCode 2, no file written, stdout = tail of the accounted desk-driver failure; rc-2 source UNVERIFIED (stderr not kept). Accounted; no verdict or artifact affected.

### R41-7 — Coordinator death, numbering collision, stale-leftover move (corrections 66, 68, 69)

The coordinator death (12:15Z, model error) lost nothing; the run resumed from files. The tool-log "correction 60" is re-filed as record correction 68. The launch-1/2 leftovers were moved to `coord/stale_pre_relaunch3/`, nothing deleted.

### R41-8 — Recount unchanged

90 total / 45 open / 27 closed / 14 closed-scoped / 4 non-gap. Neither lane moves the recount (per the agenda).

### R41-9 — Close-phase boot identity

Checked at close and stated in `RUN41_REPORT.md` (R40-F-1079).

## Pattern-seeker propositions — final dispositions

All 11 were registered at filing; the close confirms each disposition against the outcomes. No proposition is unanswered.

| ID | Filing verdict | Final disposition | Outcome-checked reason |
|---|---|---|---|
| PS-R41-1 | BLOCKING | **register** (prediction held 2/2) | Both fresh-block lanes MET as predicted; fresh 7/7 MET, stale 3/3 at $F$. Causal claim still needs the reverse swap (run-42 lead). |
| PS-R41-2 | BLOCKING | **register** (applied, fired) | Attribution rule applied pre-launch; D-41b $j=1$ TRUE 62 < 1200 → block origin; lane relabelled fresh $(Mop,1.0,14041)$. |
| PS-R41-3 | BLOCKING-adj. | **register** (record correction) | EXP-4102 §(a)'s "unfiled plateau" premise retracted; filed exit warnings show a flat plateau. No verdict depended on it. |
| PS-R41-4 | BLOCKING-adj. | **register** (re-freeze queued, run 42) | Both run-41 setups passed by ~1.1e-10 again (8.945e-10, 8.933e-10) — consistent with the rotation-artifact reading. Re-freeze of the $j=0$ reference queued as a frozen run-42 item; whether it tightens or loosens the window is decided at freeze, and a loosening needs Brandon's word. |
| PS-R41-5 | non-blocking | **register** (run-42 lead) | Leakage $0.437F$ stands; one-matvec $YY^Tr$ / $(I-YY^T)r$ split registered for run 42. |
| PS-R41-6 | BLOCKING-adj. | **register** (applied) | D-41 MET reason carries the corrected reading; no turn-on claimed. |
| PS-R41-7 | non-blocking | **register** (record correction) | P9 = same parity seed, fresh block, $j=1$ draw changed. |
| PS-R41-8 | non-blocking | **register** (strengthened) | Eighth/ninth points not counted as independent; provenance column added (R41-4). Correction 70's superseded control (non-converged at 4.19e-10, inside the MET band) suggests — does not show — that convergence is a symptom, not the mechanism; on the filed points convergence and provenance both line up 10/10. |
| PS-R41-9 | non-blocking | **register** (confirmed) | Projections were loose upper bounds: D-41 1000.5 s vs 5403.6 s; D-41b 1185.8 s vs 5274.7 s. |
| PS-R41-10 | non-blocking | **register** (ledger language, parent action) | "KILL seeds" → "stale-block runs"; "seed-dependence is the rule" → "fresh-block runs 7/7 MET". |
| PS-R41-11 | BLOCKING-adj. | **register** (run-42 leads) | Reverse swap (stale `hess_trunc32c` block, $c_{pre}=0.8$) + PS-R41-5 diagnostic are the run-42 lead lanes; G-D3 closure wording is the parent's, from R41-2/R41-4. |

Tally: 11 register, 0 park, 0 kill.

## Verifier disposition (v-rec41, CONDITIONAL GO)

Report: `swarm/run41/v-rec41/VREC41_REPORT.md`. Required fixes R1–R4 applied by the coordinator before merge: R1 (corrections file title 65–70), R2 ("inside the MET band", R41-5 and correction 70), R3 (claim scope: convergence vs provenance is suggestive, not proof; both line up 10/10 on filed points), R4 (the leading turn-on clause of the frozen `d41b_result.json` reason is superseded; JSON not edited). Advisories: A1 (`check_record.py` does not hash control-row manifests/inputs; verifier checked all 30 manifest lines by hand, 30/30 — tighten the checker, carried to run 42), A2 applied in R41-4, A3 (tool-log row gives uptime ≈90 s at 12:16:57; chain41.log's 128.58 s is authoritative — the append-only row is not edited), A4 (the "twenty-eighth straight run" count was verified only run 40 → 41 by the verifier; it follows the run-40 record's "twenty-seventh"), A5 (the D-41 control reproduced across three boots counting the partial EDQUOT launch). No verdict or grade changed.

## Record corrections 65–70

Filed by the resuming coordinator (session ac683fbf, spawned 2026-12-09 12:15:58 UTC = 06:15:58 CST). Corrections 58–64 are carried from the reframe (agenda §Record corrections carried).

## 65 — Restart + EDQUOT break: two NOTDONE launches before the filed D-41 run (VERIFIED from chain41.log, solve logs and preserved artifacts)

- **Launch 1, boot `576adce5`:** the D-41 control PASSED at 09:45:00 UTC (j1 TRUE 64; mode-4 eig 2.033004e-02; Gram 5.11e-15; block TRUE 147, maxiter-exit; projection 5098.4 s). A machine restart at ~09:55:20 UTC killed the D-41 target mid-solve. **Target launch 1 = NOTDONE** (restart), never a result. Control launch 1 is superseded under PS-R39-5 (a control is valid only in its target's boot). Artifacts preserved in `coord/restart1_576adce5/d41b/` (406 MB).
- **Launch 2, boot `c4322108`:** the chain relaunched at 09:56:55 UTC (`d41b ctrl START … uptime 96.07`). The control re-run died at ~10:15:40 UTC when a checkpoint rewrite hit EDQUOT; the `.tmp.npz` was truncated at 144,138,240 bytes and was never resumed. **Control launch 2 = NOTDONE** (EDQUOT, restart-equivalent per the agenda), never a result. Preserved in `coord/edquot2_c4322108/d41b/` (259 MB). D-41b (d41c) never started in launches 1–2.
- **Relaunch 3, boot `67b860cd-bec2-4241-9575-37f0b70c4d3e`:** after the parent freed ~29.5 GB (11:56Z) and a further machine restart (new boot, uptime ~82 s at ~12:15 UTC), the resuming coordinator restored the `/usr/local/bin` symlinks (`restore_symlinks.sh` rc 0), passed a 1 GiB write+fsync+rm test in `swarm/run41/w-gd3/`, and relaunched `coord/run_lanes41.sh` detached (`setsid nohup`) at 12:16:57 UTC. The filed D-41 invocations (control, target, checker) ran in this one boot. Explicit conda interpreter throughout (versions stamp 3.11.16 asserted by the chain after every driver).
- **Restart #3 (~13:58 UTC, boot `67b860cd` → `50481963-7b54-43a9-b0d6-08311394efa9`, uptime 69.2 s at 13:59:54 UTC):** killed the D-41b target mid-solve (last log line 13:36, $j=1$ single running). **D-41b target launch 1 = NOTDONE** (restart). Its control (PASS in boot 67b860cd: mode-4 resid 4.187e-10, $j=1$ TRUE 400 maxiter-exit, projection 6029.4 s) is superseded under PS-R39-5. All 19 D-41b launch outputs (including `d41c_ctrl.done`, which would otherwise have made the chain skip the control) were moved to `coord/restart3_67b860cd/d41c/`. D-41 was unaffected (all three steps `.done` in boot 67b860cd) and was not re-run. Relaunch 4 at 14:00:14 UTC (chain pid 1772), D-41b control + target in boot 50481963.

## 66 — Coordinator death (model error) and hold (VERIFIED from the coordination record)

The previous coordinator (2aa1c349) held the relaunch at 11:48:36 UTC for lack of write headroom and died at 2026-12-09 12:15Z on a model error, with no run-41 process alive. Nothing was lost by the death itself: no lane was running, no partial file was being written. The run resumed under a new coordinator session (ac683fbf) from the files alone (agenda re-hashed `e380f72c…5d239` ✔, chain log, tool log, preserved launch artifacts). The coordinator death is not a lane event and carries no grade.

## 67 — Event 274788: the unaccounted reframe exec exitCode-2 (RESOLVED, from muse db `agent.subagent_progress_tool_events`)

At 2026-12-09 04:50:15 UTC the reframe agent (`1ecae365-44cb-41ee-a3f0-b9d84841cd6a`) ran a read-only diagnostic exec: a `grep -n "c_pre"` against a run-40 `d40b` target-driver path, a `git_sha` grep and a tail of the desk-driver log. It returned exitCode 2 (`subprocess.nonzero_exit`). Its captured stdout ends with the correction-64 m_p9 `AssertionError` traceback and `DESK41_DRIVER rc=1` — i.e. the tail of the already-accounted desk-driver failure (`proc_17c016af8211`). The command wrote no file. Which sub-command returned 2 is **UNVERIFIED** (stderr was not preserved); the most likely source is grep's file-error status 2 on the path argument. Neighbouring events: 274785/274786 launched `proc_17c016af8211`; 274789/274790 edited `desk/stage_desk41.py`. Accounting: one more failed exec in the reframe phase, read-only, no artifact affected, no verdict affected.

## 68 — Numbering collision: the run-41 tool log's "correction 60" is not record correction 60

The tool-log row at 09:38:30 UTC labels the pre-launch verdict-reason re-attribution (PS-R41-1/2/6, reason strings only in `d41b_decide.py` / `d41c_decide.py`; new shas `1a37ead2…effd` / `f7d4f59c…1385`) as "correction 60". Record correction 60 is the run-40 close-phase restart (RECORD_FIXES_run40.md R1). The pre-launch re-attribution is re-filed here as **correction 68** (same content, no change to the files); the tool-log row is left as written (append-only) and this entry is the cross-reference. The decide `.py` files and filed result JSONs that quote "correction 60" refer to this correction 68.

## 69 — Stale pre-relaunch leftovers moved, not deleted

Before relaunch 3 the coordinator moved the launch-1/2 leftovers still sitting in `w-gd3/d41b/` (ctrl log, `d41b_ctrl_result.json`, `d41b_ctrl_solve.log`, `decide.launch1.log`, `d41b_gate_reading.md`, three hist npz, `target_solve.launch1.log`) to `coord/stale_pre_relaunch3/d41b/`, so no launch-1/2 file could be read as a relaunch-3 output. No `.done` sentinel existed. Nothing was deleted.

## 70 — Cross-boot non-reproducibility of the fresh-block D-41b control (OBSERVED, cause UNVERIFIED)

The same `d41c_ctrl.py` (same seeds, fresh outdir, explicit conda Python, threads 1) gave different results in two boots: boot `67b860cd` — block TRUE 221 (maxiter-exit), $j=1$ TRUE 400 (maxiter-exit, NOT converged), mode-4 residual 4.187e-10, Gram 6.88e-15; boot `50481963` — block TRUE 266 (maxiter-exit), $j=1$ TRUE 62 (converged), mode-4 residual 7.649e-11, Gram 8.22e-15. Both PASS the control gate. The D-41 control, by contrast, reproduced across boots `576adce5` and `67b860cd` (block 147, $j=1$ 64, Gram 5.11e-15). Within a boot the target reproduces its control exactly (both filed lanes). Cause UNVERIFIED (candidate: host CPU / BLAS kernel dispatch changes across a restart; current host reports AMD EPYC 9D64). Consequences: (i) the record's "bit-identical within boot" (R38-F-1072) must not be read as "reproducible across boots"; (ii) PS-R39-5 is load-bearing, not ceremonial; (iii) the boot-67b860cd control is a superseded, gate-passing control observation of a non-converged $j=1$ at 4.19e-10 — inside the MET band ($<1.1\times10^{-7}$) — which bears on PS-R41-8 (see the adjudication) but carries no verdict weight.
