# Record fixes — IRH run 37 (merge record)

**Run:** 37, closed 2026-12-08 ~20:40 UTC. **Baseline:** IRH main `916b29a`.
**Verifier:** v-rec37, CONDITIONAL GO (report
`swarm/run37/v-rec37/VREC37_REPORT.md`, sha256
`5250138f51676637cde645bfffa35e10113e6e717e0603da417dbe7d0e2283b5`).
**Fixes R1–R4 applied by the parent agent at merge** (see below); R5 declined
(optional, with reason). No verdict changes. **Recount:** 90/45/27/14/4
UNCHANGED (twenty-fourth straight run unmoved). G-D3 stays open in the ledger;
G-E5's gap-closure condition is met as frozen (E-37 MET), but the ledger update
is a separate parent action — the inventory file is unedited. **Merge:**
branch `run37/record-end`, merged --no-ff to main (see merge commit message
for the hash).

## Lane verdicts (as filed and verified)

- **D-37 (EXP-3701 v2, claim D-3701a): KILL, C/F3/I1, as a returned-residual
  + mechanism-identification verdict only.** Control PASSES under EXP-3701 v1
  ($j=0$ setup: eig diff 2.77e-13, bar 1e-9; hist final 1.9e-08, bar 1e-6;
  mode 4 by value: eig 0.02033004084369267, rel diff 2.01e-06; explicit
  residual 2.1999928118745178e-07, bar 1e-6; Gram 7.88e-15, bar 1e-6; hist
  min 2.20e-07, bar 1e-6; wall 981.5 s). The v2 price gate PASSES (record
  correction 42): the control's $j=1$ maxiter-exited at 400 TRUE iterations
  (best iter 59, len(hist)=61 sliced), true rate 1.11375 s/iter, projection
  1371.6 s < 7200 s. The target (maxiter 1200, fresh outdir `hess_tgt37b`,
  wall 2021.8 s) reads $r_1 = 2.1999928254742363\times10^{-7}$ on mode 4's own
  single-mode trajectory — in the KILL band $[1.98\times10^{-7},
  2.42\times10^{-7}]$, $r_1/F = 1.0000$. The frozen rule fires KILL. The
  D-31c KILL stands and is confirmed on the restored lever ($M=Mop$,
  $c_{\mathrm{pre}}=1.0$); the lever leaves $M$ confounded with
  $c_{\mathrm{pre}}$ (joint attribution caveat carried). Checker 46/46 PASS
  (see R1 below — the "in-lane conda" claim as filed was wrong). Packet
  filled (confirmed, F3), `check_record.py` rc=0 after the R1 rebuild.
- **E-37 (EXP-3702, claim D-3702a): MET, C/F3/I1, as an exact-evaluation
  verdict only.** $N_{\mathrm{exact}} = 277$ distinct finite full-coordinate
  points on the exact rational route (maxprec-512 isolation; prec-512
  midpoint decimals as exact Fractions; integer-Horner exact evaluation);
  both extremals matched $\le 10^{-6}$ unique (y135
  3.910058570552834e-10 at arg 19, y221 4.253994890713613e-10 at arg 20;
  second distance 3.51e+05; min pairwise separation 0.845). The first run
  filed NOTDONE at $N_{\mathrm{exact}} = 246/277$ on the lane's own
  `max()`-denominator defect (R37-F-1062); the one-line `lcm()` fix
  re-evaluated only the 31 still-unevaluated args via the resume path, and
  the v1 NOTDONE artifacts are preserved (`.notdone-v1`). Checker 43/43
  PASS twice (in-lane conda + venv re-execution, exact re-derivation
  1289.5 s). Packet filled (confirmed, F3), `check_record.py` rc=0.
  G-E5's gap-closure condition is met as frozen.

## Rulings

### Ruling 1 — D-37 KILL stands (v-rec37 11a PASS)

