# RECORD_FIXES_run32.md — IRH run 32 end-of-run record

Branch `run32/record-end`, cut from main `47a33e8` (the run-31 merge).
Adjudicated run-32 rulings: `swarm/run32/adj/ADJUDICATION.md`
(sha256 `5dd88274bb521d9e4cd1742b2eaff7f2e44121cf06b84314351854f3570e01a5`).
Record verification: `swarm/run32/w-rec32/Vrec32_REPORT.md`
(sha256 `766680f8a5fdbdb3aa2c8af7dd5154daaf7ca3b0db4aa877672f050aef2af742`)
— CONDITIONAL GO: seven mechanical pre-merge record fixes (R1–R7),
no blocking finding, no verdict changes; merge proceeds on the fixed
record. Close report: `research/vertex-ai-run/RUN32_REPORT.md`
(sha256 `127bbe8e60c65065ba9f7e7c82593e7e008bc51be26b2a21fd8ff9ad2e6b5872`).
Pattern-seeker dispositions: `swarm/run32/coord/PS_ANSWERS.md`
(sha256 `6188223f3db9a2c0c62837c1ae808d9beed6d433c9d8752fa7032343663c3cee`).
Recount: `swarm/run32/adj/recount_run32.txt`
(sha256 `910080c3a47d05cbd7b7f046aa66e1de7e5591ba98b28eef2cdc1ab9718c2921`).
Review packets: `swarm/run32/w-gd3/review_D-3201a/review.json`,
`swarm/run32/w-gd3/review_D-3202a/review.json`,
`swarm/run32/w-gd3/review_D-3203a/review.json`,
`swarm/run32/w-ge5/review_D-3205a/review.json`
(4 packets PASS `check_record.py`; D-3203a is a skeleton only —
outcome inconclusive, grade null, no graded packet; D-3205a is filled
as inconclusive, grade null, eligible empty).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only. **Run 32
was closed by a RESCUE coordinator** (single operator, depth 2): the
first coordinator completed lanes D-32a/D-32b/D-32c and the E-32b
control, then ended without a final answer (its last exec session hit
`output_drain_timeout`); the rescue coordinator finished E-32b, the
packets, the dispositions, the adjudication and the close from the
files. **LOST: no lane verdict depends on lost material.** One machine
restart fell this session (boot 2026-12-08 09:46 UTC, during the
reframe, before launch); symlinks were restored and tool versions
re-verified before the first heavy job, and no restart fell during the
run. **Single-operator caveat (every grade):** the run-32 coordinators
ran the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-32 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 47a33e8 | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run32/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Nineteenth consecutive run with the count unmoved; runs 14–32
have closed zero gaps. Two claims graded at C/F3/I1 (D-3201a KILL,
D-3202a MET); two NOTDONE with no grade (D-3203a, D-3205a). No claim
upgraded to B/F2 this run (single-operator cap).

## Re-verified shas (v-rec32, re-hashed by the verifier)

- EXP-3201: `e7483548f0dd0046570b7ca836e051765979c410f0fcbdcbf434fd40a3537401`
- EXP-3202: `b30683b92da0191daca7c5b5543aeebdda5b688b3f0874e31b14b9ef440d50a6`
- EXP-3203: `f3d2501c4ca7f998dee70092f403ce27bfb360d3d94c1755f28c44a09f5aa1d9`
- EXP-3205: `3f5a92a38834f5e623d5c3fa086e5c94d8d87db3222bb30806844e7b67cc59a2`
- Frozen `recount.py` (`swarm/run19/w-rec19/recount.py`): `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`
- `check_record.py` (frozen um-1 script): `62556264…` (v-rec32; full sha in the v-rec32 report)
- Inventory at `47a33e8`: `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d`
- E-32b control-result backup: sha-identical to `e32b_ctrl_result.json` (`9d907bfe…`)
- EXP-3205 annex sha for `e25a_system.jl`: `e102b4f5472065e8d80768c19224895b79ad3e71832200a41a147980871b09c1` (file at the run-25 path; the run-30 annex path does not exist)

