# Record corrections 78+ (run 43)

Append-only. Numbers continue from run 42's 71–77 (`run42/coord/RECORD_CORRECTIONS_71plus.md`).

## 78: agenda leakage notation (stated at freeze)

The run-43 agenda wrote the leakage as $\lambda_4\|Y^Tx\|$. For the returned $x$, which is constrained $\perp Y$, that quantity is about 0. The intended quantity is the in-span norm of the residual, $\|Y Y^T r\|$, numerically $\lambda_4\|Y^Tx_4^{f}\|\approx9.61\times10^{-8}$ for the fresh mode-4 vector. EXP-4301 states the correction at freeze, and $L_{ref}=9.609960930591434\times10^{-8}$ is diagnostic only. No verdict depends on the agenda's wording.

## 79: run-41 packets were missing 3 archived output files each (repaired 2026-12-09 ~17:45 UTC)

The run-43-tightened `check_record.py` (fails on a manifest line whose file is missing) failed both run-41 packets:

- `review_D-4101a`: `d41b_ctrl_result.json`, `d41b_negctrl_result.json`, `d41b_chk_sys_result.json` listed in the control, negctrl and checker output manifests but never copied into the bundle.
- `review_D-4102a`: `d41c_ctrl_result.json`, `d41c_negctrl_result.json`, `d41c_chk_sys_result.json`, likewise.

All six files still exist in the run-41 lane directories, and each one's sha256 equals its manifest line exactly (checked by `sha256sum` against the manifests):

| file | sha256 |
|---|---|
| d41b_ctrl_result.json | `2d6a76ee…e2e7` |
| d41b_negctrl_result.json | `e96fa071…8a77` |
| d41b_chk_sys_result.json | `387c6d7d…36db` |
| d41c_ctrl_result.json | `dc1f9fcb…db0d` |
| d41c_negctrl_result.json | `91cf24b8…b5e7` |
| d41c_chk_sys_result.json | `2d1b3cbb…1ab1` |

Repair (additive only, no file edited): each file was copied into its review directory (`cp --no-preserve=ownership`, only if absent). After the copy, `check_record.py` gives rc=0 on both packets under conda 3.11.16 and system 3.12.3. No verdict, grade or manifest changed. Both run-42 packets pass the same checker unchanged under both Pythons.

## 80: D-43b driver staged after the EXP-4302 freeze (disclosure)

The D-43b driver files (`w-gd3/d43b/d43b_target.py`, `d43b_lib.py`, `d43b_ctrl.py`, `d43b_decide.py`) were written by the closing coordinator at about 16:30–16:38 UTC, after the 16:25 UTC freeze but before any run-43 result existed (the first result, D-43c, landed 16:33:55 UTC; the D-43b files implement EXP-4302 (b) and contain no result-dependent value). `d43b_target.py` sha `3bc87587…6cfb` is recorded in `d43b_target.sha`. The frozen EXP text was not changed.

## 81: D-43b control carries an early G-repair gate (disclosure)

`d43b_ctrl.py` adds the G-repair condition (re-converged si-0 residuals $<10^{-9}$) to the control pass condition. The frozen EXP-4302 applies G-repair to the run; the si-0 block re-solve is identical in control and target, so failing it at the control stops a target that would be NOTDONE anyway. This is a tightening (it can only prevent a launch), not a loosening.

## 82: D-43c eigenvalue difference is below the pattern-seeker's predicted range

Not a record error; recorded so the disposition is traceable. D-43c filed max $|\Delta\lambda|=6.314\times10^{-16}$, below the PS-R43-5 range $[10^{-15},10^{-11}]$. Checkers under both Pythons reproduce $6.314393452555578\times10^{-16}$ exactly.

## 83: runtime restart killed the D-43 c08 target (NOTDONE, re-run)

Boot `fbbece77-2dcd-4a2e-9c6d-8c85db739540` ended between 17:38:30 UTC (d43_decide_c08 START; j0 single finished 410 iters, checkpoint 1 of 3 singles written) and 18:14 UTC; new boot `1ab9e37b-b2fc-4877-af58-f7b7c9def8cc` (uptime 66 s at 18:15:23 UTC). The c08 target was killed mid-solve: NOTDONE, never a result. The waiter `wait_then_43b.sh` died with the boot (D-43b had not started).