v-rec37 re-derived $r_1 = 2.1999928254742363\times10^{-7}$ from
`d37b_result.json` and the target solve log, confirmed the control passes all
four criteria, verified the v2 price (1371.6 s < 7200 s), and confirmed the
restart relaunch ran from scratch under the same frozen decider with the
partials preserved. The D-31c KILL is confirmed on the restored lever; the
joint $M$/$c_{\mathrm{pre}}$ attribution caveat is carried. The KILL covers
the returned-residual fact plus mechanism identification only — it is not a
general stagnation finding.

### Ruling 2 — E-37 MET stands (v-rec37 11b PASS)

v-rec37 re-derived $N_{\mathrm{exact}} = 277/277$ and the extremal distances
(3.910058570552834e-10 / 4.253994890713613e-10, rel diff 0 vs the desk), with
second distance 3.51e+05. The v1 NOTDONE at 246/277 is preserved and the
resume re-evaluated only the 31 args. The ledger point is stated honestly:
the recount is unchanged (the inventory file is unedited); the MET meets
G-E5's gap-closure condition as frozen, and closing G-E5 in the ledger is a
separate parent action after verification.

### Ruling 3 — Recount 90/45/27/14/4 (v-rec37 11c PASS)

The frozen recount is byte-identical; its summary-table arithmetic was
verified from the filed log. G-D3 and G-E5 are both OPEN in the ledger. The
ledger-vs-gap-closure distinction is the standing rule: a lane MET that meets
a gap's closure condition as frozen does not move the recount until the
inventory file is edited and the recount re-run.

### Ruling 4 — Freeze fields (v-rec37 11d CONDITIONAL PASS, resolved by R3)

All verdict-bearing result JSONs carry all four freeze fields
(`freeze_sha256`, `freeze_utc`, `git_sha`, `versions`), including the
harness-written `d26c_tol7_result.json` in both new outdirs — the run-36
gap (record correction 39) did not recur. The gap is confined to the two
per-arg partial intermediates, ruled on in the R3 fix below.

### Ruling 5 — Tool log complete (v-rec37 11e PASS)

All three runtime failed items are accounted for in `coord/tool_log.md`:
the `process.kill` on session `proc_1ded6abcadea` (packet builder, SIGTERM),
the E-37 checker crash (exit 1, `NameError: roots_c`, R37-F-1063), and the
packet-builder `check_record.py` failure (exit 1, R37-F-1064). The tool-log
sha mismatch (coordinator-claimed `89eb0bad…` vs measured `6454522a…`) is
explained: the log's final rows were appended after the report's sha was
computed (log mtime 20:40:56 > report 20:40:50). The reframe agent's
unaccounted failed `process.poll` is accounted for in the run-37 record
(`ADJUDICATION.md` R37-7 and `RUN37_REPORT.md`, "carried for v-rec37") — it
is not the coordinator's to fix and it is not hidden.

### Ruling 6 — Checker capture (v-rec37 11f CONDITIONAL PASS, resolved by R1)

Checker stdout does not predate the result JSONs; 46/46 and 43/43 are
confirmed from the logs. The E-37 second run is a genuine separate-binary
re-execution (venv, 1289.5 s / 1863.4 s exact re-derivations). The D-37
second run was NOT: both checker executions as filed ran under system
Python 3.12.3 — corrected by the R1 conda re-run below.

### Ruling 7 — The v2 denominator correction is a correction, not a loosening (v-rec37 11h PASS)

EXP-3701 v2 was frozen 17:30 UTC, before the target launch. The verdict
rule, band, cap, tolerance, and grade are identical between v1 and v2 (diff
checked). The v1 spurious 8799.0 s projection was reproduced from the filed
control numbers (445.5 s / 61 sliced vs 400 true iterations). The slicing
was verified from the installed SciPy source (`lobpcg.py:251, 1074–1077`:
history sliced to best+2). Record corrections 42–46 were verified as filed.

### Ruling 8 — Narrowings and incidents preserved (v-rec37 11j PASS)