## Record rulings (this run — flag prominently)

1. **D-3201a KILL — tail-heaviness is a j2 property, C/F3/I1 (R32-1).**
   A substantive KILL, C/F3/I1 as a negative result. $H_{34}$(j0) =
   1.4350266050174871 / 1.0738309184949166 (rank 2 of 6 on s13, rank 5
   of 6 on s36), while j2 is the maximum on BOTH seeds
   (1.8852686414735906 s13, margin 1.3138×; 3.8101576797525065 s36,
   margin 1.8725× ≥ 1.5×, > 3.0) — the frozen rule fires KILL. All 12
   $H_{34}$ values recomputed by v-rec32 from the filed eigvecs with
   independent code (max rel diff 0.0). Control PASS (30-tops reproduce
   the D-30a JSON exactly, max diff 0.0, labels 12/12; $PR_{30}$ desk
   rel diff 0.0; $H_{30}$ desk rel diff 0.0; desk agreement max
   $H_{34}$ rel diff 0.0 — the 1% gate satisfied in-run). Checker 29/29
   PASS (system Python 3.12.3). **PS-R32-1 CONFIRMED, resolution (b)
   adopted (tightening, parent-confirmed): as frozen, D-32a is a
   KILL-or-NOTDONE lane — MET needs $H_{34}$(j0) to rise 74.2%/132.8%
   above the desk values while EXP-3201 §(c) sends any in-run $H$
   differing from the desk by more than 1% relative to NOTDONE.** The
   re-freeze removing the $H_{34}$ 1% gate is a LOOSENING question
   queued for Brandon's word (run-33 registrations) — NOT applied.
   PS-R32-2 CONFIRMED: $H = n_{90}/PR$ exactly (rel diff 0.00) for
   all 12 rows — the KILL is the PS-R31-2 datum ($n_{90}$ says j2 on
   s36) in ratio form, not a new mechanism discovery, and the
   thresholds are desk-fitted, not independently calibrated. PS-R32-3
   CONFIRMED: the s13 max leg is a bare max at 1.3138× < 1.5× — the
   agenda's "no bare max" sentence is false for s13; any run-33
   re-freeze grades the s13 leg or drops it. PS-R32-4 CONFIRMED:
   $\tau_{10}$ is discordant on s36 (j0 leads at 0.2364 vs j2's
   0.1886) and ties on s13 (j2 0.1257 vs j0 0.1237) — the cross-check
   is discordant, not neutral, and the next attack must explain why
   the two tail measures disagree. The packet's negative control is a
   real executed control (permutation [5,1,2,3,4,0] swaps exactly:
   permuted j0-slot 1.1093853514573908 = target j5, permuted j5-slot
   1.4350266050174871 = target j0) — executed during packet building,
   disclosed in the packet blemish WITH its timing (2026-12-08
   10:30:54 UTC, matching the log mtime 10:30:54.937). Next attack: a
   statistic that separates j0, or a different mechanism for the
   seed-disagreement; the s36_j2 tail-heaviness ($n_{90}$ = 26 at PR
   6.82) as the next statistic to explain. Checker 29/29 PASS.
