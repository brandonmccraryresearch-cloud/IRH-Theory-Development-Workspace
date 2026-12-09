# VREC43 — independent verifier report, IRH run 43

**Verifier:** v-rec43 (subagent 0ce202ce). I built none of run 43. I edited nothing outside `swarm/run43/v-rec43/`, and I ran no LOBPCG solve.
**Boot:** every check ran in boot `cde44835-be32-4aa6-b3cc-c0906697bf7f`, uptime 1:19 at the start (20:11 UTC) and 1:25 at the end (20:17 UTC), with no restart during my work.
**Interpreters:**
- conda `/home/hatch/miniconda3/envs/jacobian-conjecture-2d/bin/python`: Python 3.11.16, NumPy 2.4.6.
- system `/usr/bin/python3`: Python 3.12.3, NumPy 1.26.4.

Numerical scripts ran under `flock ~/workspace/.locks/heavy.lock`, `ulimit -v 4194304`, and `OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=1`.

## Verdict: **CONDITIONAL GO**

All four lane verdicts reproduce: D-43c MET, D-43 c10 MET, D-43 c08 MET, D-43b c10 MET and D-43b c08 MET. My own operator code recomputed the numbers under both builds, well inside the frozen $10^{-12}$ bar. All grades are C/F3/I1. The record checker passes on all seven packets, and the recount is unchanged.

The fixes are text-only, in the adjudication and the correction log. No verdict, grade or number depends on them. Make them before the merge.

- **R1.** `adj/ADJUDICATION.md` adj-r43-3 says "gate 2892.1 s PASS". That is the **quarantined** gate from the dead boot `1ab9e37b`: `coord/restart_1ab9e37b-…/d43__d43_gate_reading_c08.md` reads 2892.1 s. The final c08 gate, `w-gd3/d43/d43_gate_reading_c08.md` in boot cde44835, reads **2355.3 s**, and `d43_result_c08.json` has `price_gate.projection_s` = 2355.255403423309. Replace 2892.1 s with 2355.3 s. The decider used the correct file; only the ruling text quotes the quarantined value.
- **R2.** Both D-43b gate readings (`d43b_gate_reading_c10.md`, `_c08.md`) say "stale block resumed" and "No block term: the si-0 block is RESUMED from the copied stale checkpoint". That is false for D-43b: the si-0 block is re-solved (42 and 45 iterations, about 150–167 s).
  - The projection is still adequate. Its overhead term (171.9 s and 182.6 s) contains the measured repair time, and the target's repair is identical to the control's (same block maxiter 400, same $Y$ sha logged).
  - A worst-case target with a 400-iteration block at 3.75 s/it, plus 2400 single iterations at about 1 s/it, is still about $3.9\times10^{3}$ s, under 7200 s. So no gate outcome changes.
  - Add a record correction stating the template-text error and this bound.
- **R3.** The mechanism finding in `adj/ADJUDICATION.md` overstates in two places.
  - (a) It writes $F^2=L^2+(G\,L)^2$ as established. But the linear-response law $o=G(c_{pre})L$ was **not exercised**: D-43b ran with $P_YMP_Y$, and the same file parks PS-R43-8 as untested.
  - (b) Its header says "D/I1, not a grade on any gap", while the body says "discharges the G-D3 provenance caveat only as a C/I1 local finding". Pick one label.
  - Suggested wording: what D-43 MET supports at C/F3/I1 is that, with $T=P_YMP_Y$, the out-of-span excess falls to $\le2\times10^{-11}$ and $r_1=n_{in}$, at both $c_{pre}$. What D-43b MET supports at C/F3/I1 is that a repaired si-0 block gives $r_1\approx7\times10^{-11}$. The $G$-law form stays grade D. "Nothing here is a property of $H$" is a reading for this field, harness and $N=48$ only.
- **R4.** Correction 80 says the D-43b drivers were written "about 16:30–16:38 UTC". The file mtimes are 16:28:36–16:29:44 UTC (`d43b_target.py` 16:28:36, `d43b_ctrl.py` 16:29:13, `d43b_decide.py` 16:29:29, `d43b_lib.py` 16:29:44, `d43b_target.sha` 16:29:04). As written, "16:38" would fall **after** the first result (D-43c, 16:33:55 UTC), which contradicts the correction's own claim. Correct the time range to the mtimes. The claim itself holds.
- **R5.** Disclose that the lane checkers `w-gd3/chk43.py` (16:30:19 UTC) and `w-gd3/d43c/d43c_chk.py` (16:30:46 UTC) are not in the FREEZE table. Both were written after the 16:25 freeze and before the first result. Their bars match the frozen EXPs: `bar_abs` $10^{-12}$ in chk43.py, and exact sha plus $10^{-15}$ in d43c_chk.py.

