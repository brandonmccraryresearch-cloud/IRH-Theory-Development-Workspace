# RECORD_FIXES_run35.md — IRH run 35 end-of-run record

Branch `run35/record-end`, cut from main `83cfb5b` (the run-34 merge).
Adjudicated run-35 rulings: `swarm/run35/adj/ADJUDICATION.md`
(sha256 `9c09cc1dbcc18dbbe1e1c85164065d3b06088ceefab16f06cf9690411959331b`).
Record verification: `swarm/run35/w-rec35/Vrec35_REPORT.md`
(self-sha, verifier-stated, of all lines above the hash line:
`1ccae674727416b615cca850eaf8093f56d7e7c836b6bb621fb8fd000d404a4a`;
file sha256
`0b21b5263255c211f910886c0d50be7b9e74f047330e97dbc076d49f059b0cf8`)
— CONDITIONAL GO: three parent-side record fixes (R1–R3), no blocking
finding, no verdict changes; merge proceeds on the fixed record.
Close report: `research/vertex-ai-run/RUN35_REPORT.md`
(sha256 `4307676b5040d49ebfd877aed9550327f5010d23634a17df7c52e4819c2146f8`).
Pattern-seeker dispositions: `swarm/run35/coord/PS_ANSWERS.md`
(sha256 `7a4a0f7b0be452d12ac1fc6697ef067531732449797a6247749d6b9e9871c83e`).
Recount: `swarm/run35/coord/recount35.log`
(sha256 `93b2ba21711965acca46be7640d016c0b0dcced22c93aadf03db26e47991714a`).
Review packets: `swarm/run35/w-gd3/review_D-3501a/review.json`,
`swarm/run35/w-gd3/review_D-3502a/review.json`,
`swarm/run35/w-ge5/review_D-3503a/review.json`
(3 packets PASS `check_record.py`; D-3501a and D-3502a are skeletons
only — outcome inconclusive, grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only. **Run 35
was closed by a single coordinator** (single operator, depth 2; no
rescue needed — the coordinator completed with a final answer).
**LOST: no lane verdict depends on lost material.** A machine restart
fell ~13:54 UTC during the run (boot ~13:54 UTC; uptime 1:02 at the
14:56 UTC close) — it killed the D-35b control mid-eigsh (SIGTERM,
547 s in, no result produced); the control was relaunched as the same
frozen control after symlink restore + version re-verification, and no
partial result from the killed attempt is filed as evidence (v-rec35
T6: the first attempt's log was overwritten by the relaunch `tee` to
the same file; the kill is evidenced only by `tool_log.md` plus the
staged files' pre-restart mtimes and sha).
**Single-operator caveat (every grade):** the run-35 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-35 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 83cfb5b | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run35/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Twenty-second consecutive run with the count unmoved; runs
14–35 have closed zero gaps. One claim graded at C/F3/I1 (D-3503a
MET, precision verdict only); two NOTDONE with no grade (D-3501a,
D-3502a). No claim upgraded to B/F2 this run (single-operator cap).
The recount output is diff-identical to run 34 apart from the header
label (verified by `diff`; v-rec35 re-verified).

## Re-verified shas (v-rec35, re-hashed by the verifier)

- EXP-3501: `d0defc5446eca81305c26eca45fcb39317f9c3349ffbc2f4c04aba40f709cc0f`
- EXP-3502: `d52b3317dcd2d992c00e5ec0df097e70cff417e8e1f03f03070e6b15e6cc43fe`
- EXP-3503: `95a53e9e2d0d66e06af7b9c4eeea252b2c533600777f9d36e749c8ba3a807d38`
- Agenda `RUN35_AGENDA_REFRAMED.md`: `f3931ed5cb22c9cc95c1cb498464cff3bb11eb1332fc684e2dca2fc108111a9e`
- Frozen `recount.py` (`swarm/run19/w-rec19/recount.py`): `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`
- v-rec35 re-derivation script `swarm/run35/w-rec35/vrec35_rederive.py`: `8137f392fc15556d0b71114964e6ebfb0f4671cfaf1099722776fee73bbfacb2` (conda Python 3.11.16, exit 0, 177/177 checks PASS; no desk/lane script imported; D-35a recomputed from the filed eigvecs with the verifier's own driver, E-35b re-derived with its own RUR parser + acb + mpmath)

## Rulings R35-1..R35-8 (adjudication)

- **R35-1 (D-35a NOTDONE, no grade).** The per-doublet separation
  splits as desk predicted: $C$ = 1.7610/0.3392, ratio 5.191, on
  s36_j3 — direction-stable, strength-unstable — so the frozen rule
  reads NOTDONE (split). The control PASSES (filed D-33b values
  reproduce within 1e-9 relative: $D$ max rel diff 2.02e-16, $C_3$
  0.0, $N_D$ 0.0); wall 68.1 s, peak RSS 1434.2 MB. Checker 42/42
  PASS (system Python 3.12.3). In-run settling: $C-(dW+dB)$ =
  2.2e-16/1.1e-16 (PS-R35-3 identity holds); the lane's control
  checked all three gate quantities, the desk only $D$ (PS-R35-4).
  PS-R35-1 CONFIRMED: the desk numbers recompute exactly and the
  frozen bars sit as the EXP states. PS-R35-2: the EXP's PS-R24-9
  reachability claim is REFUTED as applied to this lane — neither MET
  nor KILL could fire in-run and the control gate predetermined
  NOTDONE, so the lane is a confirmation, not a branch test. This is
  NOT presented as a stagnation finding. Next attack (EXP-3501 §(e)):
  if NOTDONE on the split — a null-seed-invariant signature (per-null
  separation, or the $a_q$-channel separation with a non-circularity
  control).
- **R35-2 (D-35b NOTDONE, no grade).** The eigsh control FAILED: one
  eigsh call (k=4, which='SA', tol 1e-10, maxiter 400, v0 =
  `default_rng(14041)` + $P$ projection) raised ArpackNoConvergence
  with ZERO partial eigenvalues after 6421 counted matvecs / 2995.2 s
  eigsh wall (control wall 3011.1 s, peak RSS 1740.3 MB) — the
  near-zero cluster (gaps ~1e-9) defeats ARPACK at tol 1e-10 within
  maxiter 400; the harness then crashed with `IndexError` at
  `d35b_target.py:548` (`w[0]` on an empty array) before writing
  `hess_ctrl35b/d26c_tol7_result.json` (R35-F-1039), so the R1
  backfill had nothing to backfill (N/A, not a failure). Per
  EXP-3502, no grade without a passing control: the target (maxiter
  1200) was NOT launched and no $r_1$ was measured, so the D-31c KILL
  stands (its NOTDONE-gap attack was not triggered). The price gate
  would FAIL on the correct per-iteration projection (~9,000 s > the
  7,200 s cap; R35-F-1036 — the decide script's per-matvec-rate ×
  maxiter formula understates ~16×), but it is moot — the control is
  the harness validation, and it failed. Checker 10/10 PASS (system
  Python 3.12.3) on the NOTDONE record via the solve-failed early
  branch. This is NOT presented as a stagnation finding: the control
  observation is a single-mode control observation, and no verdict is
  drawn from it. PS-R32-8 stays PARKED. **Record correction 34:**
  EXP-3502's "$v_0$ exactly as the LOBPCG $X_0$" is false — the LOBPCG
  singles ran at seeds 14141/14142 (si=1) with the projection, and
  the desk's $v_0$ used seed 14041 with mean-subtraction only and no
  projection; the staged $v_0$ matches the EXP's stated construction
  (seed 14041 + $P$ projection, verified by content) and is NOT the
  LOBPCG singles' start. The first control launch was killed by a
  machine restart at ~13:54 UTC (SIGTERM, 547 s in, no result
  produced) and relaunched as the same frozen control — a restart
  kill is NOTDONE, never a result, but no verdict existed to record,
  so the relaunch is the same frozen control, not a re-freeze.
  PS-R35-7 PARKED: whether 0.02033 is among the four smallest
  eigenvalues was never tested (no spectrum was returned). Next
  attack (EXP-3502 §(e)): a LOBPCG variant with a different initial
  subspace, or shift-invert eigsh with sigma near 0.02 (priced
  separately).
- **R35-3 (E-35b MET, C/F3/I1 as a precision verdict only; G-E5 stays
  open).** The control PASSES (filed-precision reproduction: 54
  finite points, y135 1.03e-05 at arg 19, y221 4.6e-06 at arg 20) and
  the reference gate PASSES ($b_3$ nearest-root dists 5.33e-27 /
  1.81e-31); Q1 re-filed in-run (worst coord a6 on both extremals;
  135 radii 2.65e-10..2.61e-05; 221 $|w'|$ 3.4763070324e+2098). The
  acb ladder gives $N$ = 126 at prec 128 and $N$ = 128 at prec 512 (>
  54), both extremals matched $\le 10^{-6}$ unique at the top rung
  (y135 1.14e-26, y221 3.87e-31; full-precision errors 3.91e-10/
  4.25e-10; second dist 3.51e+05); 74 recovered args (max arg 276),
  149 still nonfinite; the mpmath dps-120 second route agrees
  (1.09e-07/9.31e-08), NaN sample 5/5. Wall 4.2 s, peak RSS 58.2 MB.
  The frozen rule fires MET: precision recovers the match; the E-34b
  NOTDONE resolves. Checker 54/54 PASS twice — in-lane under conda
  Python 3.11.16 + flint, and re-executed during packet building
  under a venv from system Python 3.12.3 with pip-installed
  python-flint 0.8.0 (a separate binary, as the certificate route
  requires). Negative control e35b-negctrl (references exchanged 135
  <-> 221, packet building 2026-12-08 14:50:46–14:50:50 UTC, same
  conda binary as the ladder) gives $N$ = 54 with the matching
  following the exchanged references (135 nearest 4.6e-06 at arg 20,
  221 nearest 1.03e-05 at arg 19, neither matched) — the output
  differs under the changed input. PS-R35-9/10/11 settled in-run:
  correction 35 (Q1 radii range + 221 $|w'|$ magnitude); prec-512
  errors equal prec-128 errors, so the "margin" reading is dropped
  and the MET rests on the 128 rung for the extremal match (512 adds
  2 points to $N$); the recovered-arg stratification is filed (74
  args, max 276 — high-arg roots recovered, not only low-arg ones).
  Next attack (EXP-3503 §(e)): the full 277-count placement.
- **R35-4 (record corrections 34/35 + reframe lesson).** Correction
  34 (R35-2): the staged D-35b $v_0$ is NOT the LOBPCG singles' start
  (seeds 14141/14142 vs staged 14041; desk $v_0$ omitted the
  projection). Correction 35 (R35-3): the Q1 135 radii range is
  2.65e-10–2.61e-05 (not 1.5e-8–2.6e-5) and $|w'|$ ~3.5e2098 is the
  221 root (1.8e2093 is the 135 root only). R35-F-1032 (reframe): the
  desk's v1 Q2a max error (1.14e-26, identical across prec 128–1024)
  was a `float()`-rounding artifact — fixed to full-precision error
  balls (`val - ref_acb`) before the lane ran. All three are record
  corrections, not loosenings or re-freezes; no verdict threshold,
  gate, cap, or seed moves.
- **R35-5 (cut lanes, carried as record).** A-35a CUT (no EXP-3504 —
  the $B=10^5$ CF test is a queued loosening question, not a lane).
  D-34a NONE frozen — mechanism question stays open. Carried: E-29a
  probe execution, D-30b gate/threshold re-freeze — all queued
  loosenings needing Brandon's word. Queued loosening questions
  needing Brandon's word: $H$ 1% gate removal, E-29a probe execution,
  A-35a $B=10^5$ CF test execution, D-30b gate/threshold re-freeze,
  the two run-16 rule-loosening amendments, pattern-seeker
  quick-check allowance (1→10 CPU-min, 1→4 GB).
- **R35-6 (recount).** 90 total / 45 open / 27 closed / 14
  closed-scoped / 4 non-gap — UNCHANGED (twenty-second straight run
  unmoved). Verified by a fresh run of the frozen recount
  (`coord/recount35.log`, exit 0) against the IRH repo programme
  inventory. No lane claims a gap closed: D-35a NOTDONEs, D-35b
  NOTDONEs, E-35b METs a precision verdict only (no gap-closure
  condition from the ledger is named in EXP-3503). G-D3 stays open;
  G-E5 stays open.
- **R35-7 (pattern-seeker).** All 12 propositions disposed (11
  register, 1 park, 0 kill) in `coord/PROPOSITIONS.md` and
  `coord/PS_ANSWERS.md`, filled AFTER the checkers landed. PS-R35-5
  and PS-R35-8 (BLOCKING) were both verified TRUE by the coordinator
  from the filed sources and resolved before the D-35b control ran
  (PS-R35-5) / before the target could launch (PS-R35-8). PS-R35-7
  PARKED: no spectrum was returned, so the "matched BY VALUE"
  presupposition was never tested. Verification `ps35_verify.py`,
  126/126 checks passed (conda Python 3.11.16, exit 0).
- **R35-8 (desk predictions).** All three agree — D-35a NOTDONE →
  NOTDONE; D-35b OPEN (weak prior leans NOTDONE) → NOTDONE; E-35b
  MET → MET. Caveats: D-35a was unfalsifiable as frozen
  (deterministic recomputation), so its agreement is "desk arithmetic
  reproduced in-run", not independent confirmation; D-35b's failure
  mode is new (zero eigenvalues returned, not the prior's plateau),
  so the prior's direction agrees but its mechanism does not. The
  desk/record errors found by the pattern-seeker (the D-35b $v_0$
  equivalence, the eigsh iteration-count premise, the Q1 radii range
  and 221 $|w'|$ magnitude, the reframe `float()`-midpoint defect)
  are corrected in the record (corrections 34/35, R35-F-1032) and do
  not change any desk prediction's direction.

## v-rec35 findings R1–R3 (applied by the parent at merge time, 2026-12-08 ~15:17–15:19 UTC)

- **R1 (11h — unaccounted runtime tool failures; carried in this
  record, run-32 precedent).** Two failed tool calls from the
  coordinator's execution are recorded in the runtime but absent from
  `coord/tool_log.md`: (a) a `process.poll` failure with
  `execution_status` unknown; (b) an `exec` with exitCode 2. Neither
  matches any listed failed exec (all listed failures are exit/rc
  1). They cannot be identified from any filed record, and
  `tool_log.md` is a run-35 file that the verifier must not edit — so
  they are carried here as **unaccounted-for**, exactly as the run-32
  exitCode 2 was carried in `RECORD_FIXES_run32.md`. This does not by
  itself block the merge (run-32 precedent). No other failed exec in
  the coordinator's logs is missing from the tool log.
- **R2 (11e — price-gate note overstates; corrected in this record).**
  `d35b_result.json` `price_gate` says "Price gate FAILS on the
  measured counted-matvec rate" with `projection_s` null and
  `formula` null. The "FAILS" is produced by the None-default in
  `d35b_record.py` (`projection is None` → "FAILS"), NOT by the
  verified projection. The correct statement, filed here: **the price
  gate was never exercised** (the control failed, so the target does
  not launch and no gate reading was due — `d35b_gate_reading.md`
  was never frozen, by design); the verified prose projection is
  **8985.6 s** (per-iteration wall 7.488 s × 1200 — from 6421 counted
  matvecs / 2995.2 s eigsh wall = 0.4665 s/matvec × 16.05
  matvecs/iteration, R35-F-1036), which **would** fail the 7200 s cap
  if the gate had been exercised. The decide script
  `d35b_decide.py` (per-matvec-rate × maxiter formula, projection
  ≈575.7 s) **never ran** — it appears nowhere as an invocation in
  `tool_log.md` — and its figure understates the correct projection
  by ≈16× (8985.6/575.7 = 15.61, verified by v-rec35). The
  `d35b_result.json` file itself was NOT edited in place (a lane
  result file; re-running `d35b_record.py` would reproduce the same
  None-default note, since the decide script never ran) — the
  correction lives in this merge record, as v-rec35's R2 allows. No
  verdict depends on it (verdict NOTDONE, gate moot).
- **R3 (11i — two stale checker logs; refreshed by re-running the
  checkers).** `coord/ps_r24_9_deskcheck35.log` and
  `w-gd3/d35a/d35a_chk.log` still showed the pre-fix double-minus
  typo ("+0.7330/--0.2905") while their JSONs carried the fixed text
  ("+0.7330/-0.2905"); mtimes proved the filed logs were first-run
  logs, not the re-run logs (desk-check log 13:38:38 vs JSON
  13:38:47; d35a_chk log 13:49:57 vs checker source fix 13:50:00 and
  JSON 13:50:02). Applied by re-running both checkers with output
  capture (system Python 3.12.3, exit 0 each): desk-check **27/27
  PASS**, d35a checker **42/42 PASS**. The regenerated result JSONs
  are **byte-identical** to the filed ones (desk-check JSON sha256
  `6f4637cca41bba4739c1e40fc765fe4315913b2719f14d68ce37962cac6f497a`;
  d35a checker JSON sha256
  `fc3dfe85e1a28100abefd9dca2171122b54fbfb23cb62e48fc8d6cf6c6a1cb77` —
  same shas before and after the re-run). Both refreshed logs now
  show zero double-minus occurrences and the fixed text
  "+0.7330/-0.2905". Pre-fix log/result shas (for the record):
  desk-check log `bf48e2366e7729455521568178a43855bef41f00a49614112f98d790858e5cb6`,
  d35a_chk log `a04c2744d01b8297f435468a42c579b9cfc95cd71b61c9bce5d2e031466f05dd`.
  `check_record.py` re-run independently on all three packets after
  the fix: rc=0, rc=0, rc=0. No verdict, grade, or number changed.

## v-rec35 findings T1–T10 (observations, no fix required)

- **T1:** `d35b_ctrl_result.json` omits the load-bearing control
  numbers (`n_matvec`, `arpack_info`, `eigvals`); they live only in
  `d35b_ctrl_solve.log` and `hist_even_si1_j0.npz`, because the rc=1
  early-exit branch of `d35b_ctrl.py` writes a minimal control block.
  Three-way agreement was verified by v-rec35; no verdict impact. A
  future control-failure record should file the numbers structurally.
- **T2:** the EXP's "ARPACK converged (`info = 0`)" criterion is
  imprecise as written — `eigsh` has no info return; convergence is
  read as the caught-`ArpackNoConvergence` exception flag. The
  implementation is correct; a future EXP should state the criterion
  as the exception flag.
- **T3:** `review.json` packets carry no R1 freeze fields
  (check_record schema); provenance is carried in the `prov_*.json`
  manifests. Not a fail — R1 covers result JSONs.
- **T4:** STATE.md close timestamp 15:00 UTC vs coordinator
  completion 14:56:00 UTC — approximate timestamps, run-33 T7
  precedent, note only.
- **T5:** `~/MEMORY.md` changed on disk mid-run (14:09:33 UTC) by
  another agent/chat; outside the run tree; no run-35 file affected.
- **T6:** the first D-35b control attempt's log was overwritten by the
  relaunch (`tee` to the same file); the 547 s SIGTERM kill is
  evidenced only by `tool_log.md` plus the staged files' pre-restart
  mtimes and sha. No partial result from the killed attempt is filed
  as evidence.
- **T7:** `tool_log.md` double-logs two events with slightly different
  wording (the `e35b_ladder` first failure; `restore_symlinks.sh` at
  13:55:12). Same events, no missing event other than R1's two
  runtime failures.
- **T8:** `tool_log.md` says the desk check was "Re-run 13:41" but
  the desk-check `.py`/`.json` mtimes are 13:38:44/47 — the re-run
  evidently happened at 13:38, not 13:41. Cosmetic timestamp
  inconsistency in the tool log.
- **T9:** the double-minus typo came from the pre-fix format strings
  (`(+%.4f/+%.4f)` in the desk check, `%+.4f/+%.4f`-style in the
  D-35a checker); the current sources use the fixed forms. Covered
  by R3.
- **T10:** the desk check's reachability claim (11g) concerns
  leg-population, not target-case branchability; it predates the
  PS-R35-2 refutation and the refutation is addressed in the close
  record. No FAIL.

## v-rec35 rulings 11a–11j (one line each)

- **11a D-35a NOTDONE stands — PASS.** Verifier's $C$ =
  1.7610151841051005/0.3392490330673308, ratio 5.1909, rel diff
  $<10^{-12}$ vs desk/lane; control max rel diff 2.02e-16.
- **11b D-35b NOTDONE stands — PASS.** ArpackNoConvergence, zero
  partial eigenvalues, 6421 matvecs / 2995.2 s verified three ways
  (log, hist npz, result JSON); target not launched; no solve file;
  projection 8985.6 s > 7200 s.
- **11c E-35b MET stands (C/F3/I1, precision only) — PASS.**
  Verifier's re-derivation: prec 128 $N$=126, prec 512 $N$=128;
  extremals 1.14e-26/3.87e-31 unique; full-prec 3.91e-10/4.25e-10;
  74 recovered args (max 276); mpmath dps 120 agrees; G-E5 stays
  open.
- **11d PS-R35-5 stands — PASS.** Staged $v_0$ is seed 14041 + $P$
  by content; LOBPCG singles were 14141/14142; desk $v_0$ had no
  $P$; correction 34 filed.
- **11e PS-R35-8 stands, with R2 — PASS with R2.** Counted-matvec
  wrapper is the method used; decide.py (per-matvec formula,
  understates ~16×) never ran; gate-reading file never frozen by
  design; "info = 0" is read as the caught-exception flag.
- **11f Freeze fields — PASS.** All 11 lane result JSONs (+ 3 desk +
  desk-check) carry all four R1 fields; no harness-written D-35b
  result exists.
- **11g Desk check — PASS.** 27/27, filed 13:38:47 before the first
  heavy exec 13:39:31; same-channel legs + split + NOTDONE
  prediction; PS-R35-2 refutation addressed in the close record.
- **11h Tool log — FAIL on one item (R1).** All listed failed execs
  present, but the two runtime failures (process.poll unknown; exec
  exitCode 2) are absent from tool_log.md. Carried here as
  unaccounted-for (run-32 precedent).
- **11i Checker logs — PASS.** All logs exist: 42/42, 10/10, 54/54,
  54/54 venv; check_record rc 0 re-run by v-rec35 on all three
  packets. (Two logs were stale first-run logs — see R3, now
  refreshed.)
- **11j Dispositions — PASS.** 11 register / 1 park / 0 kill in both
  files, zero PENDING, filled 14:54 after the last checker log
  14:51:19; park justified (no spectrum returned).
- **Run-35 specifics — all PASS:** lessons R35-F-1032..1039 /
  R35-S-584..587 each exactly once, no collision/gap; recount
  90/45/27/14/4 diff-identical to run 34 apart from header; no
  run-20–34 file modified after the run-34 merge; no
  standing-narrowing violation.

## Dispositions (pattern-seeker PS-R35-1..12)

11 register, 1 park (PS-R35-7), 0 kill, in both
`coord/PROPOSITIONS.md` and `coord/PS_ANSWERS.md` (filled after the
checkers landed, 14:54 UTC vs last checker log 14:51:19). PS-R35-5 and
PS-R35-8 were the two BLOCKING items, both verified TRUE by the parent
from the filed sources before forwarding, and resolved before the
D-35b control ran (PS-R35-5) / before the target could launch
(PS-R35-8). PS-R35-7 is parked, not killed: no spectrum was returned,
so the "matched BY VALUE" presupposition was never tested. No
proposition was re-opened as a lane.

## Record corrections carried (reframe, 26–35)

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
frozen VALUE 14041 is unchanged. 33: the E-34b "w′ ball radius inf"
is a double-overflow of a finite arb radius; at roots 19/20 the loss
is partial (finite midpoints), total loss applies only to the 223 NaN
roots. 34 (this run): EXP-3502's "$v_0$ exactly as the LOBPCG $X_0$"
is false — the LOBPCG singles ran at seeds 14141/14142 (si=1) with
the projection, and the desk's $v_0$ used seed 14041 with
mean-subtraction only and no projection; the staged $v_0$ matches the
EXP's stated construction (seed 14041 + $P$ projection) and is NOT
the LOBPCG singles' start. 35 (this run): the Q1 135 radii range is
2.65e-10–2.61e-05 (not 1.5e-8–2.6e-5) and $|w'|$ ~3.5e2098 is the 221
root (1.8e2093 is the 135 root only).

## Standing narrowings (not violated in this run)

- The D-27c fit is never called a "local optimum" anywhere in the
  run-35 record (v-rec35 grep: absent).
- The D-30c KILL is presented as the returned-residual fact only; the
  D-31c KILL as $r_1$ in-band on mode 4's own single-mode trajectory
  only. Neither is presented as a stagnation finding.
- The D-32c/D-33c/D-34c control observation is not presented as a
  stagnation finding. The D-35b control observation
  (ArpackNoConvergence, zero partial eigenvalues) is a control
  observation only ("stagnation" does not appear as a finding).
- Priced-infeasible KILL carries NO grade; the D-35b price gate
  "would FAIL" is a projection, not a filed KILL — the gate was never
  exercised (see the R2 correction above).
- No run-20–34 file was modified after the run-34 merge (v-rec35
  verified by mtime; the only post-close modification to a run-35 file
  is the R3 checker re-run above, which regenerates byte-identical
  result JSONs).

## Failed-exec accounting (complete)

Coordinator (all in `coord/tool_log.md`, verified by v-rec35 11h
except the two runtime items in R1 above): d35a first run exit 1
(`log()` flush TypeError); stage_d35b + d35b_ctrl assert failures
(comment-substring matches); e35b_ladder first launch exit 1
(`e30b_ms` staging miss); first packet build BUILD_EXIT=1 (wrong desk
filename, then check_record rc=1 — fixed with venv checker +
negctrl); negctrl first launch wrong "expected" text (corrected,
re-run); check_record first invocation passed a file path instead of
the packet dir (rc 1, corrected). Restart SIGTERM ~13:54 UTC (first
D-35b control attempt, 547 s, no result) — relaunched as the same
frozen control. Skeletons built at packet-building time (disclosed).
D-35b target never launched (by design). `d35b_gate_reading.md` never
frozen (by design).

Reframe agent: `desk35e_prec.py` v1 exit 0 but reported a wrong Q2a
number (max err 1.14e-26, identical across prec 128–1024) — a
`float()`-rounding artifact, caught on read-back, fixed to
full-precision error balls, re-run exit 0 (R35-F-1032). `desk35a_sep.py`
exit 0 (79.8 s, heavy lock); `desk35c_eigsh.py` exit 0 (1.0 s);
`desk35e_prec.py` v2 exit 0 (4.4 s). No other failed execs in the
reframe.

Pattern-seeker: no failed execs; one earlier throwaway python
one-liner hit a dict-shape error on first inspection only and was
corrected in the script (no result depended on it).

v-rec35's own: first script run died on `Singular --version` hanging
on stdin (300 s timeout; fixed with stdin DEVNULL); second died on
`ast.literal_eval` of the RUR msout (not a Python literal; fixed with
its own recursive-descent parser); first full run had 4 FAILs from
bugs in its own check strings (verified against files, fixed, re-run
177/177 PASS).

Parent's R1–R3 fixes (this merge): zero failed execs — desk-check
re-run exit 0 (27/27), d35a checker re-run exit 0 (42/42),
`check_record.py` rc=0 on all three packets.

## Run-36 registrations (from the adjudication)

- D-35a: null-seed-invariant signature (per-null separation, or the
  $a_q$-channel separation with a non-circularity control).
- D-35b: LOBPCG variant with a different initial subspace, or
  shift-invert eigsh with sigma near 0.02 (priced separately).
- E-35b: the full 277-count placement. D-34a: NONE. Queued loosenings
  unchanged (need Brandon's word).
- Run-36 lesson prefix: R36-F-1040 / R36-S-588 (next run starts at
  R36-F-… / R36-S-… once run 36 assigns its lessons). Run-36 process
  requirement (carried from v-rec33 R1 + run-34 R1 + run-35 R3):
  EVERY result JSON, including auxiliary/control AND harness-written
  files, must carry `freeze_sha256`, `freeze_utc`, `git_sha`,
  `versions` at FIRST RUN; the coordinator's `verify_inputs` and the
  lane checkers must cover harness-written files too; checker stdout
  logs must be captured from the FINAL checker run, not a first run
  (a log whose mtime predates its JSON is stale by construction).

## Merge

Branch `run35/record-end` (cut from main `83cfb5b`) merged --no-ff to
main after v-rec35 CONDITIONAL GO and the R1–R3 fixes above. No backup
built (the main chat handles backups after the close summary is
delivered).