2. **D-3202a MET — residual gap is a weighting-dominated remainder,
   C/F3/I1 (R32-2).** A substantive MET, C/F3/I1 — the residual gap
   is a small remainder of a weighting-dominated quantity on BOTH
   seeds. $f$ = 0.07654162439733715 / 0.2155466830071788 ≤ 0.25; asym =
   5.788008587263244 / 13.894079795813095 ≥ 5 — the frozen rule fires
   MET on both legs on both seeds. $f$/asym recomputed by v-rec32 from
   the filed per-null-seed shares (mean-of-ratios) to < 1e-9 on all six
   cases. Control PASS (ps31_settle $U$ table worst rel diff 0.0, tol
   1e-9; D-31b suppression ratios 4.7010/4.5705 within 1%, worst rel
   diff 5.9e-06). Checker 28/28 PASS (system Python 3.12.3). PS-R32-5
   CONFIRMED with the corrected exact bound: mean-of-ratios reproduces
   the filed $f$/asym to < 1e-9 on all six cases; ratio-of-means moves
   $f$ by at most 0.00311 and asym by at most 0.0552541005 on the j3
   verdict quantities — the seeker's filed "≤ 0.055" is off by
   0.000254, verdict-neutral under either convention. PS-R32-6
   QUALIFIED: the crossed suppression ratios are sign-inconsistent
   across seeds and directions ($g_{mn}$ = −1.8675 s13 / −0.8118 s36;
   $g_{nm}$ = +4.3701 s13 / −1.3038 s36), so the MET is recorded as
   "weighting-dominated on the share channel; incoherent on the
   amplitude channel" — no amplitude-channel support is claimed for
   the MET gloss. The desk's s36 gap uses the cross-seed $R$-ratio
   (gap 0.8192) while the frozen $f$ uses the own-null $R$-ratio (gap
   0.7958) — a 0.0234 discrepancy, verdict-neutral. $W < 0$ hole:
   s13_j2 has $W$ = −0.1787 with $f$ null, and the degenerate branch
   covers only $W$ = 0 exactly — a rule-shape defect for any run-33
   re-freeze (state the $W > 0$ precondition or add a negative-$W$
   branch). The MET is weighting-dominated, NOT pure both-below-both
   self-alignment: on s36 the mode-weights cross (0.083/0.068)
   EXCEEDS the null's own value (0.058) on both null seeds. The MET
   does NOT close G-D3: it confirms the weighting mechanism
   quantitatively. The packet's negative control is a real executed
   control (j4 diffuse mode, suppression 0.5499 vs j3 4.7010) —
   executed during packet building, disclosed in the blemish WITH its
   timing (2026-12-08 10:35:42–10:36:16 UTC, matching the log mtime
   10:36:16.186). Sharpest reduced problem: what makes j3's s36
   weights overstate the null's share. Checker 28/28 PASS.
3. **D-3203a NOTDONE — control failed, harness unvalidated, no grade
   (R32-3).** The single-mode control FAILED on exactly one of its
   four pass criteria: returned residual mode 4 = $1.613239\times
   10^{-6}$ > $10^{-6}$ (eig mode 4 = 0.020330040843702737, rel diff
   2.009e-06 ≤ 1%; Gram max offdiag 3.9968e-15 < 1e-6; exit 0).
   EXP-3203 line 7: "or NOTDONE (harness unvalidated)" — the harness
   is unvalidated and the target (maxiter 1200, tol $10^{-10}$,
   $c_{\mathrm{pre}}$ = 0.6) was NOT launched. No grade without a
   passing control; NOTDONE, no grade, is the only correct verdict
   (v-rec32 11c). The price gate PASSES (measured true-count rate
   0.8546 s/iter; projection 2081.1 s ≤ 7200 s) but is moot — the
   control is the harness validation, and it failed. **Rate phrasing
   correction (v-rec32 R6):** the report and adjudication write "800
   true iterations / 683.7 s = 0.8546 s/iter" — the division as written
   is 1.170 iter/s; the correct orientation is 683.7 s / 800 true
   iterations = 0.854625 s/iter (683.7 s = 348.9 + 334.8 s singles
   walls, confirmed from `d32c_ctrl_result.json`; the d32c checker
   states it correctly as "log wall 683.7 s / 800"). The number 0.8546
   and the projection 2400 × 0.854625 + 30 = 2081.1 s are correct; only
   the phrasing was inverted. This is NOT presented as a stagnation
   finding: the returned residual is a single-mode control
   observation, and no verdict is drawn from it. The control failure
   is structural, not a timeout/OOM/restart: at tol $10^{-10}$ the
   solver plateaus — mode 4's best accuracy is reached at iteration
   73 and is flat through 400. PS-R32-7 QUALIFIED: the core R31-F-1011
   rate correction stands (histories are truncated prefixes, not
   iteration counts); the "true total 4804" corollary is struck from
   the record (the checkpoint's `iters_total` = 2404 is itself a sum
   of truncated history lengths); the control rate is 0.917 s/iter on
   the true-count convention (128.4 s / 140 true iterations; range
   0.890–0.916 across conventions — the 0.917 sits 0.001 above the
   stated range top, a rounding-boundary artifact, verdict-neutral,
   v-rec32 T3). PS-R32-8 PARKED: the $c_{\mathrm{pre}}$ inertness is
   verified (mode 4 carries 0.999958 of its power on the 42 occupied
   modes; $M$ changes 0.0098% between $c_{\mathrm{pre}}$ = 0.6 and
   1.0 where $M(-0.5475)$ changes 8.62×) and the Gram guard is endpoint
   orthonormality only — but the settling test (the $c_{\mathrm{pre}}$
   = 0.6 re-solve) did NOT run, so the MET-near-dead assessment is
   desk arithmetic, untested in-run. Next attack: a D-32c re-run whose
   control passes (returned residual < $10^{-6}$ at maxiter 400), or
   a different lever if the plateau persists at the control tolerance.
   Checker 32/32 PASS (system Python 3.12.3) on the NOTDONE record.
   (v-rec32 T2: no `d32c_chk.log` file exists — the checker stdout was
   not captured; the checker result JSON is the record, and v-rec32's
   /tmp re-run reproduces it byte-identically.)