No "local optimum" wording anywhere (only the agenda's meta-sentence). The
D-30c narrowing (returned residual only) and the D-31c narrowing (single-mode
trajectory only) are preserved; the D-37 control observation is explicitly
not a stagnation finding. Both restarts are accounted as LOST (~26.6 min of
partial target compute at ~17:59 UTC; the packet-builder kill at ~20:04
UTC, whose root cause was the nested-`flock` self-deadlock R37-F-1065, not
the restart). STATE.md is CLOSED with the literal "NOT READY" and the
next-run line.

## Fixes applied at merge (v-rec37 R1–R5)

### R1 — D-37 checker re-executed under conda; "in-lane conda" claim corrected

The filed `d37b_chk_result.json` stamped system Python 3.12.3 / NumPy 1.26.4
— both D-37 checker executions as filed ran under system Python, so the
close record's "in-lane conda" claim was wrong. Fixed by re-running the
producer under the conda binary (re-run, not an in-place edit):

- The original system-Python result is preserved as
  `w-gd3/d37b/d37b_chk_result.sys-first.json` (sha256
  `e3e80d7c7779125f130476b20dbb42f0212fcaf567162795f933771a07491145`).
- Re-run: `~/miniconda3/envs/jacobian-conjecture-2d/bin/python d37b_chk.py`,
  stdout captured to `w-gd3/d37b/d37b_chk_conda.log`, rc=0, **46/46 PASS**
  (wall 0.1 s). The corrected `d37b_chk_result.json` (sha256
  `dbc111ccd510e9a209b36ce475681d85542df817b72c42fb3f8fb11123b553cc`) stamps
  versions python 3.11.16 / NumPy 2.4.6 and the same freeze fields
  (EXP-3701v2 `b2472c2597cf…`, 2026-12-08 17:30 UTC, git `916b29a`). The
  KILL is unchanged.
- The D-37 packet was rebuilt by running only the D-37 section of the
  builder (`build_packets37.main()`, log `coord/build_packets37_R1fix.log`):
  negctrl rc=0, sys-checker re-execution rc=0, `check_record.py` rc=0. The
  rebuilt packet's `d37b-chk` run note now states the corrected history
  (conda execution as the R1 merge fix; in-lane first execution under
  system Python 3.12.3; original result preserved as `.sys-first.json`).
- The "in-lane conda" claim was corrected in all three places v-rec37
  named: `RUN37_REPORT.md` (lane table), `ADJUDICATION.md` (lane table and
  R37-1 — the checker sentence now reads "conda Python 3.11.16 (NumPy
  2.4.6)", not "conda Python 3.11.16 + SciPy 1.17.1", since the checker
  imports NumPy only), and `build_packets37.py` (docstring, the `main()`
  comment, and the `d37b-chk` run note).
- The E-37 packet was NOT rebuilt and is untouched by this fix; its
  "in-lane conda" claim was verified true (in-lane `e37b_chk_result.json`
  stamps python 3.11.16 / python-flint 0.8.0; venv re-execution stamps
  python 3.12.3 / python-flint 0.8.0).
- **Process requirement for future runs:** a checker re-execution claimed
  under a second binary must be verified from the result JSON's `versions`
  stamp before the close record states it — the D-37 claim was asserted
  from the builder's intent, not from the filed stamp.

### R2 — Missing lesson R37-F-1061 appended to LESSONS.md

