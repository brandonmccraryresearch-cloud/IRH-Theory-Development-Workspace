# RECORD_FIXES_run30.md — IRH run 30 end-of-run record

Branch `run30/record-end`, cut from main `64323de` (the run-29 merge).
Adjudicated run-30 rulings: `swarm/run30/adj/ADJUDICATION.md`
(sha256 `b718d9a82b3e201947767ec154515076188953739e7c52224dfedf75a5ef7a20`).
Verifier reports: `swarm/run30/w-gd3/Vgd3_REPORT.md`
(sha256 `83b10b3cf3273c1e8e1d72f9a8e189856389f1418da539cf899e0f688dd7eb4a`),
`swarm/run30/w-ge5/Vge5_REPORT.md`
(sha256 `43d918e39f9bc59bfa48b0964c3403fc4b6f3aa7db5e76991da1f426502e2b22`),
`swarm/run30/w-ga12/Vga12_REPORT.md`
(sha256 `2464a83179021c6abdc8547e7cd83097a421de7516254ec252ae161e921b74b8`).
Pattern-seeker dispositions: `swarm/run30/coord/PS_ANSWERS.md`
(sha256 `01d10e6960829804ea0bdc4c98bb9b1fc9e23234ce5e8d65cc6864fd0529659f`).
Record verification: `swarm/run30/w-rec30/Vrec30_REPORT.md`
(sha256 `2f11d2978bbda8f3db6e1b178690db1fd6bd275fbb5e0c324f87d436f257b9d3`)
— CONDITIONAL GO: six mechanical pre-merge record fixes (R1–R6), no
blocking finding, no verdict changes; merge proceeds on the fixed record.
Review packets: `swarm/run30/w-gd3/review_D-3001a/review.json`,
`swarm/run30/w-gd3/review_D-3002a/review.json`,
`swarm/run30/w-gd3/review_D-3003a/review.json`,
`swarm/run30/w-ge5/review_D-3005a/review.json`,
`swarm/run30/w-ga12/review_D-3006a/review.json`
(5 packets PASS `check_record.py`; D-3001a is a skeleton only —
outcome inconclusive, grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only.
**LOST: none unaccounted.** Two machine restarts fell this session
(~03:43 UTC and ~05:50 UTC 2026-12-08); symlinks were restored and tool
versions re-verified before each heavy job. D-30c first target attempt
killed by the ~05:50 UTC restart (no verdict; re-run from the same
truncated checkpoint produced the KILL). D-30a first target run crashed
on a patch defect (KeyError 'fragility_reading'; fixed, re-run fresh,
149.3 s). E-30b first Singular factor invocation hung on stdin (~8 min
at 0% CPU; SIGTERMed, re-run with stdin closed, byte-identical output
— see v-rec30 T2 on the "byte-identical" wording). A-30a first CF check
script used the wrong angles (π/4); deleted and redone with the recorded
angles, verified three ways. No merged record depends on lost evidence.
**Single-operator caveat (every grade):** the run-30 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-30 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 64323de | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run30/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Seventeenth consecutive run with the count unmoved; runs 14–30
have closed zero gaps. Four claims graded at C/F3/I1 (D-3002a KILL,
D-3003a KILL, D-3005a MET, D-3006a MET); one NOTDONE with no grade
(D-3001a). No claim upgraded to B/F2 this run (single-operator cap).

## Record rulings (this run — flag prominently)

1. **D-3002a KILL — M1 refuted as sufficient, C/F3/I1 (R30-2).** The
   corrected construction $\sqrt{p_a \cdot S / N_a}$ validates in-run
   ($S = 1.881175508\times10^{-7}$, rel diff 0 vs frozen; validation
   2.37e-14 / 2.39e-14 vs tol 1e-9). Control all PASS (j3 $R$ and D-28b
   nulls rel diffs ~1e-6). Uniformized nulls $R_{73,73} = 1.9112 /
   1.9211$ (max/min 1.0052); $R^U = 1.9161 \le 2$ and profile agreement
   $A = 3/8 \le 4$ → KILL: "M1 is REFUTED as sufficient — the excess
   NEEDS the within-shell power distribution; the mechanism is
   concentration, not shell totals" (scoped to s13_j3). The KILL is
   over-determined (five channels miss by > 1 dex). PS-R30-5 CONFIRMED:
   MET was unreachable under the frozen 1% gate (mean $R^U \ge 5$ AND
   $A \ge 6$ while the same EXP requires the same mean to reproduce
   1.9161 within 1% — 5 is 161% above 1.9161); the dead MET branch does
   not unsound the KILL, which reads the in-run uniformized-null values
   directly. PS-R30-6 CONFIRMED in its strongest form ((69,69) reads
   0.5867 vs j3 0.0054, 108× — structural, not phase noise; the
   phase-averaged cross-check gives $A = 3$ on the same three channels
   — clause (iii) evidence is v-rec30's independent computation, see
   v-rec30 R3). PS-R30-7 CONFIRMED (nulls agree 1.0052× while j2
   straddles 0.9903/5.3761, 5.43×).
2. **D-3003a KILL — NARROWED grade: returned residual only, C/F3/I1
   (R30-3 + v-rec30 R1).** $r_{1200} =
   2.1999396041378692\times10^{-7}$ is within 10% of the floor $F =
   2.19992\times10^{-7}$ ([1.98e-7, 2.42e-7]); the frozen rule fires
   KILL on its own letter. **The grade covers ONLY the
   returned-residual fact under the frozen rule's letter, NOT the
   stagnation mechanism.** The mechanism gloss is refuted by the lane's
   own log: the exit warning reads "Exited at iteration 1200 with
   accuracies $[3.02030966\times10^{-5}, 3.44846948\times10^{-8},
   1.41391241\times10^{-7}]$" — at iteration 1200 mode 4's residual
   was $3.45\times10^{-8}$, BELOW the MET threshold $1.1\times10^{-7}$,
   while the diverged column (assembled mode 1) had reached
   $3.02\times10^{-5}$, dragging the mean so scipy kept iteration 81
   (mean $2.05\times10^{-7}$). Mode 4 did NOT stagnate at the floor;
   the stagnation is in the mean-based best-iterate SELECTION, which
   discarded mode 4's improvement. The quantity the EXP set out to test
   ("does mode 4's residual move with $3\times$ the iterations") in
   fact moved below the MET bar. The frozen KILL reason's next attack
   (preconditioner/orthogonalization) is superseded by the lane's own
   evidence — the next attack is per-mode best-iterate selection or a
   single-mode re-solve of mode 4. The lane result JSON
   `d30c_result.json` (`reason` field) still states the refuted
   "genuine stagnation" gloss verbatim; this record SUPERSEDES it —
   do NOT silently edit `d30c_result.json`. Two record limitations: (a)
   scipy truncates the saved history at the best-mean iterate, so the
   result JSON's `mode_4_minimum_over_run` ($2.19994\times10^{-7}$)
   covers only the 83-entry saved history, not the post-best
   trajectory; (b) the `mode_4_improved_past_selection` flag fires on a
   last-digit artifact (relative difference $5.9\times10^{-10}$) — its
   value is substantively correct (mode 4 did improve past the
   selection, to $3.45\times10^{-8}$) but its in-script justification is
   a last-digit difference; the correct evidence is the exit warning.
   Control PASS (D-29c mode-4 residual reproduced, rel diff
   1.413e-06). No five-point re-fit; the four-point argmin $p =
   13.5446$ is not cited as a determined exponent; D-27c's stated free
   fit is not called a local optimum anywhere. Amendment
   AM-R30-EXP-3003-1 (descriptive, no rule change): EXP-3003's
   "n_done = 8" for the D-29c checkpoint is wrong — the file has
   n_done $= 2$ (the "8" is the D-23b source checkpoint's n_done); the
   truncate asserts n_done $== 2$ and verifies $w$[:3]/$Y$[:, :3]
   exactly. Mode labels pinned: mode 4 = assembled index 4 (eig
   0.02033), second column of sub-block 1; the diverged mode is
   assembled mode 1 (eig −8.93e-10), first column; assembled mode 3
   (eig 1.34e-12) is in sub-block 0, NOT in sub-block 1's mean. Price
   corrections: the EXP's "~250 s" target price and "~85 s" control
   price are wrong (divide-by-8 error — the D-29c 674.7 s block wall was
   divided by 8 though one new sub-block ran in that wall); measured
   control 880.7 s, target 4,191.4 s, both inside the frozen 7200 s cap,
   and no grade depends on a price.
3. **D-3005a MET — certified exact count 277, C/F3/I1 (R30-4).** The
   seed-fixed multiplicity/count facts are the 277 exact solutions:
   msolve grevlex staircase 277 (2.1 s), HC control 277 (seed 2805,
   56.17 s), seed-fix verified by an identical repeat (57.05 s),
   msolve -e 7 elimination degree 277 (17.64 s), elimination polynomial
   univariate in b3, squarefree on factorisation (nfactors=2, mults=1,1,
   b=0, mult_sum=2). $g = 277 - 277 = 0$; $a = 275 - 277 = -2$; $b = 0$;
   certified True. The tight run (84.17 s) and the 3b tolerance test
   (81.39 s) both lose exactly paths 135/221 with
   `terminated_accuracy_limit` — the 3b determination "NOT (only) a
   tolerance artifact" stands. The run-29 a+b=g rule is NOT applied
   (its MET inclusion is dead since the diagnostic says b=0); FGLM and
   std() routes NOT retried. PS-R28-9 scope stated: grades the
   seed-fixed multiplicity/count facts, NOT the sourcing of the original
   2 (the probe's 275 stays unexplained). PS-R30-10 CONFIRMED: the
   extremal-pair structure is as filed (norms 1.015341e+07 /
   9.723067e+06 vs next 2.639772e+04, 368.3× gap; $|b_0|$ 1.641496e-09 /
   1.726806e-09 vs next 1.104e-03, only two with $|b_0| < 10^{-6}$;
   dynamic ranges 4.552e15 / 5.003e15); both 135 and 221 again fail
   with `terminated_accuracy_limit` in tight AND 3b. The packet's
   negative control is a real executed control
   (`e30b-decide-negctrl`, same conda Python 3.11.16 binary as the
   decide, perturbed factor log b=2, verdict flips MET → KILL) —
   executed ~07:22 UTC during packet building, NOT in-run (see v-rec30
   R2: the packet blemish omits this timing and its note's "in-run
   execution" wording is misleading as to timing; the control itself is
   legitimate and the MET is unchanged).
4. **D-3006a MET — packet + scoping, C/F3/I1 (R30-5 + v-rec30 R5).**
   The grade covers the proposal, not a $B=10^5$ execution ($B=10^5$
   test NOT executed; $B=10^7$ excluded). Control PASS: the A-26a KILL
   at $B=10^4$ reproduced exactly; CF wall 0.000746 s. PS-R30-11
   SETTLED as a table correction, verified three ways (mpmath dps-80
   lib `rational_test`, exact `Fraction` CF, brute-force float scan,
   all agreeing; v-rec30 independently recomputed the exact-`Fraction`
   values): the filed Dirichlet table's numbers are wrong (ball 1
   $2.35\times$ too small, ball 0 $3.22\times$ too large); the OPERATIVE
   expected table is ball 1 $8.397410\times10^{-11}$, ball 0
   $1.162711\times10^{-10}$ (headrooms $84\times$/$116\times$, not
   $35.7\times$/$374\times$; cross-ball ratio $1.385\times$, not
   $10.48\times$). The $B = 10^6$ straddle sentence is FALSE — BOTH
   balls cross below $10^{-12}$ at $B = 10^6$ (ball 1
   $6.875533\times10^{-13}$, ball 0 $3.538121\times10^{-13}$), so $B =
   10^6$ is Dirichlet-typical for both. The conclusion (both balls
   above $10^{-12}$ at $10^5$) survives, so the MET stands on the
   corrected table. The packet headline still quotes the wrong Dirichlet
   numbers ($3.571705\times10^{-11}$ / $3.744128\times10^{-10}$) with
   the correction only in the blemish, and `a30a_result.json` still
   carries the false $B = 10^6$ straddle sentence — this record states
   the corrected table; do NOT silently edit `a30a_result.json`. Next
   attack: execute the $B=10^5$ CF test — still a queued loosening
   question for Brandon's word; the CF correction must be carried into
   the test execution's expected table.
5. **D-3001a NOTDONE — reframe decisive-region defect (R30-1).** The
   twelve fragilities $f = 1 - S_{34}/S_{30}$ (s13: j0 0.8755, j1
   −0.0189, j2 0.9626, j3 0.9092, j4 −0.2609, j5 0.4990; s36: j0 0.3239,
   j1 −0.1041, j2 0.7163, j3 0.9222, j4 0.3174, j5 0.3741) reproduce the
   filed shares exactly (deterministic re-run of the same saved
   eigvecs); MET fails and KILL fails → NOTDONE, no grade. PS-R30-1
   CONFIRMED: MET was mathematically impossible on the filed 34-shares
   (needs $f(\mathrm{j0}) > 2\times$max others $= 1.9252/1.8445 > 1$,
   but $f \le 1$ always); KILL was dead too (needs $f(\mathrm{j0}),
   f(\mathrm{j3}), f(\mathrm{j4}), f(\mathrm{j5}) < 0.2$ on both
   seeds). The reframe's "larger decisive region" is false for this
   rule as frozen (decisive region is 0 patterns). PS-R30-2 CONFIRMED
   (fragility clusters by 30-top label: all (69,73)-tops $f > 0.7$,
   all (73,73)-tops $f < 0.5$; j0 is not most fragile in its class
   either seed). PS-R30-3 CONFIRMED (normalization, threshold-noise,
   and composition confounds as filed). PS-R30-4 MOOT for this lane
   (KILL did not fire); it stands as a run-31 rule-shape note (KILL
   constrains neither j1 nor j2). No re-freeze was applied unilaterally.
   The packet stays a skeleton.
6. **Recount + PS-R30-12 (R30-6).** 90/45/27/14/4 UNCHANGED
   (seventeenth straight run unmoved). No lane claims a gap closed: the
   three METs grade a KILL-as-negative-result (D-30b, D-30c), a
   seed-fixed multiplicity/count fact (E-30b), and a proposal/scoping
   (A-30a) — none names a gap-closure condition from the ledger.
   PS-R30-12 CONFIRMED as a description: four of five lanes re-execute
   deterministic computations whose outcomes are already in the record;
   only D-30c measures something uncomputed.
7. **PS-R27-12b closure / PS-R18-4 / PS-R19-8 (R30-7).** The $I_{\le 7}$
   component-list question stays CLOSED-unaffordable ("no route known,
   on estimates"). Reopen condition (frozen, unchanged): a route priced
   ≤ 7200 s producing a component list for the full system, or Brandon's
   word. No new route was priced this run. PS-R18-4 is SETTLED as
   blocked-by-closure (its cheapest test needs exactly the component
   list closed as unaffordable; reopen condition identical to
   R27-12b's). PS-R19-8 stays PARKED to run 31: it lives on in D-30a's
   $o_q$ concentration (DC-3: participation ratio 3.6–14.9 out of
   432–576 vectors; 2–6 vectors carry 50% of $o_q^2$ weight; worst
   s36_j3 at 34: PR 3.6, 2 vectors for 50%) — the participation-ratio
   numbers were NOT recomputed in this session; the DC-3 numbers stand
   as the standing evidence.
8. **Desk predictions (R30-8).** D-30a desk predicted NOTDONE →
   NOTDONE; D-30b desk predicted KILL → KILL; D-30c desk said both
   branches live → KILL; E-30b desk said both live by construction →
   MET; A-30a packet MET as scoped. All five desk predictions agree
   with the outcomes. **Superseded desk claims (v-rec30 R6):**
   `d30b_desk_result.json` (`ps_r24_9`) still asserts
   `met_branch_live: true` ("both branches are demonstrated live")
   and `d30a_desk.py`'s log still says the $2\times$ ordering is "a
   live unknown" — both refuted by PS-R30-5 / PS-R30-1 respectively.
   The refutations live in the adjudication and lessons, not in the
   desk artifacts. These desk claims are SUPERSEDED; do not edit the
   frozen desk files.

## v-rec30 findings (fixed 2026-12-08, before merge)

- **R1 — D-30c KILL narrowing (blocking for merge as written).** The
  lane result JSON `d30c_result.json` (`reason` field) and
  `d30c_target.log` (VERDICT line) still state the refuted gloss
  verbatim: "the floor is a GENUINE STAGNATION of the iteration at this
  Y-history — the maxiter hypothesis is refuted; next attack is the
  preconditioner / orthogonalization mechanism". The packet blemish,
  adjudication, Vgd3 and close report correctly narrow the grade to the
  returned residual only, but the primary lane record does not. Fixed:
  ruling 2 above supersedes the JSON reason — the KILL covers only the
  returned-residual fact ($r_{1200} =
  2.1999396041378692\times10^{-7}$ within 10% of $F$ under the frozen
  rule's letter); the stagnation mechanism is refuted by the exit
  warning (mode 4 at $3.44846948\times10^{-8}$ at iteration 1200); the
  next attack is per-mode best-iterate selection or a single-mode
  re-solve of mode 4. Also recorded here: the
  `mode_4_improved_past_selection` flag's in-script justification is a
  last-digit artifact (relative difference $5.9\times10^{-10}$) and the
  saved-history `mode_4_minimum_over_run` covers only the 83-entry
  saved history, not the post-best trajectory. Do NOT silently edit
  `d30c_result.json` — the correction lives in this record.
- **R2 — E-30b negative-control timing.** `e30b-decide-negctrl` was
  executed 2026-12-08 ~07:22 UTC during packet building (script
  written 07:21:57, result/log 07:22:12, `build_packets30.py` edited
  07:22:22, `review.json` written 07:22:26), after the first packet
  build failed `check_record.py` rc=1 — not during the lane run. The
  packet's decisionTrace blemish does not disclose this timing, and the
  negctrl verdict note's "in-run execution" wording is misleading as
  to timing. The control itself is legitimate (same decider code, same
  conda Python 3.11.16 binary — binary sha identical to the decide's;
  perturbed factor log $b = 2$, mults $2,1$, mult_sum $= 3$; verdict
  flips MET → KILL; the real decide is untouched, still MET with $b =
  0$; the checker was not weakened — `check_record.py` is the frozen
  um-1 script and its negative-control rule is intact). Fixed: recorded
  here as "executed during packet building". The MET is unchanged.
- **R3 — PS-R30-6(iii) cross-check: substantiated by v-rec30,
  unfiled by the lane.** No computation of the phase-averaged $R_{aa}$
  exists in any run-30 lane file. v-rec30 computed it independently
  from lattice counts + shell powers with no phases
  (`w-rec30/vrec30_psr306_crosscheck.py`, exit 0, sha256
  `70bf4b1389a500b9b98c8089f1bbd8b83744a6473802c9039efebbf9afec4bae`):
  model $R_{aa}$ = 61: 86.67, 65: 18.82, 69: 0.39, 73: 1.47, 77: 1.54,
  81: 28.43, 85: 71.49 vs j3's 0.0985, 3.5593, 0.0054, 10.1555, 0.3357,
  0.3169, 0.3357 — giving $A = 3$ on exactly channels (65, 73, 77),
  as claimed. So "CONFIRMED in its strongest form" is arithmetically
  right, but the evidence for clause (iii) is v-rec30's computation,
  not a lane file. Fixed: cited here (this report and the saved script)
  rather than left resting on the diagnostic prediction.
- **R4 — Vge5_REPORT.md $|b_3|$ error (minor).** The verifier report
  says the next-largest $|b_3|$ after paths 135/221 is
  $1.01\times10^{4}$; both the run-29 and run-30 control files give
  3288.14 (path 170) — v-rec30 recomputed it from both files. The desk
  result JSON and `e30b_result.json` are correct
  (3288.141693247774). The extremal gap is larger than stated, not
  smaller; no verdict depends on it. Fixed: corrected here.
- **R5 — A-30a operative table.** The packet headline still quotes the
  wrong Dirichlet numbers ($3.571705\times10^{-11}$ /
  $3.744128\times10^{-10}$) with the correction only in the blemish,
  and `a30a_result.json` still carries the false $B = 10^6$ straddle
  sentence. Fixed: ruling 4 above states the operative expected table
  (ball 1 $8.397410\times10^{-11}$, ball 0 $1.162711\times10^{-10}$;
  headrooms $84\times$/$116\times$) and that the straddle sentence is
  false (both balls cross below $10^{-12}$ at $B = 10^6$). Do NOT
  silently edit `a30a_result.json`.
- **R6 — Superseded desk reachability claims.** See ruling 8 above:
  `d30b_desk_result.json` (`ps_r24_9`) `met_branch_live: true` and
  `d30a_desk.py`'s "2× ordering live" log line are superseded by
  PS-R30-5 / PS-R30-1. Fixed: noted here and in ruling 8; the frozen
  desk files are not edited.
- **T1 — text-only:** D-3001a skeleton lists executed runs as
  not-executed. Same as run-26/27/28/29 precedent; no grade depends on
  it; note for a future packet-builder revision.
- **T2 — text-only:** Singular "byte-identical output" claim
  unverifiable (no first-invocation output filed). The re-run
  factorisation is verified by v-rec30's fresh Singular re-run (exit
  0). The hang itself is corroborated by file mtimes (`.sing` 07:09 →
  factor log 07:17).
- **T3 — text-only:** the coordinator's tool log is not among the
  workspace files, so v-rec30 could not audit the four failed exec
  calls against a log. From the record it accounts for four
  failed/interrupted executions, every intended artifact of which is
  present and verifies: (1) D-30a first target, exit 1, KeyError
  `fragility_reading` — fixed, fresh re-run filed; (2) D-3005a first
  packet build, `check_record.py` rc=1 — fixed with the real negctrl,
  packet now passes; (3) D-30c first target, killed by the ~05:50 UTC
  restart — re-run from the same truncated checkpoint filed; (4) E-30b
  first Singular factor invocation, SIGTERMed after the stdin hang —
  re-run with stdin closed filed. No build log of the failed first
  packet build is filed. No grade depends on any lost material.
- **T4 — text-only:** A-30a wrong-angles script deletion unattested
  (only the correct redo survives). No grade depends on it.
- **T5 — text-only:** PS-R30-12 clause (b) PR numbers not recomputed
  in run 30, PARKED to run 31 as recorded.
- **T6 — text-only:** only a run-29 `__pycache__` .pyc regenerated
  after the freeze; no source file modified (plus one d30a .pyc
  regenerated by v-rec30's own cross-check import — bytecode only, no
  record edit).

## Pattern-seeker dispositions (filled at close)

`swarm/run30/coord/PS_ANSWERS.md` and the `coord/PROPOSITIONS.md`
summary table are filled for all 12 rows at close (no PENDING remains):
PS-R30-1 CONFIRMED, PS-R30-2 CONFIRMED, PS-R30-3 CONFIRMED, PS-R30-4
MOOT, PS-R30-5 CONFIRMED, PS-R30-6 CONFIRMED (strongest form),
PS-R30-7 CONFIRMED, PS-R30-8 CONFIRMED (strongest form, saved-history
caveat stated), PS-R30-9 MOOT, PS-R30-10 CONFIRMED, PS-R30-11 SETTLED,
PS-R30-12 CONFIRMED (clause (a) SETTLED as blocked-by-closure, clause
(b) PARKED to run 31). MOOT is right for PS-R30-4/9 (v-rec30 11h): the
branches never engaged, the defects are preserved as run-31 notes, not
dropped. With the D-30c KILL narrowed (ruling 2), the "F keeps its
floor interpretation" sentence is read as the *returned-residual*
floor.

## Run-31 registrations (carried, not merged as rulings)

- D-30a next attack: re-frame the RULE computing its decisive region
  from the filed shares BEFORE freezing, with the KILL-side j1/j2
  loophole closed — not another transfer set or fragility re-run on the
  same rule shape.
- D-30b next attack: re-freeze of the gate/threshold is a LOOSENING
  question for Brandon's word unless it tightens; quantify within-shell
  concentration (e.g. the $|\hat\psi|^2$-weighted transfer degree
  within shell 73) in run 31, plus the s36_j3 counterpart test.
- D-30c next attack: per-mode best-iterate selection or a single-mode
  re-solve of mode 4 — NOT preconditioner/orthogonalization (that
  reading is superseded by the lane's own evidence).
- E-30b next attack: variable rescaling / extended-precision endgame
  for the extremal paths 135/221 (the rescale-then-tighten variant is
  open).
- A-30a $B = 10^5$ CF test: execution still a queued loosening
  question for Brandon's word; the CF correction must be carried into
  the test execution's expected table (ball 1 $8.397\times10^{-11}$,
  ball 0 $1.163\times10^{-10}$).
- PS-R27-12b reopen condition (frozen): a route priced ≤ 7200 s
  producing a component list for the full $I_{\le 7}$ system, or
  Brandon's word.
- PS-R19-8 PARKED to run 31 (lives on in D-30a's $o_q$ concentration).
- Lesson prefix for run 31: R31-F-1011 / R31-S-565.