4. **D-3205a NOTDONE — bulk tracks, extremals absent, no grade
   (R32-4).** The rescaled control returns 277 distinct solutions
   (seed-fixed: the repeat returns identical failed sets [30, 36, 120,
   146, 148, 156, 227, 228, 237, 274, 277, 288, 290] and identical
   $N_{sol}$ = 277; codes success 277, `at_infinity` 10,
   `terminated_max_extended_steps` 3; all 13 failed at the endgame
   stage), but BOTH rescaled extremals are absent by full-complex
   coordinate matching within 1e-6: y135 nearest distinct 7.829e-4
   (rep path 135, second-nearest 1.3e5), y221 nearest distinct 8.339e-4
   (rep path 273, second-nearest 1.3e5). v-rec32 recomputed the
   matching with independent code (full-complex vectors, max-norm):
   y135 nearest 7.82886e-4, y221 nearest 8.33927e-4, min pairwise
   $y$-separation 0.17673823894418272 — all matching the filed values.
   The frozen rule's third branch fires: NOTDONE — the bulk tracks but
   the set differs. The nearest misses are ~3e-10 relative on $O(10^6)$
   coordinates: default-tolerance tracking cannot place the extremals
   to 1e-6 absolute at cond ~1e26. The rescaled system is verified
   correctly built (parse-back 2.22e-16, tol 1e-15; Julia evaluation
   7.66e-16, tol 1e-9; `F_R_scaled = System([...])`) and the seed is
   fixed, so this is a property of the rescaled tracking at default
   tolerances, not a harness failure. The tight solve was NOT run —
   its premise is not established, and the rescaled-3b premise stays
   open for run 33 (it is NOT recorded as established anywhere in the
   close record). PS-R32-9 QUALIFIED and now sharpened by the lane: a
   MET would have graded "a trackable rescale exists (bulk tracks at
   default tolerances)" ONLY — not extremal recoverability — and even
   that bulk-track MET fails on its extremal leg. The harness question
   PS-R31-9(b) is answered with a barrier, not a code: the start system
   reproduces exactly (290 starts after `Random.seed!(2805)`), but
   `solver.trackers[1]` is a `PolyhedralTracker`, which has no field
   `tracker` ("type PolyhedralTracker has no field tracker") — so no
   pre-conversion TrackerCode was captured, and the close does not
   claim one was (PS-R32-12(b); v-rec32 confirmed from the installed
   HC.jl 2.24.1 source that `PolyhedralTracker` has fields
   `toric_tracker`, `generic_tracker`, `support`, `lifting` — no
   `.tracker` field). **RECORD CORRECTION (PS-R32-12(a)): EXP-3205's
   freeze annex cites `swarm/run30/w-ge5/e30b/e25a_system.jl`, which
   does not exist; the file with the annex sha (`e102b4f5…`) lives at
   `swarm/run25/w-ge5/e25a/e25a_system.jl`, which is the file the desk
   script and the lane actually read.** **RECORD GAP (v-rec32 R5 —
   wider than filed):** `e32b_ctrl_result.json` and
   `e32b_ctrl2_result.json` carry no `freeze_sha256` / `freeze_utc` /
   `git_sha` / `versions` fields (the D-31c record gap recurs for the
   control files) — and the same four fields are absent from
   `e32b_harness_result.json`, `e32b_rescale_result.json`,
   `e32b_verify_result.json`, and `e32b_verify_jl_result.json`: the
   gap covers all six E-32b auxiliary result files, not just the two
   control files. `e32b_result.json` itself carries them (freeze
   `3f5a92a3…`, git `47a33e8`, Julia 1.11.7 / HC 2.24.1 / Python
   3.11.16). The gap is recorded here, not silently repaired. Checker
   38/38 PASS (system Python 3.12.3). Next attack: the rescaled-3b
   attack on the trackable rescale — its outcome tests whether the
   tracking improvement matters against the cancellation floor (max
   term $1.35\times10^{22}$, rescale-invariant); and a run-33 harness
   attempt must address the PolyhedralTracker (no `.tracker` field)
   before a custom `track!` call can run.