Non-blocking observations O1–O6 are listed at the end.

## Checks

| # | Check | Result | Tool / version / exit |
|---|---|---|---|
| 1a | Frozen shas | **PASS** | `sha256sum` (coreutils), rc 0 |
| 1b | PROPOSITIONS before freeze and before first result | **PASS** (5 s stamp note) | `stat` |
| 1c | EXPs unchanged and read-only | **PASS** | `sha256sum`, `ls -la` |
| 2 | Frozen partitions re-applied | **PASS**, same region ×5 | `/usr/bin/python3` 3.12.3, rc 0 (`partition_reapply.txt`) |
| 3 | Independent split recompute | **PASS**, max $\lvert\Delta\rvert=7.28\times10^{-14}$ vs bar $10^{-12}$ | own code `vrec43_split.py`, both Pythons, 8/8 rc 0 |
| 3b | D-43c independent re-read | **PASS** | own code `vrec43_d43c.py`, both Pythons, rc 0 |
| 4 | Same-boot rule, gate-before-target, wiring counts | **PASS** | log, JSON and mtime reads |
| 5 | No quarantined input in any final verdict | **PASS** (but see R1 for text) | manifest scan, `grep` |
| 6 | `check_record.py` on 7 packets, both Pythons | **PASS**, 14/14 rc 0 | sha `630b1d0b…5c4` |
| 6b | Own tamper controls | **PASS** for T1–T3; **gap** for T4 (O5) | both Pythons |
| 7 | Recount | **PASS**, 90/45/27/14/4 | conda 3.11.16, rc 0 |
| 8 | Pattern-seeker dispositions vs numbers | **PASS** with text nits (O6) | manual plus numpy reads |
| 9 | Grades, overstatement, post-hoc bars | Grades **PASS** (all C/F3/I1); overstatement **FAIL → R3**; no post-hoc bar change found | `review.json` reads |

### 1. Frozen inputs
- **Frozen files:** every sha256 equals the expected value.
  - EXP-4301 `57c62bef…52b1`, EXP-4302 `b88537c9…e8ed`, EXP-4303 `3bc196f8…8048`.
  - PROPOSITIONS `a6b74ab9…b853`.
  - Stale source checkpoint `ae181f7a…c664` and field `52de9fa8…357f`.
  - The 9 driver files listed in FREEZE.md and `check_record.py` `630b1d0b…5c4`.
- **EXP files:** all are `-r--r-----`. Their mtimes are 16:24:45 (4302), 16:25:03 (4303) and 16:25:37 (4301), and FREEZE.md was written at 16:25:45.
- **PROPOSITIONS:** mtime 16:24:45.10 UTC, against the stated filing stamp of 16:24:40. That is 5 s later, but before the freeze and before the first result at 16:33:55 (`chain43.log`). The re-stamp at its foot records no result-like files.
- **D-43b drivers:** not frozen (disclosed, correction 80). Their mtimes of 16:28–16:29 are before the first result. A diff against `d43_target.py` shows only the repair block, the `D43B_PROJ` switch at `set_proj`, and labels; no result-dependent value is hardcoded. The sha in `d43b_target.sha` (`3bc87587…6cfb`) matches the file.

### 2. Partition re-applied (my own code, first match, guards and boundary bands $B=3\times10^{-10}$)

**D-43 (EXP-4301):**

| cell | $F$ | price | rc / boot / stale sha | mode-4 rel / Gram | proj_calls | min boundary distance | region (mine) | filed |
|---|---|---|---|---|---|---|---|---|
| c10 | $2.19999\times10^{-7}$ | 2385.1 s | 0 / same / unchanged | $2.0\times10^{-6}$ / $2.2\times10^{-14}$ | 2402, 2402 | $1.922\times10^{-9}=6.4B$ | R1-MET | R1-MET |
| c08 | $3.65348\times10^{-7}$ | 2355.3 s | 0 / same / unchanged | $2.0\times10^{-6}$ / $2.8\times10^{-14}$ | 2402, 2402 | $1.922\times10^{-9}=6.4B$ | R1-MET | R1-MET |

