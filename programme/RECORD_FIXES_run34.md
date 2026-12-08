# RECORD_FIXES_run34.md — IRH run 34 end-of-run record

Branch `run34/record-end`, cut from main `78b62aa` (the run-33 merge).
Adjudicated run-34 rulings: `swarm/run34/adj/ADJUDICATION.md`
(sha256 `bda7aaa33ec980476a25af47ecf24d379558e4d2e337b4a92b30ec64113329b7`).
Record verification: `swarm/run34/w-rec34/Vrec34_REPORT.md`
(sha256 `8f06a365ecab490b197fd6523e62a4aec10f10f4d6bff3b0882a1cf954c72936`)
— CONDITIONAL GO: one mechanical pre-merge record fix (R1), no
blocking finding, no verdict changes; merge proceeds on the fixed
record. Close report: `research/vertex-ai-run/RUN34_REPORT.md`
(sha256 `13d450e2e4784220916e912b9c38143d3d5b0b0df02416cd68ee1527cda17a3e`).
Pattern-seeker dispositions: `swarm/run34/coord/PS_ANSWERS.md`
(sha256 `7cf0c3233faae75034425aa7c7cf80edadb382e97407f57c9a3cb7702c9ae5f2`).
Recount: `swarm/run34/adj/recount_run34.txt`
(sha256 `a3135e946d36987c3638faaccfdd981f1699f03b35e66fa599b6cb64019911a9`).
Review packets: `swarm/run34/w-gd3/review_D-3402a/review.json`,
`swarm/run34/w-gd3/review_D-3403a/review.json`,
`swarm/run34/w-ge5/review_D-3405a/review.json`
(3 packets PASS `check_record.py`; D-3403a and D-3405a are skeletons
only — outcome inconclusive, grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only. **Run 34
was closed by a single coordinator** (single operator, depth 2; no
rescue needed — the coordinator completed with a final answer).
**LOST: no lane verdict depends on lost material.** No restart fell
during run 34 (boot 2026-12-08 ~12:00 UTC; uptime 1:10 at close).
**Single-operator caveat (every grade):** the run-34 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-34 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 78b62aa | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run34/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Twenty-first consecutive run with the count unmoved; runs
14–34 have closed zero gaps. One claim graded at C/F3/I1 (D-3402a
KILL); two NOTDONE with no grade (D-3403a, D-3405a). No claim upgraded
to B/F2 this run (single-operator cap). The recount output is
diff-identical to run 33 apart from the header label (verified by
`diff`; v-rec34 re-verified).

## Re-verified shas (v-rec34, re-hashed by the verifier)

- EXP-3402: `cc689a40ad577de66beb0509962ec3ae06aabebbc1ab3c77a3273c3d186ac0fb`
- EXP-3403: `acbeac90c7600160524ee1846b170740a02bd0231e72a9b730e4c1f25d4c34a9`
- EXP-3405: `b0edb47e1c87f25ab9c45d14ee8fa0380eec1a6a99ca3a5a055148d81556c860`
- EXP-3405v2: `994e3cb0ea6f2e3d4cde11297f1c57c219436eea555b3dcbd86ff12a20af0575`
- Agenda `RUN34_AGENDA_REFRAMED.md`: `d760260e394037de6b0de6b4cd00e141f5bc91c4dd447b5492c44581e0a8b869`
- Frozen `recount.py` (`swarm/run19/w-rec19/recount.py`): `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`
- v-rec34 re-derivation script `swarm/run34/w-rec34/vrec34_rederive.py`: `d717370f94f295993b417953abd962de88c66f64c6a60de3867363c1de6962a9` (conda Python 3.11.16 + NumPy 2.4.6, heavy lock, `ulimit -v 4194304`; 106/107 checks PASS, exit 1 on the single R1 FAIL)

## Rulings R34-1..R34-8 (adjudication)

- **R34-1 (D-34b KILL, C/F3/I1 as a negative result).** Spearman $\rho(a,w)$ = 0.000346, Pearson 0.0325, mean joint = 2.0/4 per-null [2,2] on s36_j3 — the frozen rule fires KILL ($|\rho| \le 0.1$ and joint $\le 2.5$). The joint pattern is null-seed-dependent: null 2902 passes $q$ 484/91, null 2903 passes $q$ 16/559 (disjoint — the doublet flips with the null seed), so there is no stable pattern to explain — the WHY as stated dissolves. $D$ = 0.017149, $C_3$ = 0.4201, $N_D$ = 13.63 on s36_j3. Control PASS (filed D-33b values reproduce within 1e-9 relative, max rel diff 2.02e-16; desk agreement 0.0 on all four cases — the 1% gate satisfied in-run; the gate reads the filed JSONs' full-precision values, not the EXP's rounded text, whose rel diffs vs the rounded text reach 5.96e-06 and are filed alongside). Checker 30/30 PASS (system Python 3.12.3). Negative control d34b-negctrl (permuted modes, packet building 2026-12-08 13:03:20 UTC) swaps exactly ($D$ = -0.276987, $\rho(b,w)$ = 0.8151, joint 0.0/4 — the target's s36_j4 numbers). PS-R34-1 CONFIRMED (global tracking refuted); PS-R34-2 CONFIRMED (joint pattern 2/4 per null with the doublet flipping; the null-2902 $w$-leg margin is a 0.12% near-miss, NOT "float dust" — the count is robust because the $b$ leg fails decisively, ratio 2.376); PS-R34-3 CONFIRMED (decile contrasts unstable, 2247.4 vs 0.324, not a verdict leg; $D_{check}$ is a tautology, not evidence, and is cited nowhere); PS-R34-4 CONFIRMED (MET dead as frozen, $\rho$ 0.0003 < 0.5, joint 2.0 < 4.0, both KILL legs populated on-channel); PS-R34-12 CONFIRMED (the verdict is "desk arithmetic reproduced in-run", not an independent confirmation — the deterministic lane cannot refute the desk prediction as frozen). Next attack: a statistic separating the two doublets themselves.
- **R34-2 (D-34c NOTDONE, no grade).** The single-mode control FAILED on two of its four pass criteria: mode-4 eig = 0.7366 vs target 0.02033 (rel diff 35.2, bar 1%) and returned residual mode 4 = 4.757 > $10^{-6}$ (Gram max offdiag 4.22e-15 < 1e-6, exit 0, 2 singles). EXP-3403: "returned residual < 1e-6 or NOTDONE (harness unvalidated)" — the harness is unvalidated and the target (maxiter 1200, tol $10^{-10}$, $M$ = None, seed 14041) was NOT launched. No grade without a passing control. The failure mode is NEW, not a reproduction: $M = \mathrm{None}$ never converges — both singles maxiter-exit at 400 with best accuracies 4.658/4.757 at iteration 401 (the final iterate); the first single returns eigval 0.7204 instead of assembled mode 1 (-8.93e-10) and the second 0.7366 instead of mode 4 (0.02033). The seed-change guard did NOT fire (returned residual 4.757 ≠ the prior control's 1.6132390868199008e-06): the fresh seed 14041 genuinely changed the trajectory, so this is a fresh-starts test, not a reproduction. The price gate PASSES (measured true-count rate 0.5865 s/iter — 800 true iterations / 469.2 s; projection 1437.6 s ≤ 7200 s) but is moot — the control is the harness validation, and it failed. Checker 46/46 PASS at close (system Python 3.12.3), 47/47 PASS after the v-rec34 R1 checker extension (see the R1 section below). This is NOT presented as a stagnation finding: the control observation is a single-mode control observation, and no verdict is drawn from it. PS-R32-8 stays PARKED. **Record correction 32:** EXP-3403's "line 324" seed citation is wrong — the even seed is at line 320 of the filed `d33c_target.py` and line 324 is the `for parity...` loop; the staged edit was made by content (14031 → 14041, unique string) and grep-verified (line 320 reads 14041, no 14031 remains, 14032 untouched, M=None at lines 403/435). The frozen VALUE 14041 is unchanged — a record correction, not a loosening or a re-freeze. Next attack: a different eigensolver (EXP-3403 §(e)) — the run-35 reframe names it from the installed tools (candidates: `scipy.sparse.linalg.eigsh` / ARPACK on the same operators, or a LOBPCG variant with a different initial subspace).
- **R34-3 (E-34b NOTDONE, no grade).** The exact-arithmetic route NOTDONEs on evaluation failure (EXP-3405v2 degenerate branch), not KILL. The v2 `-P 1` chunk returns the rational parametrization (degree 277, param_var b3, $w$ == the filed univariate up to scalar 1, $w'$ == derivative exactly) in 3.81 s; flint isolates all 277 roots in 2.9 s (maxprec 512, max radius 1.97e-11); the reference gate passes ($b_3$ nearest-root dists 5.33e-27 / 1.81e-31, both < 1e-6). But the parametrization evaluation at the 277 roots yields only 54 distinct FINITE full-coordinate points: 223 are NaN in the 7 parametrized coordinates (the acb ball evaluation of $w'(t)$ loses all precision at those roots — 283-digit coefficients, catastrophic cancellation, $w'$ ball radius inf, so $-L_i/(c_i w')$ has a NaN midpoint; $b_3$ itself is finite). The EXP degenerate branch fires NOTDONE (evaluation failure): KILL requires all 277 placed with an extremal unmatched, and only 54 were placed. The first `e34b_roots.py` run filed KILL on a hardcoded `N_placed = 277` (R34-F-1029: finiteness never checked, its own filed `min_pairwise_separation = nan` unexamined); the diagnostic caught it, the driver was fixed, and the deterministic re-run filed NOTDONE with all other numbers reproducing exactly — the v1 KILL files are preserved (`e34b_result_v1_KILL.json`, `e34b_roots_result_v1_KILL.json`). The extremal near-misses stand (y135 1.03e-05, y221 4.6e-06, args 19/20, second-nearest 3.5e5) — consistent with evaluation precision loss, not extremal absence. Checker 50/50 PASS (conda Python 3.11.16 + flint, full re-derivation from the filed msolve outputs). Next attack: a precision analysis of the parametrization evaluation at the extremal roots (which coordinate loses precision, and whether higher evaluation precision — e.g. midpoint evaluation at higher working precision, or exact rational evaluation at the isolated roots — recovers finite values and the match).
- **R34-4 (EXP-3405 v2 + record corrections).** EXP-3405v2 is a neutral re-freeze, issued 2026-12-08 ~12:53 UTC BEFORE the target ran, dropping ONLY `-g 2` from the line-21 invocation (`msolve -f e26b_R.ms -P 1`). Neutrality is shown, not asserted: (1) the v1 invocation was RUN in-run exactly as frozen and returned `OK_GB_ONLY` (GB 105, staircase degree 277, wall 2.2 s, peak 29.4 MB, no parametrization section); (2) the run-30 precedent on the same input/binary/flags likewise produced a GB-only file; (3) a toy probe on the same msolve 0.9.5 binary shows `-P 2`/`-P 1` alone return a parametrization while `-g 2 -P 1` returns GB only; (4) the msolve v0.5.0 tutorial §6: `-P 1` returns parametrization + real solutions, `-g` requests GB output. Hence `-g` SUPPRESSES the `-P` output in msolve 0.9.5 (R34-F-1028) — v1's invocation could not return a parametrization as written. No verdict threshold, gate, cap, or seed moves; the v2 invocation is the same computation with the parametrization section printed. R34-F-1027: the EXP-3402 annex shas for `desk34b_why_result.json` / `desk34b_joint_result.json` are the pre-finalize forms (`finalize_freeze.py` rewrote them 12:30:50 UTC, after the annex shas were computed but before the EXPs landed); proven by reconstructing the pre-finalize form and matching the annex shas exactly — a reframe record defect that does not block the lanes. R34-F-1030: the recount's first run read the stale 2026-11-12 original inventory (74/62/8/0/4); the current inventory is the IRH repo programme copy — the re-run against it gives 90/45/27/14/4, diff-identical to run 33. The rounded-text gate reading (R34-1) and the checker string-count bug (R34-F-1031: `-g 2` count asserted 2, then 3; actual 5) are recorded in the lessons.
- **R34-5 (cut lanes, carried as record).** D-34a CUT (no mechanism candidate; the mechanism question stays open — a new statistic idea is needed before a lane can be frozen). A-34a CUT (execution is a queued loosening question). Carried CORRECTED expected table: ball 1 8.397e-11, ball 0 1.163e-10; headrooms 84×/116×; $B=10^6$ Dirichlet-typical for both. PS-R27-12b stays CLOSED-unaffordable (no component-list lane); PS-R18-4 SETTLED as blocked-by-closure; AM-PENDING-R23-1 still QUEUED. Queued loosening questions needing Brandon's word: $H$ 1% gate removal, E-29a probe execution, A-34a $B=10^5$ CF test execution, D-30b gate/threshold re-freeze, the two run-16 rule-loosening amendments, pattern-seeker quick-check allowance (1→10 CPU-min, 1→4 GB).
- **R34-6 (recount).** 90 total / 45 open / 27 closed / 14 closed-scoped / 4 non-gap — UNCHANGED (twenty-first straight run unmoved). Verified by a fresh run of the frozen recount (`adj/recount_run34.txt`, exit 0) against the IRH repo programme inventory, group lines diff-identical to run 33 apart from the header label. No lane claims a gap closed: D-34b KILLs a mechanism within G-D3, D-34c NOTDONEs, E-34b NOTDONEs — none names a gap-closure condition from the ledger. G-D3 stays open; G-E5 stays open.
- **R34-7 (pattern-seeker).** All 12 propositions disposed (12 register, 0 park, 0 kill) in `coord/PROPOSITIONS.md` and `coord/PS_ANSWERS.md`, filled AFTER the checkers landed. PS-R34-7 (BLOCKING) was verified TRUE by the coordinator from the filed target file and resolved by content edit + grep before the D-34c control ran (record correction 32). PS-R34-5/6/9 record the D-34c outcome (real $M = \mathrm{None}$ call that never converges; fresh seed genuinely tested; PS-R32-8 stays PARKED). PS-R34-10/11 record the E-34b outcome (genuine $b_3$ identification; `-P` route real; v1 invocation defect corrected by EXP-3405v2). Verification `ps34_verify.py`, 94/94 checks passed in 61.5 s.
- **R34-8 (desk predictions).** D-34b desk predicted KILL → KILL; D-34c desk predicted OPEN (weak prior leans NOTDONE) → NOTDONE; E-34b desk predicted MET → NOTDONE (evaluation failure — the desk's $b_3$-channel prediction held, but the full-coordinate MET was live-but-undemonstrated and the lane NOTDONE'd before a MET/KILL could be read, so the MET prediction is NOT confirmed). Two of three desk predictions agree with the outcomes — but D-34b was unfalsifiable as frozen (deterministic recomputation), so its agreement is "desk arithmetic reproduced in-run", not independent confirmation. The desk arithmetic errors found by the pattern-seeker (EXP-3403's "line 324" seed citation; the D-31c tol read path, `control.tol` not top-level `tol`; the null-2902 $w$-leg "float dust" wording) are corrected in the record and do not change any desk prediction's direction.

## v-rec34 R1 fix (applied by the parent at merge time, 2026-12-08 ~13:19–13:21 UTC)

v-rec34 ruling 11e FAIL (narrow): one in-run result JSON lacked all
four freeze fields — `swarm/run34/w-gd3/d34c/hess_ctrl34c/d26c_tol7_result.json`,
written by the D-34c control solve at 12:50:40 UTC
(`d34c_ctrl_solve.log`: "RESULT d26c_tol7_result.json written
(blocks=even)"). The D-34c checker's `control_freeze_fields_filed`
check covered only `d34c_ctrl_result.json`, so the harness-written
file escaped it. No verdict depends on this file's contents — the
control verdict is read from `d34c_ctrl_result.json`, which is fully
frozen. v-rec34 R1 explicitly sanctions backfill for this file
("backfill the four fields into the named file, or record the file as
a harness-internal artifact with an explicit exemption from the
freeze-fields rule — either way filed in the run-34 record, not
silently").

Applied as follows (fix script `swarm/run34/coord/r1_fix_d26c_tol7.py`,
filed in the run tree):
1. Backfilled the four fields into `d26c_tol7_result.json` with the
   values taken VERBATIM from `d34c_ctrl_result.json` (same run, same
   producer environment): `freeze_sha256` = EXP-3403 sha
   `acbeac90c7600160524ee1846b170740a02bd0231e72a9b730e4c1f25d4c34a9`,
   `freeze_utc` = "2026-12-08 12:31 UTC", `git_sha` = `78b62aa`,
   `versions` = `{"python": "3.11.16"}`. Original file sha256
   `6ee29e10a5327d56f273af87c3c4c6933b7277b2abce45c183c4a003eaf3d138`;
   new file sha256
   `898c221bbc1f37b53f07f0264a086a2d4e02a9ed92613da877106e351f48c45a`;
   **content-minus-fields verified byte-identical before/after** (the
   script asserts deep equality of the stripped content and prints
   both shas). No computed value changed.
2. **Versions discrepancy (disclosed):** v-rec34's R1 text says
   "versions = conda Python 3.11.16 / NumPy / SciPy as recorded in
   `d34c_ctrl_result.json`" — but the filed `d34c_ctrl_result.json`
   records `versions` = `{"python": "3.11.16"}` only. The backfill
   stamps exactly what the sibling records; no NumPy/SciPy version
   was invented.
3. **Re-run route considered and rejected (disclosed):** the producer
   is the ~700 s control solve (`d34c_target.py` run in control mode),
   which also writes 212 MB of binary checkpoint/eigvec artifacts
   (`ckpt_even_nodrop.npz`, `d22a_eigvec_even_cluster.npy`). A re-run
   would rewrite filed evidence for zero informational gain — the four
   fields are provenance metadata, not computed values — and v-rec34
   explicitly sanctions backfill. The run-33 precedent (re-run the
   producers) applied there because those producers were cheap
   checkers/negctrls/desk staging; it does not apply to a 700 s solve
   with 212 MB of binary side artifacts.
4. Extended the D-34c checker (R1 second leg): `d34c_chk.py` gains a
   `harness_result_freeze_fields_filed` check loading
   `hess_ctrl34c/d26c_tol7_result.json` and verifying all four fields,
   so a harness-written result file cannot escape the check again.
   Checker re-run under system Python 3.12.3: exit 0, **47/47 PASS**
   (was 46/46 at close); the other 46 checks are identical to the
   pre-fix run (verified by direct comparison of the check lists).
   Pre-fix checker log/result shas (for the record):
   `d34c_chk.log` `7dbae61e1e91006366faf559f34275551a448395e5545f5f56e89db0891ef549`,
   `d34c_chk_result.json` `7899ab91a08e3bb2e34d56d2a0283868373252a4d61edf6956925ae3fef4a40b`.
5. Re-ran `check_record.py` independently on all three packets after
   the fix: D-3402a rc=0, D-3403a rc=0, D-3405a rc=0.
6. Sweep verification after the fix: every result JSON in the run-34
   tree now carries all four freeze fields EXCEPT
   `w-gd3/d34c/full/P2_N48_m6_s13.json` — the pre-run staged prior-run
   input (mtime 11:15 UTC), correctly excluded per v-rec34 T4, not a
   failure. No verdict, grade, or number changed.

## v-rec34 findings T1–T8 (observations, no fix required)

- **T1:** the tool-log header ("Every exec call") covers the
  coordinator phase only; reframe-phase failures are disclosed in the
  agenda, not the tool log.
- **T2:** failed-run logs are overwritten by re-runs at the same path;
  failures themselves are recorded in tool_log/report/adjudication.
- **T3:** `review.json` / `prov_*.json` packet files carry no freeze
  fields (outside 11e scope as written).
- **T4:** staged pre-run input `d34c/full/P2_N48_m6_s13.json` (11:15
  UTC) also lacks freeze fields — expected, not a failure.
- **T5:** `d34c_ctrl.py` exits 1 on CONTROL FAIL (inner solve rc=0);
  correctly logged.
- **T6:** desk-check first run (26/27) has no separate log; recorded
  in tool_log/report/adjudication.
- **T7:** `ps34_verify.py` ran 12:38 UTC (94/94) before the checkers —
  it verifies proposition structure, not dispositions, which were
  filled after.
- **T8:** no restart during run 34 (boot ~12:00 UTC; uptime 1:18 at
  13:17 UTC).

## v-rec34 rulings 11a–11j (one line each)

- **11a D-34b KILL stands — PASS.** Re-derived from the filed eigvecs
  with own code: $\rho$ = 0.000346023911787605, Pearson
  0.0325081761453147, $D$ = 0.0171491021899633, $C_3$ =
  0.420066383440182, $N_D$ = 13.6320145011713 (all exact vs filed),
  joint 2.0/4 [2,2], passing $q$ {91,484} vs {16,559} (disjoint flip);
  control rel diff 2.02e-16, desk agreement 0.0; negctrl disclosed in
  the blemish with 13:03:20 UTC timing and swaps exactly.
- **11b D-34c NOTDONE stands — PASS.** Control failed as claimed (eig
  rel diff 35.2, $r_4$ = 4.757 > 1e-6, both singles maxiter-exit, best
  acc 4.658/4.757 at iter 401); guard did not fire ($r_4$ 4.757 ≠ prior
  1.6132390868199008e-06 from run-33 `desk33c_ctrl_result.json`);
  target never launched; price gate 1437.6 s rechecks.
- **11c E-34b NOTDONE stands — PASS.** Filed diag gives 54 finite +
  223 nonfinite = 277 ($w'$ ball radius inf); RUR deg 277/b3/scalar
  1/$w'$ = deriv, v2 wall 3.81 s, reference gate 5.33e-27/1.81e-31;
  v1 KILL files preserved and the re-run differs only in expected
  keys; v1 KILL is presented nowhere as the verdict.
- **11d EXP-3405v2 re-freeze — PASS.** Issued 12:53:24 UTC before the
  target (12:53:40); only change drops `-g 2`; count is 5, all about
  v1; neutrality showing present (in-run OK_GB_ONLY, run-30 precedent,
  toy probe, tutorial).
- **11e Freeze fields — FAIL (narrow, R1).** All lane/checker/negctrl/
  desk-check JSONs carry the four fields; one in-run file does not
  (see the R1 section above). Fixed at merge.
- **11f PS-R24-9 desk check — PASS.** 28/28, filed 12:34:57 UTC before
  the first heavy job (12:37:12); argues from the same channel; first
  run 26/27 (rounded text) corrected and re-run before any heavy job.
- **11g Tool log — PASS.** All listed failed execs present; no failed
  exec in the coordinator's logs is missing.
- **11h Checker logs — PASS.** d34b_chk.log 30/30, d34c_chk.log 46/46
  (47/47 after the R1 extension), e34b_chk.log 50/50, negctrl log
  with done-sentinel all exist.
- **11i Dispositions — PASS.** 12/12 register in both PROPOSITIONS.md
  and PS_ANSWERS.md, zero PENDING, no park/kill; both filled after the
  checkers (13:05:56 / 13:06:16 UTC vs last checker 12:57:53).
- **11j Reframe-agent death — PASS.** Agenda records the first agent
  dying on context overflow before filing anything; earliest run-34
  file 12:18:59 UTC (after 12:16); rescue reframe complete and frozen
  (agenda sha verified, all four EXP shas verified).
- **Run-34 specifics — all PASS:** F-1027 (both pre-finalize desk
  JSONs reconstructed, matched annex shas 1c69ee97…/80799365…
  exactly); F-1029 (deterministic re-run, only expected keys differ);
  F-1030 (stale first run discarded; recount diff vs run 33 is
  header-only); F-1031 (`-g 2` count is 5, counted); PS-R34-7 (line
  320 = even 14041, line 324 = loop, 14032 untouched, M=None at
  403/435); STATE.md NOT READY + next-run R34-F-1032/R34-S-584;
  lessons each exactly once as entries; recount 90/45/27/14/4
  unchanged; narrowings clean ("local optimum" absent; "stagnation"
  once, as the disclaimer); no run-20–33 file modified after the
  run-33 merge.

## Dispositions (pattern-seeker PS-R34-1..12)

12 register, 0 park, 0 kill, in both `coord/PROPOSITIONS.md` and
`coord/PS_ANSWERS.md` (filled after the checkers landed). PS-R34-7 was
the only BLOCKING item (EXP-3403 wrong seed line — verified TRUE by
the parent from the filed target file before forwarding, resolved by
content edit + grep before the D-34c control ran). PS-R32-8 stays
PARKED (D-34c control failed again, on a new failure mode — the
$ M = \mathrm{None}$ non-convergence — not on the bit-identical
reproduction). No proposition was re-opened as a lane.

## Record corrections carried (reframe, 26–32)

26: $H_{99}$ n99-driven; j2 least seed-stable (cos 0.0293, top-10
overlap 2/10). 27: joint pattern null-seed-dependent; global tracking
refuted ($\rho(a,w)$ = 0.0003). 28: lobpcg M default None; solve seeds
are parity seeds 14031/14032 (`default_rng(1403)` is the random
baseline only). 29: extremal $b_3$ real/large; leading coefficient 283
digits; univariate irreducible (run-30 "nfactors=2" does not split
it); flint default-precision `roots()` fails, maxprec=512 works in
2.8 s; mpmath dps=60 fails. 30: rate phrasing carried ("684.7 s / 800
true iterations = 0.855875 s/iter"). 31: four desk-script defects
found and fixed in the reframe (wrong result key in desk34c v1;
`float()` OverflowError on 283-digit ints in desk34e v1; flint
`factor()` tuple mis-parse + mpmath NoConvergence in roots2;
tautological `D_check` in desk34b_why — genuine check is the exact
$D$ reproduction). 32: EXP-3403's "line 324" seed citation is wrong
(even seed at line 320; line 324 is the `for parity...` loop); the
frozen VALUE 14041 is unchanged.

## Standing narrowings (not violated in this run)

- The D-27c fit is never called a "local optimum" anywhere in the
  run-34 record (v-rec34 grep: absent).
- The D-30c KILL is presented as the returned-residual fact only; the
  D-31c KILL as $r_1$ in-band on mode 4's own single-mode trajectory
  only. Neither is presented as a stagnation finding.
- The D-32c/D-33c control observation is not presented as a stagnation
  finding. The D-34c control observation is a single-mode control
  observation only ("stagnation" occurs once in the run-34 record, as
  the disclaimer).
- Priced-infeasible KILL carries NO grade; the E-34b evaluation
  failure is NOTDONE, not KILL, per the EXP degenerate branch.
- No run-20–33 file was modified after the run-33 merge (v-rec34
  verified by mtime; the only post-merge modification to a run-34 file
  is the R1 fix above, which touches run-34 files only).

## Failed-exec accounting (complete)

Coordinator (all in `coord/tool_log.md`, verified by v-rec34 11g):
verify_inputs first run exit 1 (R34-F-1027, stale-annex desk shas —
cause proven, handled); desk-check first run 26/27 (rounded-text
0.017149 vs filed full precision) — re-run 28/28 before any heavy
job; d34b_target first two runs exit 1 (log flush-kwarg bugs) —
fixed; d34b_chk first run 28/30 (flip check + rounded-text threshold)
— fixed, 30/30; exploratory `python3 -c` exit 1 (assumed all
`solution` lists non-None) — corrected to `distinct_solutions`;
d34c_chk first run 44/46 (eig-rel reference + "0.7204" vs "0.720391")
— fixed, 46/46 (47/47 after the R1 extension); e34b_chk first three
runs 49/50 (guessed `-g 2` counts 2, then 3; actual 5 — R34-F-1031)
— fixed, 50/50; E-34b v1 KILL (R34-F-1029) — corrected to NOTDONE,
v1 files preserved; recount first run read the stale inventory
(74/62/8/0/4) — discarded, re-run correct (R34-F-1030); d34b tables
probe exit 1 (TypeError on `_mean` keys) — corrected. Skeletons built
at packet-building time, not pre-run (disclosed). D-34c target never
launched (by design). `d34c_ctrl.py` exits 1 on CONTROL FAIL (inner
solve rc=0) — expected, correctly logged (v-rec34 T5).

Reframe agent (rescue reframe; first agent died on context overflow
2026-12-08 12:15:37 UTC and filed NOTHING — verified from the tree):
`desk34e_route.py` v1 exit 1 (`OverflowError: int too large to convert
to float` on 283-digit ints) — fixed by true-division scaling, re-run
exit 0; `desk34c_lever.py` v1 ran exit 0 but produced a wrong (None)
C4 value (wrong key `ctrl['r1']`) — caught on read-back, fixed,
re-run exit 0; `desk34e_roots2.py` exit 0 with both probes failing
inside the script (F1 AttributeError; F2 mpmath NoConvergence,
227.6 s) — filed as failed probes, superseded by
`desk34e_roots3.py` (exit 0). No other failed execs in the reframe.

Pattern-seeker: one failed exec in its verify run — the numpy-roots
path hit the same 283-digit `float()` OverflowError the desk hit in
v1; fixed with true-division scaling, re-ran to exit 0 (94/94). One
script bug of its own (a margin check firing for the j4 case as well
as j3; guarded to j3 only) fixed before the final run.

v-rec34's own: first re-derivation run exited 1 on a `KeyError` (its
script read the prior guard value from the wrong level of run-33
`desk33c_ctrl_result.json` — top level instead of
`plateau.returned_resid`); fixed, re-ran to 106/107.

Parent's R1 fix (this merge): zero failed execs — backfill script
rc=0, checker re-run rc=0 (47/47), `check_record.py` rc=0 on all
three packets, freeze-fields sweep rc=0.

## Run-35 registrations (from the adjudication)

- D-34b: a statistic separating the two doublets themselves.
- D-34c: a different eigensolver (run-35 reframe names it from the
  installed tools).
- E-34b: a precision analysis of the parametrization evaluation at the
  extremal roots.
- D-34a: NONE frozen (mechanism question stays open).
- Cut lanes carried as record: A-34a, E-29a probe, D-30b gate/threshold
  re-freeze. Queued loosening questions needing Brandon's word: $H$
  1% gate removal, E-29a probe execution, A-34a $B=10^5$ CF test
  execution, D-30b gate/threshold re-freeze, two run-16 rule-loosening
  amendments, pattern-seeker quick-check allowance.
- Run-35 lesson prefix: R35-F-1032 / R35-S-584 (next run starts at
  R35-F-… / R35-S-… once run 35 assigns its lessons). Run-35 process
  requirement (carried from v-rec33 R1, run-34 R1): EVERY result JSON,
  including auxiliary/control AND harness-written files, must carry
  `freeze_sha256`, `freeze_utc`, `git_sha`, `versions` at FIRST RUN;
  the coordinator's `verify_inputs` and the lane checkers must cover
  harness-written files too.

## Merge

Branch `run34/record-end` (cut from main `78b62aa`) merged --no-ff to
main after v-rec34 CONDITIONAL GO and the R1 fix above. No backup
built (the main chat handles backups after the close summary is
delivered).