5. **Cut lanes, carried as record (R32-5).** E-32a CUT (probe execution
   needs Brandon's word; EXP-3204 vacant by design). A-32a CUT
   (execution is a queued loosening question). Carried CORRECTED
   expected table: ball 1 $8.397\times10^{-11}$, ball 0
   $1.163\times10^{-10}$; headrooms $84\times$/$116\times$; $B=10^6$
   Dirichlet-typical for both. PS-R27-12b stays CLOSED-unaffordable
   (no component-list lane); PS-R18-4 SETTLED as blocked-by-closure;
   AM-PENDING-R23-1 still QUEUED.
6. **Recount + pattern-seeker (R32-6, R32-7).** 90/45/27/14/4 UNCHANGED
   (nineteenth straight run unmoved). No lane claims a gap closed:
   D-32a KILLs a mechanism within G-D3, D-32b METs a mechanism within
   G-D3, D-32c NOTDONEs, E-32b NOTDONEs — none names a gap-closure
   condition from the ledger. G-D3 stays open; G-E5 stays open. All 12
   propositions disposed (11 register, 1 park, 0 kill) in
   `coord/PROPOSITIONS.md` and `coord/PS_ANSWERS.md`, table filled
   BEFORE the close report (v-rec29 T1). PS-R32-8 is the single park:
   its settling test (the $c_{\mathrm{pre}}$ = 0.6 re-solve) did not
   run. PS-R32-1's loosening question (re-freeze EXP-3201 without the
   $H_{34}$ 1% gate) stays QUEUED for Brandon's word. Standing rule
   for run 33: verdicts must read trajectories/distributions, not
   selected quantities alone.
7. **Desk predictions (R32-8).** D-32a desk predicted KILL → KILL;
   D-32b desk predicted MET → MET; D-32c desk predicted KILL →
   NOTDONE (the control failed on the returned-residual bar — the
   desk's gate reading priced the target but did not predict the
   control failure); E-32b desk predicted MET → NOTDONE (the bulk leg
   passed at 277 distinct, but the extremal leg failed — the desk's
   "by construction" reading of the extremal leg was wrong,
   PS-R32-10(d)). Two of four desk predictions agree with the
   outcomes. The desk arithmetic errors found by the pattern-seeker
   ($H$ range, $f$ range, full/median scale range, "true total 4804",
   EXP-3205 annex path) are corrected in the record and do not change
   any desk prediction's direction.