- The binding boundary is $\lvert\,\lvert r_1-n_{in}\rvert-0.02n_{in}\rvert$ in both cells.
- G-consistency holds: the split $r_1$ is bit-equal to the harness $r_1$ in both cells.
- The same regions follow when the rule is applied to **my** recomputed splits (both Pythons).

**D-43b (EXP-4302):**
- c10: repair max residual $7.416\times10^{-11}<10^{-9}$, $r_1=7.670\times10^{-11}$, distance to $1.1\times10^{-7}$ is $1.099\times10^{-7}$, so R1-MET.
- c08: repair max residual $6.377\times10^{-11}$, $r_1=7.200\times10^{-11}$, so R1-MET.
- Both match the filed regions.

**D-43c (EXP-4303):**
- Same boot fbbece77 for both arms, both rc 0.
- The core probes read "Core: Haswell" and "Core: SkylakeX" (`d43c.log`).
- File sets are equal, 8 of 8 compared array shas differ, and $d=6.314393452555578\times10^{-16}\le10^{-12}$, so R1-MET.

### 3. Independent recomputation of the splits
`v-rec43/vrec43_split.py` is my own code. It builds the operator
$$Hx=P_0\big(\mathcal F^{-1}[\omega^2\,\mathcal F[P_0x]]+V''P_0x\big),\qquad \omega^2=r+(q_0^2-|k|^2)^2,\quad V''=3p^2-2p,$$
with $r=-0.5475$, $q_0^2=8$, $N=48$ and $L=6\pi$.

It differs from the harness and from chk43.py in these ways:
- full complex `fftn`/`ifftn` instead of `rfftn`;
- wavenumbers built by broadcasting;
- in-span projection by Cholesky of the Gram matrix;
- norms by explicit sums.

$\lambda_4$ is taken from the checkpoint `w` (column with $|w-0.02033|$ minimal), as the frozen split specifies. I also report the Rayleigh quotient: RQ $-\lambda_4$ is $\le2\times10^{-14}$ in every case.

The target checkpoint shas equal the split-JSON shas: `15a995c0…`, `401261e8…`, `1659293b…`, `94ca03df…` (`ckpt_shas.txt`).

| checkpoint | build | $r_1$ | $n_{in}$ | $n_{out}$ | max $\lvert\Delta\rvert$ vs filed |
|---|---|---|---|---|---|
| D-43 c10 | conda | $9.6099609492989\times10^{-8}$ | $9.6099609303387\times10^{-8}$ | $6.0367\times10^{-12}$ | $6.8\times10^{-14}$ ($n_{out}$) |
| D-43 c10 | sys | $9.6099609493962\times10^{-8}$ | $9.6099609304678\times10^{-8}$ | $6.0316\times10^{-12}$ | $7.3\times10^{-14}$ |
| D-43 c08 | conda | $9.6099610917825\times10^{-8}$ | $9.6099609212942\times10^{-8}$ | $1.8102\times10^{-11}$ | $1.8\times10^{-14}$ |
| D-43 c08 | sys | $9.6099610918677\times10^{-8}$ | $9.6099609214158\times10^{-8}$ | $1.8100\times10^{-11}$ | $2.0\times10^{-14}$ |
| D-43b c10 | conda | $7.6698800541\times10^{-11}$ | $7.1244948\times10^{-12}$ | $7.636719\times10^{-11}$ | $5.3\times10^{-15}$ |
| D-43b c10 | sys | $7.6697956232\times10^{-11}$ | $7.1244825\times10^{-12}$ | $7.636634\times10^{-11}$ | $6.2\times10^{-15}$ |
| D-43b c08 | conda | $7.1989555908\times10^{-11}$ | $5.4445302\times10^{-12}$ | $7.178338\times10^{-11}$ | $5.7\times10^{-15}$ |
| D-43b c08 | sys | $7.1989067065\times10^{-11}$ | $5.4445395\times10^{-12}$ | $7.178289\times10^{-11}$ | $6.2\times10^{-15}$ |

- The overall maximum is $7.28\times10^{-14}\le10^{-12}$ absolute, so **PASS** under both builds.
- The largest differences sit on $n_{out}$ (about 1% relative at $6\times10^{-12}$), which is FFT-route rounding. They are far from any threshold, since the nearest threshold is $10^{-8}$.
- Files: `split_*_{conda,sys}.json`, `split_compare.txt`, `split_run.log` (8/8 rc 0, boot cde44835).
- **D-43c** (`vrec43_d43c.py`, `d43c_recheck.txt`): under both Pythons all shas equal the filed shas exactly, $\lvert d-d_{filed}\rvert=0$, and the region is R1-MET.