Resume (18:15:59 UTC, `coord/run_lanes43_resume.sh`): d43c and the c10 cell completed in boot fbbece77 with checkers, negative controls and packets, so they are kept and NOT re-run (their results are final records, not step sentinels for a still-running chain). The c08 partial target outputs and the c08 control (PS-R39-5: the control must share the target's boot) were moved to `coord/restart_fbbece77-2dcd-4a2e-9c6d-8c85db739540/`, never deleted, and the c08 cell re-runs from its control. Pre-relaunch: 1 GiB write+fsync test passed, 69 GB free, heavy lock free (R40-F-1082). The resume script execs `run_lanes43b.sh` after its CHAIN DONE line. The c08 control is a fresh run; no c08 value from the dead boot is used.

## 84: second restart killed the D-43 c08 target again (NOTDONE, re-run)

Boot `1ab9e37b-b2fc-4877-af58-f7b7c9def8cc` ended after 18:32:30 UTC (c08 control PASS in that boot at 18:32:27, gate 2892.1 s PASS, target started); new boot `cde44835-be32-4aa6-b3cc-c0906697bf7f` (uptime 54 s at 18:53:14 UTC). The c08 target is NOTDONE again. `run_lanes43_resume.sh` was generalised to take the dead boot from the c08 control's `.done` marker, and relaunched after a 1 GiB write test, 69 GB free and a free heavy lock. Dead-boot outputs go to `coord/restart_1ab9e37b-…/`. d43c and c10 are unaffected.

## 80 (amended after v-rec43 R4): file times

The D-43b driver files' mtimes are 16:28:36–16:29:44 UTC (`d43b_target.py`, `gd3c_common.py` 16:28:36; `d43b_ctrl.py` 16:29:13; `d43b_decide.py` 16:29:29; `d43b_lib.py` 16:29:44), all before the first run-43 result (16:33:55 UTC). The "16:30–16:38 UTC" range stated above was the coordinator's work window, not the file times.

## 85: ruling adj-r43-3 quoted the dead-boot c08 price gate (v-rec43 R1)

The ruling first gave the c08 gate as 2892.1 s; that is the boot-1ab9e37b quarantined attempt. The final gate (boot cde44835, 19:06:59 UTC) is 2355.3 s, PASS. The decider read the correct file; only the ruling text was wrong; fixed in ADJUDICATION.md.

## 86: D-43b gate readings say "stale block resumed / No block term" (v-rec43 R2)

`d43b_gate_reading_c10.md` / `_c08.md` inherit wording from the D-43 template. D-43b re-solves the si-0 block (42 / 45 iterations, ~150–167 s). The overhead term in the gate (171.9 s for c10) includes the repair time measured in the control, and v-rec43's worst case (~3,900 s) is still under the 7,200 s cap, so both gates pass on the correct reading. The files are left as filed (append-only record); this correction supersedes their wording.

## 87: checkers not in the FREEZE table (v-rec43 R5)

`w-gd3/chk43.py` (mtime 16:30:19 UTC) and `w-gd3/d43c/d43c_chk.py` (16:30:46 UTC) were written by the closing coordinator after the 16:25 freeze and before any verdict (D-43c verdict 16:33:55 UTC; the Haswell arm alone had finished at 16:30:36, and no arm output was read before the checker was written). Their bars are exactly the EXP-frozen bars. `chk43.py` shares the harness FFT route (hence exact conda agreement); v-rec43's own full-complex-FFT recompute supplies the independent route (max diff $7.3\times10^{-14}$).

## 88: v-rec43 non-blocking findings carried to run 44

`check_record.py` accepts a control row with exitCode 1 (tightening queued); the D-43b j0 control gate passed by $1.07\times10^{-10}$ against a stale-block reference value and must be re-anchored for repaired-block runs.

## 89: AM-R42-C72 accepted — interim D-4202a checker rule lapses

Brandon ACCEPTED run-42 correction 72 (AM-R42-C72) on 2026-12-09 at 14:19 CST (recorded in `~/workspace/research/vertex-ai-run/AMENDMENTS_PENDING_BRANDON.md`). The interim rule ("until Brandon decides, D-4202a's checker row is treated as v1 FAIL") lapses and is NOT carried forward as active. `d42c_chk.py` v2 (fresh-pair agreement bar = the frozen EXP-4202 (d)1 control tolerance, $10^{-3}$ relative; stale decisive pair kept at $10^{-6}$) stands as D-4202a's checker. D-4202a's verdict is unchanged: NOTDONE (mixed split); no grade moves. Earlier run-43 text that called the item pending (RUN43_REPORT.md "Needs Brandon", run-44 agenda queue) has been updated.