## v-rec32 findings (fixed 2026-12-08, before merge)

- **R1 — verify_inputs count is 38/38, not 37/37.** The filed
  `coord/verify_inputs.log` (mtime 10:07:30) ends `VERIFY_INPUTS 38/38
  OK` with 38 `OK` lines, and v-rec32's fresh re-run of the current
  `verify_inputs.py` also returns 38/38 OK. But `coord/tool_log.md`
  (twice), `adj/ADJUDICATION.md`, and `RUN32_REPORT.md` all say
  "37/37 OK". The substance (every frozen-input sha matches) is
  unaffected; the prose count is wrong in three places. Fixed: stated
  here as 38/38.
- **R2 — E-32b verify-jl packet note is wrong about its log.** The
  `e32b-verify-jl` verdict note in `review_D-3205a/review.json` says
  "No log file was captured for this run". That is false:
  `w-ge5/e32b/e32b_verify_jl.log` exists (mtime 2026-12-08 10:24:41
  UTC, 1867 bytes, content matches the verify-jl run). The rescale and
  verify (Python) runs genuinely have no stdout logs; verify-jl does.
  The "no provenance attestation is filed for it" clause stands (the
  packet's verify-jl outputs manifest lists only the result JSON).
  Fixed: corrected here (log exists in the lane dir, not archived in
  the packet; no provenance attestation filed). The packet itself was
  NOT edited at merge — the correction lives in this record, so the
  `check_record.py` rc=0 status of all four packets is unchanged.
- **R3 — Rescue coordinator's two exit-1 calls omitted from the
  report/adjudication LOST lists.** Both are in `coord/tool_log.md`
  but in neither LOST list: (a) `cp run31/coord/prov_capture.py
  run32/coord/prov_capture.py`, first attempt exit 1 (relative path
  wrong from the review dir); second attempt with absolute paths exit
  0. (b) `/usr/bin/python3 build_packets32.py`, first run exit 1
  (TypeError: literal `%` in format strings — "1% gate",
  "74.2%/132.8%"); fixed to `%%` at 5 sites; second run exit 0 at
  10:41:09 UTC, all four packets `check_record.py` rc=0. Both are
  accounted for here: no artifact lost, no verdict depends on either.
  Fixed: added to the failed-exec accounting here.
- **R4 — exitCode 2 remains unaccounted-for (does NOT block the
  merge).** The first coordinator's exitCode-2 call is NOT
  identifiable from any filed record: no exit-2 call appears in
  `coord/tool_log.md` or any lane file, and the lane checkers exit 1
  (not 2) on failure by construction. v-rec32 searched all run-32
  files and the tool log and confirmed it is unidentifiable from any
  filed record. It does not block the merge because every lane verdict
  was re-derived by v-rec32 from filed artifacts independently of any
  unlogged call — no verdict depends on an unlogged call. Fixed:
  carried here explicitly as unaccounted-for (as the adjudication and
  close report already do), with the note that the tool log is
  therefore incomplete as a record of exec calls.
- **R5 — e32b freeze-field gap is wider than filed.** See ruling 4
  above: the gap covers all six E-32b auxiliary result files
  (`e32b_ctrl_result.json`, `e32b_ctrl2_result.json`,
  `e32b_harness_result.json`, `e32b_rescale_result.json`,
  `e32b_verify_result.json`, `e32b_verify_jl_result.json`), not just
  the two control files. Fixed: recorded here; not silently repaired.
- **R6 — D-32c rate phrasing inverted.** See ruling 3 above: the
  correct orientation is 683.7 s / 800 true iterations = 0.854625
  s/iter; the number 0.8546 and the projection 2081.1 s are correct.
  Fixed: corrected here.
- **R7 — This file's contents.** (a) Rulings R32-1..R32-8 as
  adjudicated, with R32-1 carrying the PS-R32-1 resolution (b) and
  R32-3 carrying the D-32c NOTDONE scoping; (b) the re-verified shas
  above; (c) the v-rec32 citation (CONDITIONAL GO,
  `swarm/run32/w-rec32/Vrec32_REPORT.md`, sha256
  `766680f8a5fdbdb3aa2c8af7dd5154daaf7ca3b0db4aa877672f050aef2af742`);
  (d) the run-33 registrations below; (e) the record corrections/gaps
  (EXP-3205 annex path, e32b freeze-field gap, rescale/verify
  stdout-log gap, exitCode-2 item) plus R1 (38/38), R3 (rescue exit-1
  calls), and R6 (rate phrasing).
- **T1 — STATE.md merge-readiness wording (text-only).** STATE.md
  states the substance ("The coordinator does NOT merge; the parent
  merges after independent verification") but does not carry the
  literal phrase "NOT READY" — that phrase appears in RUN32_REPORT.md
  and ADJUDICATION.md. No action required beyond noting it.
- **T2 — No `d32c_chk.log` file exists (text-only).** The D-32c
  checker ran in-lane (30/32 first run with 2 checker bugs, fixed,
  32/32 PASS) but its stdout was not captured to a log file; the
  D-3203a skeleton packet archives no checker log. The checker result
  JSON is the record, and v-rec32's /tmp re-run reproduces it
  byte-identically, so the 32/32 outcome is verified regardless.
- **T3 — PS-R32-7 control-rate rounding boundary (text-only).** The
  0.917 s/iter true-count control rate recomputes exactly as 128.4 s /
  140 true iterations = 0.91714… (D-31c control singles (92, 81.5 s),
  (50, 46.9 s); best+1 counts 91+49 = 140). It sits 0.001 above the
  top of the stated 0.890–0.916 range across conventions — a
  rounding-boundary artifact, verdict-neutral; the "within 10%" gate
  conclusion is unaffected.

## Failed-exec accounting (complete, all calls)

1. First coordinator, E-32b control session (proc_bfbbd1fa0302):
   `output_drain_timeout` — timeout on the exec session, not the job;
   the Julia control completed and `e32b_ctrl_result.json` landed
   10:30 UTC (verified valid JSON: 277 distinct, 13 failed, seed
   2805).
2. First coordinator, `verify_inputs.py` first run, 10:07 UTC, exit 1
   — FileNotFoundError on the EXP-3205 annex path for
   `e25a_system.jl`; 5/5 shas were OK before the crash; the script was
   corrected to the run-25 path and re-ran exit 0 (38/38 OK — see R1).
3. First coordinator, exitCode 2 — NOT identifiable from any filed
   record (see R4 above). Carried as unaccounted-for; no verdict
   depends on it.
4. Rescue coordinator, `cp run31/coord/prov_capture.py
   run32/coord/prov_capture.py` first attempt, exit 1 (relative path
   wrong from the review dir); second attempt with absolute paths exit
   0 (see R3).
5. Rescue coordinator, `/usr/bin/python3 build_packets32.py` first
   run, exit 1 (TypeError: literal `%` in format strings); fixed to
   `%%` at 5 sites; second run exit 0 at 10:41:09 UTC, all four packets
   `check_record.py` rc=0 (see R3).
6. D-32c checker first run 30/32 (2 checker bugs, fixed, 32/32 PASS)
   — exit 1 on failure by construction; the checker result JSON is
   the record (see T2).

## Pattern-seeker dispositions (filled at close)

`swarm/run32/coord/PS_ANSWERS.md` and the `coord/PROPOSITIONS.md`
summary table are filled for all 12 rows at close (no PENDING remains):
PS-R32-1 CONFIRMED (resolution (b): MET dead, KILL-or-NOTDONE lane;
$H_{34}$ 1% gate removal queued as a loosening question), PS-R32-2
CONFIRMED ($H$ is the PS-R31-2 datum in ratio form), PS-R32-3
CONFIRMED (s13 max leg is a bare max), PS-R32-4 CONFIRMED
($\tau_{10}$ discordant on s36), PS-R32-5 CONFIRMED with the corrected
exact bound (dasym j3 max 0.0552541005), PS-R32-6 QUALIFIED
(sign-inconsistent $g$'s; $W < 0$ hole), PS-R32-7 QUALIFIED (rate
correction stands; "true total 4804" struck), PS-R32-8 PARKED (the
$c_{\mathrm{pre}}$ = 0.6 re-solve did not run), PS-R32-9 QUALIFIED
(trackable rescale is not a tautology but establishes nothing toward
the extremals; rescaled-3b premise NOT established), PS-R32-10
QUALIFIED (rule-shape audit; desk check corrected 31/31 PASS),
PS-R32-11 CONFIRMED (desk predictions unfalsifiable as frozen for
D-32a/D-32b, falsifiable for D-32c/E-32b), PS-R32-12 CONFIRMED (annex
path error; `TrackerResult` carries `return_code::Symbol`). v-rec32
11g verified: 11 register, 1 park, 0 kill in both files, zero PENDING
(the single "PENDING" hit in PS_ANSWERS.md is line 4's sentence
"disposed — zero PENDING").

## Run-33 registrations (carried, not merged as rulings)

- D-32a next attack: a statistic that separates j0, or a different
  mechanism for the seed-disagreement; s36_j2 tail-heaviness ($n_{90}$
  = 26 at PR 6.82) as the next statistic to explain; re-freeze
  questions — grade the s13 max leg or drop it (it is a bare max at
  1.3138×); explain why $\tau_{10}$ and $H$ disagree on s36. The
  $H_{34}$ 1% gate removal is a LOOSENING question queued for
  Brandon's word — do NOT apply it without his word.
- D-32b next attack: sharpest reduced problem — what makes j3's s36
  weights overstate the null's share; re-freeze questions — state the
  $W > 0$ precondition or add a negative-$W$ branch; residual gap
  ($R$-ratio 5.30/5.39 vs suppression 4.70/4.57) as the standing
  reduced problem.
- D-32c next attack: re-run with a passing control (returned residual
  < $10^{-6}$ at maxiter 400) to decide PS-R32-8; if the plateau
  persists at the control tolerance, a different lever (a
  preconditioner that does not damp the occupied shells, or a
  different eigensolver) is the next attack. The $c_{\mathrm{pre}}$
  shift did not improve the best accuracy within 400 iterations
  (control observation, not a verdict).
- E-32b next attack: the rescaled-3b attack on the trackable rescale
  — its outcome tests whether the tracking improvement matters against
  the cancellation floor (max term $1.35\times10^{22}$,
  rescale-invariant); the tight solve must face the ~$10^{26}$
  extremal cond. The run-33 harness attempt must address the
  PolyhedralTracker (no `.tracker` field) before a custom `track!`
  call can run.
- A-32a $B = 10^5$ CF test: execution still a queued loosening
  question for Brandon's word; the CF correction must be carried into
  the test execution's expected table (ball 1
  $8.397\times10^{-11}$, ball 0 $1.163\times10^{-10}$).
- PS-R27-12b reopen condition (frozen): a route priced ≤ 7200 s
  producing a component list for the full $I_{\le 7}$ system, or
  Brandon's word.
- PS-R18-4 SETTLED as blocked-by-closure. PS-R19-8 DECIDED on the
  $PR_{34}$ statistic in run 31 (with PS-R31-1/2/3 qualifications).
  AM-PENDING-R23-1 still QUEUED for Brandon's word.
- Lesson prefix for run 33: R33-F-1021 / R33-S-575.
- Run-33 process requirement (v-rec32 R4/T2): the coordinator tool
  log must be complete as a record of exec calls — the exitCode-2 item
  shows it was not this run — and checker stdout must be captured to
  a log file (the D-32c checker stdout was not).