### 4. Same boot, gate order, wiring
- **Same boot per lane:**
  - D-43 c10: control, gate and target all in fbbece77. Gate at 16:47:25, result at 17:25:01.
  - D-43 c08: control, gate and target all in cde44835. Gate at 19:06:59, result at 19:46:23.
  - D-43b c10: control at 19:51:47, gate at 19:51:49, result at 19:57:17.
  - D-43b c08: control at 20:02:53, gate at 20:02:54, result at 20:08:45.
  - In every case the boot equals the result's `boot` and `boot_after`.
- **Gate before target:** every gate reading was written before its target result.
- **`D43 proj_calls`** are nonzero in every projected run:
  - D-43 controls: 802/802 (c10 and c08);
  - D-43 targets: 2402/2402 (c10 and c08);
  - D-43b control and target c10: 182/124;
  - D-43b control and target c08: 186/132.
- **$Y$ shas and Gram:** `set_proj` logs the $Y$ sha and $\max|G-I|\le8\times10^{-15}$ for every single. The j0 stale $Y$ sha `e6cbc757…` is identical across all D-43 runs. The D-43b control and target $Y$ shas are identical within each cell.

### 5. Quarantine
- No packet manifest line (182 lines across 5 packets) references `restart_*`. Every manifest line's sha matches the current file.
- No driver, checker or packet builder contains `restart_`.
- The final c08 control and target come from boot cde44835 (`chain43.log`).
- The only leak is textual: R1.

### 6. Record checker and tamper
- **Checker runs:** `check_record.py` (sha `630b1d0b…5c4`) gives rc 0 on all of `review_D-4303a`, `review_D-4301a_c10`, `review_D-4301a_c08`, `review_D-4302a_c10`, `review_D-4302a_c08`, `run41/review_D-4101a` and `run41/review_D-4102a`, under both Pythons (14/14).
- **Run-41 repair (correction 79):** the copied files are present and their shas match the manifests.
- **My tamper controls** on copies in `v-rec43/tamper/`, same result under both Pythons:
  - T0 (untouched copy): rc 0.
  - T1 (one digit of `d43_split_c10.json`): rc 1, digest mismatch.
  - T2 (`grade` F3→F1): rc 1, "F1/F2 lacks distinct audited route".
  - T3 (delete `d43_ctrl_c10_result.json`): rc 1, missing manifest file.
  - **T4 (control verdict `exitCode` 0→1 in review.json): rc 0, not caught.** See O5.

### 7. Recount
- `recount.py` (sha `17ff88cd…d6d7`) on `IRH_GAP_INVENTORY_2026-11-12.md` with label `v` gives rc 0. IRH repo HEAD is `4ea92f9`, the baseline, and the inventory has no local changes.
- Output: **90 / 45 / 27 / 14 / 4**, G-D3 OPEN.
- It is identical to `coord/recount43.log` except the label line ("v" vs "run43"), and it matches `run42/coord/recount42.log`.

### 8. Pattern-seeker dispositions (checked against the numbers)
- **PS-R43-1 Register:** confirmed. $\lambda_4$ is off the central prediction by $6.18\times10^{-16}$, which misses the $\pm6\times10^{-16}$ band by $1.8\times10^{-17}$; the ruling says $2\times10^{-17}$, which is fine.
- **PS-R43-2 Register:** confirmed.
  - TRUE 1200/1200, best j1 97 (c10), history length = best + 2 (99 = 97 + 2; c08 1124 = 1122 + 2).
  - I also read the residual histories directly: $h_1[0]=6670.784449$ and $h_1[1]=11.20800622$ (c10), matching the prediction. The ruling says $h_1[1]$ was not read; it holds.
- **PS-R43-3 Register:** confirmed. The ratio is $1+1.477\times10^{-8}$.
- **PS-R43-4 Register (lean refuted):** confirmed.
  - $r_0=8.158\times10^{-9}$ in both cells, inside the predicted range.
  - The eigenvalue is within $1.5\times10^{-17}$ of the filed $-8.927228702\times10^{-10}$, inside $10^{-16}$.
  - The eigenvalue is below the filed value, so the "above" lean is refuted.
  - $h_0[0]=6672.160866$ and $h_0[1]=11.04989$, matching.