The flock/dash `${PIPESTATUS}` lesson (E-37 first launch, 18:35 UTC, exit 2:
`flock -c` invokes dash, which has no `${PIPESTATUS}` — "Bad substitution";
fixed by invoking `flock … bash -c`; the same family recurred at 19:19 UTC
when a pipeline echo hid the first builder run's `check_record.py` rc=1)
is now filed as R37-F-1061 in
`~/workspace/research/vertex-ai-run/agy-config/LESSONS.md`, between F-1060
and F-1062. Verified after the append: R37-F-1049–1066 complete (18
entries, no gaps), R37-S-591–595 present, next-run line
"R38-F-1067 / R38-S-596" present.

### R3 — Scoped ruling: per-arg partial intermediates are outside the freeze-fields amendment

v-rec37 11d found `e37b_exact_partial.json` and
`e37b_exact_partial.notdone-v1.json` lack all four freeze fields. **Parent
ruling at merge (this record is the ruling):** those two files are per-arg
partial intermediates — intermediate work files, not verdict-bearing result
JSONs — and are outside the R1 freeze-fields amendment. The verdict-bearing
v1 result, `e37b_exact_result.notdone-v1.json`, DOES carry all four fields
(verified). The same ruling covers the other two classes v-rec37 asked the
parent to rule on: `d37b_negctrl_input.json` / `e37b_negctrl_input.json`
are staged inputs, outside the amendment (same class as the pre-run staged
input `P2_N48_m6_s13.json`, run-34 precedent); `prov_*.json` /
`review.json` are packet-schema files validated by `check_record.py`
(run-35 precedent), outside the amendment. The amendment's scope is
verdict-bearing result JSONs (lane, control, checker, and harness-written).
The partials are not hidden: `e37b_exact_partial.json` is named in the E-37
packet's `prov_e37b-exact.json.outputs.manifest` and
`prov_e37b-negctrl.json.inputs.manifest`. No file was stamped or rewritten
under this ruling.

### R4 — Stale tool-log sha updated in RUN37_REPORT.md

The Deliverables-list sha was updated from
`89eb0bad634ddb21fea9fe9a4b59d10a759cdb4a453bdea772f6aaa197443658` to
`6454522a0afa40644fcc4e58fe36565facbe95af473c3a3675f99cc328566d6f`,
re-measured after all other fixes (unchanged — the tool log itself was not
edited). The correction is annotated in place as a v-rec37 R4 merge fix.

### R5 — DECLINED (optional): no joint-attribution caveat field added to `d37b_result.json`

v-rec37 marked R5 optional. Declined with reason: the caveat (the D-37 KILL
attributes to the $M$/$c_{\mathrm{pre}}$ restoration jointly, not to $M$
alone) is already filed in three places — `ADJUDICATION.md` R37-1,
`RUN37_REPORT.md`, and EXP-3701 v2. Adding a field to the filed
`d37b_result.json` in place would change its sha256 without changing any
verdict, and v-rec37 did not require it. If a future run needs the caveat
machine-readable, it should be frozen in the EXP, not patched into a filed
result.

## Re-verification after the fixes

`check_record.py` (canonical UM-1 copy) re-run by the parent on both packet
directories after the R1 rebuild: rc=0 on
`w-gd3/review_D-3701a` and rc=0 on `w-ge5/review_D-3702a`. No verdict
changes; no lane files edited in place except the sanctioned producer
re-runs (R1 checker re-execution; R1 packet rebuild).

## Incidents carried

- Restart ~17:59 UTC killed the first D-37 target launch 1594.6 s in
  (SIGTERM, during $j=1$); the target was relaunched from scratch under the
  same frozen decider and KILLed. ~26.6 min of partial compute lost; the
  partial log and $j=0$ hist are preserved.
- Restart ~20:04 UTC killed the packet builder ~42 min in; the root cause
  was the nested-`flock` self-deadlock (R37-F-1065), not the restart. The
  builder was fixed (inner flock removed, `python3 -u`) and re-ran clean.
- The run-37 reframe agent's unaccounted failed `process.poll` is accounted
  for in the run-37 record (adjudication R37-7 + report); it is not hidden
  and no fix is possible from the coordinator side.

## Run-38 registrations

- **D-37 KILL → near-zero cluster lane:** how many modes sit below 0.02033,
  and whether the $Y$-constraint is complete.
- **E-37 MET → G-E5 ledger update for the parent** after verification +
  recount (this merge does not edit the inventory).
- **Standing:** PS-R27-12b CLOSED-unaffordable; PS-R18-4 blocked-by-closure;
  AM-PENDING-R23-1 QUEUED; the A-36a $B=10^5$ test, the E-29a probe, the
  D-30b gate re-freeze, and the $H$ 1% gate removal still need Brandon's
  word. Lesson prefix R38-F-1067 / R38-S-596.
- **Process requirements carried into run 38:** freeze fields at first run
  into every harness-written file; a price-gate denominator is the solver's
  TRUE iteration count, never `len(hist)` on maxiter-exit; per-arg partial
  intermediates are outside the freeze-fields amendment (R3 ruling above);
  a checker re-execution claimed under a second binary must be verified
  from the result JSON's `versions` stamp before the close record states
  it (R1 lesson).