- **PS-R43-5 Kill (magnitude) / sha part registered:** confirmed. $6.3\times10^{-16}<10^{-15}$.
  - Not adjudicated: the "near-null values fail a relative $10^{-12}$ bar" sub-prediction. From the filed `w`, the relative differences are $5.1\times10^{-7}$ at $4.96\times10^{-11}$ and $4.4\times10^{-10}$ at $1.24\times10^{-6}$. So that sub-prediction **holds**; add it to the reason.
- **PS-R43-6 Register:** the guards hold. The row quotes "802/2402" only; the D-43b counts are 182/124 and 186/132. Wording nit.
- **PS-R43-7 Park:** acceptable, since it was not run.
- **PS-R43-8 Park:** correct, since $G$ was not exercised. This is also why R3 is needed.
- **PS-R43-9 Register:** confirmed.
- **PS-R43-10 Register:** the conclusion is right, but the reason cites the wrong statistic. It quotes `pred_in_rel_diff` ($1.7\times10^{-10}$), which is $n_{in}$ against $Y_c R_Y^Tx$, not $L$ against $\lambda_4\|c\|$. With the pattern-seeker's own $\lambda_4\|c\|=9.6100251\times10^{-8}$, the comparison is $(\lambda_4\|c\|-n_{in})/n_{in}=6.7\times10^{-6}<0.1\%$, so the disposition stands. Fix the cited number (O6).

### 9. Grades and wording
- **Packets:** all five carry `label` [C], `grade` F3, track F, `independentRunIds` [], and the decisionTrace "cap C/F3/I1". All result JSONs say `C/F3/I1`. Nothing is above C/F3/I1.
- **Bars:** no bar was changed after a result. The checker bars equal the frozen EXP (e) bars, and the D-43b early G-repair control gate (correction 81) can only block a launch, so it is a tightening.
- **Overstatement:** see R3.

## Observations (non-blocking)
- **O1.** The lane checker `chk43.py` uses the same `rfftn`/`irfftn` route as the harness. Its conda $r_1$ difference is exactly 0.0, so it is a weak independent route. My `fftn` recompute (section 3) supplies the genuinely independent route.
- **O2.** The D-43b control's j0 gate (eigenvalue within $10^{-9}$ of $-8.93\times10^{-10}$) passed only by a margin of $1.07\times10^{-10}$.
  - After the repair, the j0 eigenvalue is $-2.54\times10^{-13}$ (c10) and $-2.38\times10^{-13}$ (c08). The reference $-8.93\times10^{-10}$ was itself a stale-block artifact. $\lambda_0$ also moved from $-7.4577\times10^{-8}$ to $-7.5470\times10^{-8}$.
  - The gate is not in the EXP-4302 partition, so no verdict is affected.
  - Future repaired-block controls should re-anchor this gate before freezing.
- **O3.** D-43b changes two things relative to the run-41/42 stale runs: the repair, and $P_YMP_Y$ (chosen under the frozen rule). Its MET therefore supports "repair plus projection gives the fresh level". It does not support "repair alone".
- **O4.** The adjudication says "run-31-era stale si-0 block". The source in the record is `run34/…/hess_trunc32c/ckpt_even_nodrop.npz`. I did not trace its origin further. Cite the path, not an era, unless it is sourced.
- **O5 (checker gap, recommend tightening).** `check_record.py` accepts a control verdict with `exitCode` 1 (tamper T4). Recommend making a nonzero exit code on any control or checker verdict a failure, unless a NOTDONE outcome is declared.
- **O6.** Disposition-text nits: PS-R43-10 cites the wrong statistic, PS-R43-6 omits the D-43b counts, and PS-R43-5's relative-bar sub-prediction is unreported. The numbers are in section 8.

## Files (all under `swarm/run43/v-rec43/`, 588 KB)
- **Scripts:** `vrec43_split.py`, `vrec43_d43c.py`, `run_split.sh`.
- **Split recompute:** `split_*_{conda,sys}.{json,log}`, `split_run.log`, `split_compare.txt`, `ckpt_shas.txt`.
- **D-43c recheck and partition:** `d43c_recheck.txt`, `partition_reapply.txt`.
- **Recount:** `recount_vrec43.log`.
- **Tamper controls:** `tamper/T0–T4`, `tamper_results.txt`.
