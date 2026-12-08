# RECORD_FIXES_run31.md — IRH run 31 end-of-run record

Branch `run31/record-end`, cut from main `89059a3` (the run-30 merge).
Adjudicated run-31 rulings: `swarm/run31/adj/ADJUDICATION.md`
(sha256 `e531b3b3c935f51a1c92da91641d572745635f629de0f99cb0d42baa83e360a0`).
Record verification: `swarm/run31/w-rec31/Vrec31_REPORT.md`
(sha256 `995c778e3f591ab2f0451c91e5b2bd444bb811757f3a493ad387db2ccb96c595`)
— CONDITIONAL GO: four mechanical pre-merge record fixes (R1–R4),
no blocking finding, no verdict changes; merge proceeds on the fixed
record. Close report: `research/vertex-ai-run/RUN31_REPORT.md`
(sha256 `96f6c68420044a66dee6e336f5e3aa79d8e0ba4104334ed4c8b3a55e515b3fb6`).
Pattern-seeker dispositions: `swarm/run31/coord/PS_ANSWERS.md`
(sha256 `6b923b35731df399f09a47db154402cd584a56e22859f19efc12603deda42830`).
Review packets: `swarm/run31/w-gd3/review_D-3101a/review.json`,
`swarm/run31/w-gd3/review_D-3102a/review.json`,
`swarm/run31/w-gd3/review_D-3103a/review.json`,
`swarm/run31/w-ge5/review_D-3105a/review.json`
(4 packets PASS `check_record.py`; D-3105a is a skeleton only —
outcome inconclusive, grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only.
**LOST: one item, accounted for (see ruling 4 and v-rec31 R3).**
The E-31b first rescaled control run solved (56.7 s) but its per-path
records were never written — JSON writing crashed on NaN in
failed-path diagnostics (JSON cannot encode NaN). Fixed with a
`num(v) = isfinite(v) ? v : nothing` guard in all three solve scripts;
the control was re-run identically (solve wall 56.90 s, identical
failed sets + $N_{\mathrm{sol}}$) and the re-run's log line is filed
in `e31b_ctrl.log` (solve wall 56.896 s). **Correction (v-rec31 R3):**
the adjudication and close report state that the first run's
"summary line survives in `e31b_ctrl.log`" — that is inaccurate as
written: no first-run (56.7 s) log line survives in any file of the
run-31 tree; the 56.7 s figure survives only as the reports' own
assertion. The LOST accounting itself is sound (the re-run is
identical and fully filed; no grade depends on the lost records).
One machine restart fell this session (~08:10 UTC 2026-12-08, before
launch); symlinks were restored and tool versions re-verified before
the first heavy job. No lane verdict depends on lost material.
**Single-operator caveat (every grade):** the run-31 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-31 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 89059a3 | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run31/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Eighteenth consecutive run with the count unmoved; runs 14–31
have closed zero gaps. Three claims graded at C/F3/I1 (D-3101a KILL,
D-3102a MET, D-3103a KILL); one NOTDONE with no grade (D-3105a). No
claim upgraded to B/F2 this run (single-operator cap).

## Re-verified shas (v-rec31, re-hashed by the verifier)

- EXP-3101: `f5f036c9915dc4304511197457b86b5533da75945a9652e4010bedfcc4be50b1`
- EXP-3102: `8ced8f94d4eed976d6b5ebedb71947f6d37afa84f9f5db501306b8ff518fd1db`
- EXP-3103: `56e64940d4e3c67a55c2dde692adfbcc51e21af0222636ffd4df7aa742355f50` (v-rec31 R2 — see ruling 3 below)
- EXP-3105: `44fa0173f82dc1a0745d1dabd56a66cb165f83fa523606cd225c84c3f1f3b361`
- Frozen `recount.py` (`swarm/run19/w-rec19/recount.py`): `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`
- Inventory at `89059a3`: `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d`
- Conda Python binary: `291fae6b89e1bce8d27bd6114c4b7c699316778a1c3bcf5b147395d1259159c4`
  (matches the packet provenance records); system `python3` binary:
  `e50d468e8b0adfb05733f5b87b3cff34829c4a8c1aea50c865aa8bdfe4bb150f`
  (matches the checker provenance records).

## Record rulings (this run — flag prominently)

1. **D-3101a KILL — PR34 concentration, C/F3/I1 (R31-1).** A
   substantive KILL, C/F3/I1 as a negative result. $PR_{34}(\mathrm{j0})
   = 9.05906549366141 / 14.899924861937881 > 8$ and the maximum over all
   six modes on both seeds; top-2(j0) $= 0.3255 / 0.2107 < 0.375$ — the
   frozen rule fires KILL on all three legs. Control PASS (30-tops
   reproduce the D-30a JSON exactly, max diff 0.0, labels 12/12;
   $PR_{30}$ desk rel diff 0.0; desk agreement on $PR_{34} = 0.0$).
   TV(30,34) for j0 $= 0.319 / 0.299$. The few-vector mechanism is
   REFUTED as the explanation of the (73,73) excess. PS-R31-1
   CONFIRMED by the coordinator's post-lane verification
   (`coord/ps31_settle.py`, exit 0): top-2 is a $\pm q$ doublet (max
   |top-2 − 2×top-1| $= 7.66\times10^{-12}$ over all 24 rows;
   adjacent-pair rel dev $1.62\times10^{-7}$) — so $PR$ counts PAIRS
   ($PR/2 = 4.53/7.45$ pairs for j0) and the top-2 leg is redundant;
   honesty gap: the lane itself did not report top-1 in-run, so the
   pairing was verified post-lane from the filed eigvecs, not by the
   lane. PS-R31-2 CONFIRMED: $PR$ says j0 on both seeds; $n_{90}$
   says j0 on s13 but j2 on s36 ($n_{90} = 26$ at $PR = 6.82$) — the
   KILL is $PR$-specific. PS-R31-3 CONFIRMED: the tightest KILL margin
   is top-2 on s13 (0.049); the max leg makes KILL hostage to j1 (j1
   top-2 on s13 $= 0.350 < 0.375$). **PS-R19-8 is DECIDED on the
   $PR_{34}$ statistic, with these three qualifications** — it no
   longer lives on as an open question (v-rec31 11a: the decision is
   sound with the recorded qualifications — the frozen rule reads $PR$,
   not $PR/2$, and its $> 8$ threshold is calibrated on the
   pair-counted $PR$; the KILL's "most diffuse" reading is about pair
   counts, not vectors; the top-2 leg is redundant and should be
   struck in any re-freeze; $PR$ says j0 on both seeds while $n_{90}$
   says j2 on s36, so the KILL is $PR$-specific; the max leg makes
   KILL hostage to j1's $PR$ (j1 s36 $PR = 11.24 > 8) — a property of
   the frozen rule, registered as a re-freeze question, not a verdict
   defect). The packet's negative control is a real executed control
   (same conda Python 3.11.16 binary, sha `291fae6b…`, changed input:
   mode permutation $[5,1,2,3,4,0]$, changed output: $PR_{34} = 5.4084$
   in the j0 slot vs the target's 9.0591) — executed during packet
   building, disclosed in the packet blemish WITH its timing
   (2026-12-08 09:15:58 UTC, matching the log mtime). Next attack: a
   statistic that separates j0, or a different mechanism for the
   seed-disagreement; s36_j2 tail-heaviness ($n_{90} = 26$ at $PR =
   6.82$) as the next statistic to explain; re-freeze questions (strike
   the top-2 leg; margin-grade the max leg). Checker 24/24 PASS.
2. **D-3102a MET — within-shell concentration, C/F3/I1 (R31-2).** A
   substantive MET, C/F3/I1 — within-shell concentration quantitatively
   accounts for the (73,73) excess on BOTH seeds. $PR_{73}(\mathrm{j3})
   = 4.770896682335161 / 4.770898706078064 \le 6$; suppression ratio
   $4.700972185384858$ (s13; per-seed 4.719/4.683) /
   $4.570495657971908$ (s36; 4.548/4.593), each null seed $\ge 3.5$;
   $C_{73} = 1.3875003964083725 / 1.3875001877100794$. Control PASS (j3
   $R$ 10.1555/10.3274 and D-28b nulls 10.4035/12.5082 reproduced, rel
   diffs $\sim 10^{-6}$; construction validation $2.37\times10^{-14}$ /
   $2.39\times10^{-14}$, tol $10^{-9}$; uniformized-null $C_{73} =
   1.000000$ exactly; j4 diffuse control $PR_{73} = 19.08$,
   suppression 0.55). The excess is a DENOMINATOR effect (total
   amplitude suppressed more than the (73,73) channel). The MET does
   NOT close G-D3: it confirms the concentration mechanism
   quantitatively. PS-R31-4 CONFIRMED: $C_{73}$ is capped at 1.85 by
   the exact degree vector {4:192, 6:256, 8:48, 12:96}; j3 sits at
   0.456 of the ceiling and j4/j5 ($C_{73} = 1.5083$) are MORE
   degree-aligned than j3 — the degree channel alone cannot explain
   why j3 carries the excess. Correction: the pattern-seeker's $N_{73}
   = 496$ is WRONG; $N_{73} = 592$ (verified by v-rec31's independent
   $\mathbb{Z}^4$ brute force and corroborated by the filed
   uniformized-null $PR_{73} = 592.0$; 496 is exactly $N_{61}$ — a
   wrong-shell lookup. Nothing in any verdict depends on
   496-as-$N_{73}$: the checker recomputed $N_{73} = 592$ and the
   degree vector, and the MET legs do not read $N_{73}$). PS-R31-5
   CONFIRMED with a split: all power statistics are pair-degenerate
   (shell-power pair max rel diff $4.47\times10^{-6}$), but the
   phase-sensitive statistics SPLIT the (j2,j3) pair — $K_{73}$(j2)/
   $K_{73}$(j3) $= 610\times$ s13 / $1462\times$ s36, and j2's
   suppression ratio (0.349 s13 / 3.487 s36) fails the MET bar where j3
   passes — so the MET does NOT re-scope to the pair; the excess is a
   phase effect, j3-specific. PS-R31-6 CONFIRMED with a qualification:
   the suppression gap is real — 16.6× the null-seed spread on s13
   and 17.4× on s36 against each seed's own-null $R$-ratio (17.9× on
   s36 against the cross-seed $R$-ratio 5.3897; see v-rec31 T2 — quote
   both numbers when the ratio is quoted) — and the self-alignment
   holds in the null-weights direction on both seeds, but on s36 the
   mode-weights cross (0.083/0.068) EXCEEDS the null's own value
   (0.058) — the gap is not purely a both-below-both self-alignment on
   s36. Sharpest reduced problem: the residual gap, $R$-ratio
   5.30/5.39 vs suppression 4.70/4.57. Next attack: the self-alignment
   effect as the run-32 mechanism question; j2's s36 suppression
   (3.487, just below the 3.5/4 bar) as the boundary case. The packet's
   negative control is a real executed control (same binary, changed
   input: s13_j4 diffuse mode instead of s13_j3, changed output:
   suppression 0.5499 vs 4.7010) — executed during packet building,
   disclosed in the blemish WITH its timing (2026-12-08 09:15:49 UTC,
   matching the log mtime). Checker 42/42 PASS.
3. **D-3103a KILL — NARROWED grade: single-mode trajectory only,
   C/F3/I1 (R31-3 + v-rec31 R1).** A substantive KILL, C/F3/I1 as a
   negative result — on mode 4's OWN single-mode trajectory. $r_1 =
   2.1999779171735180\times10^{-7}$ at iteration 64 (= the returned
   value, selection cost $r_1$/best $= 1.0000000084$ as filed,
   $1.0000000085$ on v-rec31's recomputation — immaterial rounding,
   v-rec31 T4) within 10% of the floor $F = 2.19992\times10^{-7}$
   ([1.98e-7, 2.42e-7]); the frozen rule fires KILL. $r_1$ IS the true
   single-mode minimum (history npz minimum
   $2.199977898574010\times10^{-7}$ at argmin 64; the solve-log exit
   warning independently confirms best_iteration 64 with
   best_accuracy $2.19997789857401\times10^{-7}$ over the full
   1200-iteration scipy run). $r_1$ is NOT in the NOTDONE gap
   (1.1e-7, 1.98e-7); the gap attack is pre-registered for run 32.
   **The grade covers ONLY $r_1$ in-band on mode 4's OWN single-mode
   trajectory (tol $= 10^{-10}$, maxiter 1200, per-mode best-iterate
   selection, best at iteration 64). It does NOT cover a general
   stagnation claim about mode 4 — mode 4 reached
   $3.45\times10^{-8}$ in the coupled 3-mode block — and it does NOT
   retract the run-30 finding that the run-30 returned residual WAS a
   mean-based selection artifact. The reason's "selection-artifact
   refuted" is to be read as "the single-mode floor is not explained
   by mean-based selection", nothing wider.** (v-rec31 R1, carried
   verbatim.) Mode 4 genuinely stalls even alone on its own
   trajectory; the desk "attained-value" argument (single-mode attains
   the 3-mode $3.45\times10^{-8}$) is refuted by the lane. The
   adjudication already scopes it this way; this record pins that
   scoping so the KILL is never cited as a general stagnation finding.
   Control PASS (single-mode j=0 eig −8.93e-10, j=1 eig 0.02033, rel
   diff 2.01e-06; mode-4 returned residual 2.99e-07 < 1e-6; Gram
   4.00e-15). Price gate: the PS-R31-7 reading was frozen in
   `d31c_gate_reading.md` BEFORE the target launched (rate = in-run
   single-mode control's 0.904 s/iter, no 1/3 factor; projection
   2,188.2 s ≤ 7200 s; actual target wall 1988.3 s, peak RSS 1488.5
   MB). Caveat, filed as a lesson (R31-F-1011): the target's actual
   per-iteration rate was ~9.2 s/iter blended — ~10× the control rate
   — so the projection held only because the iteration count (214)
   came in far below maxiter (2400); the rate extrapolation across
   tolerances is unvalidated. The gate is satisfied on its own terms
   (the gate's letter was followed and the job finished inside the
   cap); the caveat is a run-32 gate-design requirement. Record
   corrections: EXP-3103's "mode 3 first single" label is wrong
   (first single = assembled mode 1, eig −8.93e-10; mode 3 is already
   in $Y_{\mathrm{prev}}$) — the verdict reads mode 4 and is
   unaffected; **`d31c_result.json` carries no `freeze_sha256` field**
   (record gap — EXP identity by name plus the gate-reading file).
   **EXP-3103 identity (v-rec31 R2):** sha256
   `56e64940d4e3c67a55c2dde692adfbcc51e21af0222636ffd4df7aa742355f50`,
   freeze 2026-12-08 08:10 UTC, baseline `89059a3`, conda Python
   3.11.16 / NumPy 2.4.6 / SciPy 1.17.1. Do NOT silently edit
   `d31c_result.json` to add the field — the EXP sha is carried here
   instead. The in-lane checker first ran under conda Python (the
   target's binary); it was re-run under system Python 3.12.3 during
   packet building (log mtime 2026-12-08 09:15:49.517 UTC, matching the
   blemish's 09:15:49 UTC) with an identical 31/31 result — the binary
   difference is real (conda sha `291fae6b…` vs system sha
   `e50d468e…`), the checker was not weakened (same 31 checks, same
   pass list), and the timing is disclosed in the blemish. PS-R31-7
   SETTLED as a procedure, REGISTERED as a live lesson. PS-R31-8
   CONFIRMED: the gap is unpopulated and the attack is pre-registered.
   Next attack (frozen rule, only on this outcome): the
   preconditioner/orthogonalization mechanism, revived by the KILL.
   Per-mode re-selection of the FULL block is NOT the next attack
   (that was the MET branch). Checker 31/31 PASS.
4. **D-3105a NOTDONE — rescaled control gate FAILED, no grade
   (R31-4).** The rescaled control gate FAILED: 211 distinct solutions
   (need 277); 73 paths `at_infinity`, 6 `terminated_max_extended_steps`,
   all 79 failed at the endgame stage. The rescaled system is verified
   correctly built (G(x/s)==F(x) to 3.15e-16; Julia evaluation to
   9.85e-16; `F_R_scaled = System([...])`, double-double engages —
   PS-R31-9(a) DONE) and the seed is fixed (identical failed sets +
   $N_{\mathrm{sol}}$ across the repeat), so this is a property of the
   rescaled tracking, not a harness failure: the extremal-geomean
   rescale breaks default-tolerance tracking. The tight solve was NOT
   run — its premise (a trackable rescaled system) is not established.
   Extremal matching by COORDINATE (full complex arithmetic,
   re-verified by the checker 24/24): y135 ABSENT (nearest distinct
   2.0 away — its mirror image y221), y221 PRESENT (nearest
   1.64e-10, rep path 287); min pairwise full-complex $y$-separation
   2.65e+06. The decide v1 reason was inverted (`.real`-only matching
   + reasoning by rescaled path index) and was fixed and re-run before
   the packet was built (R31-F-1013). PS-R31-9(b) is PARTLY MOOT (no
   tight failure stages exist) and PARKED as a run-32 harness question
   (capturing the pre-conversion TrackerCode needs a custom track
   call, not solve()): what is recorded is that all 79 rescaled-control
   failures carry `steps_eg > 0` ("endgame" by the steps_eg criterion),
   including the 6 `terminated_max_extended_steps` (a tracker code) —
   so the criterion does NOT separate tracker-code failures from
   endgame determinations; the raw per-path fields ($t$, accuracy,
   residual, condition, $\omega$, $\mu$, accepted/rejected steps) are
   filed for all 290 paths. The disposition — "parked inside its
   register row" — is adequate (v-rec31 11d): no tight failure stages
   exist to record, the limitation is stated with its decider and its
   timing, and nothing further could have been recorded this run.
   PS-R31-10 REGISTERED as corrected: the proposition as literally
   stated (index membership) is a category error — rescaled path
   indices do not label the extremals. Next attack: the rescale itself
   — a rescaling that keeps the bulk trackable (scales anchored on the
   full solution set); the frozen rescaled-3b attack presupposes a
   trackable rescale, which does not exist. Checker 24/24 PASS
   (skeleton). **LOST correction (v-rec31 R3):** the first rescaled
   control run's per-path records were never written (JSON crashed on
   NaN in failed-path diagnostics). The adjudication and close report
   state that the first run's "summary line survives in
   `e31b_ctrl.log`" — that is inaccurate as written: no first-run
   (56.7 s) log line survives in any file of the run-31 tree; the
   filed log line is the re-run's (solve wall 56.896 s), and the 56.7 s
   figure survives only as the reports' own assertion. The LOST
   accounting itself is sound: the re-run is identical and fully filed;
   no grade depends on the lost records.
5. **Cut lanes, carried as record (R31-5).** E-31a CUT (probe execution
   needs Brandon's word; EXP-3104 vacant by design). A-31a CUT
   (execution is a queued loosening question; the $B=10^5$ standalone
   packet was already filed, A-30a MET). Carried CORRECTED expected
   table: ball 1 $8.397\times10^{-11}$, ball 0
   $1.163\times10^{-10}$; headrooms $84\times$/$116\times$; $B=10^6$
   Dirichlet-typical for both. PS-R27-12b stays CLOSED-unaffordable
   (no component-list lane); PS-R18-4 SETTLED as blocked-by-closure;
   AM-PENDING-R23-1 still QUEUED.
6. **Recount + pattern-seeker (R31-6, R31-7).** 90/45/27/14/4 UNCHANGED
   (eighteenth straight run unmoved). No lane claims a gap closed:
   D-31a KILLs a mechanism within G-D3, D-31b METs a mechanism within
   G-D3, D-31c KILLs a selection artifact within G-D3, E-31b NOTDONEs
   — none names a gap-closure condition from the ledger. G-D3 stays
   open; G-E5 stays open. All 12 propositions disposed (12 register,
   0 park-as-standalone, 0 kill) in `coord/PROPOSITIONS.md` and
   `coord/PS_ANSWERS.md`, table filled BEFORE the close report
   (v-rec29 T1). PS-R31-11 CONFIRMED: the two concentrations are
   uncorrelated (Pearson $r = -0.156$, Spearman $\rho = -0.007$,
   recomputed from the filed lane $PR_{34}$ values + desk $PR_{73}$
   table; the lane's in-run $PR_{73}$ values reproduce the desk
   pair-labels exactly) — neither lane's verdict constrains the
   other's. PS-R31-12 CONFIRMED: per-lane selected-vs-trajectory
   statements filed (D-31a TV 0.319/0.299; D-31c full histories;
   E-31b failed-set + missing y135); the 50%-set overlap index-set
   defect confirmed from `desk31a_oq.py` (dom30/dom34 are index sets
   into DIFFERENT transfer-set enumerations) — a second vacuity beyond
   the disjoint-vector reason. Standing rule for run 32: verdicts must
   read trajectories/distributions, not selected quantities alone.
7. **Desk predictions (R31-8).** D-31a desk predicted KILL → KILL;
   D-31b desk predicted MET → MET; D-31c desk said both branches live
   → KILL; E-31b desk said the rescale improves the Jacobian condition
   → the rescale broke default-tolerance tracking (control gate FAILED,
   tight NOT run). Three of four desk predictions agree with the
   outcomes; the E-31b desk prediction (a better-conditioned system
   tracks better) is refuted as a prediction about the rescaled
   tracking — the condition improvement (1.5e26 → 4.4e16) did not
   survive the tracker.

## v-rec31 findings (fixed 2026-12-08, before merge)

- **R1 — D-31c KILL grade narrowing (blocking for merge as written).**
  See ruling 3 above: the grade covers ONLY $r_1$ in-band on mode 4's
  own single-mode trajectory; it does NOT cover a general stagnation
  claim, and it does NOT retract the run-30 mean-selection-artifact
  finding. Fixed: the narrowing is pinned verbatim in ruling 3.
- **R2 — D-3103a EXP identity.** `d31c_result.json` carries no
  `freeze_sha256` field (verified: grep returns 0; the key list
  contains no such field), and it also lacks the other fields
  EXP-3103's frozen output list names (`freeze_utc`, `git_sha`,
  `versions` — the values live only nested under `target`/`history`/
  `control_reproduction`, or in the logs). Fixed: ruling 3 carries
  EXP-3103 sha256
  `56e64940d4e3c67a55c2dde692adfbcc51e21af0222636ffd4df7aa742355f50`,
  freeze 2026-12-08 08:10 UTC, baseline `89059a3`, conda Python
  3.11.16 / NumPy 2.4.6 / SciPy 1.17.1. Do NOT silently edit
  `d31c_result.json`.
- **R3 — E-31b first-run summary sentence.** See the correction in the
  header and in ruling 4: no first-run (56.7 s) log line survives in
  any run-31 file; `e31b_ctrl.log` holds only the re-run's line (solve
  wall 56.896 s); the 56.7 s figure survives only as the reports' own
  assertion. Fixed: corrected here.
- **R4 — This file's contents.** (a) Rulings R31-1..R31-8 as
  adjudicated, with R31-3 carrying the R1 narrowing; (b) the
  re-verified shas above; (c) the v-rec31 citation (CONDITIONAL GO,
  `swarm/run31/w-rec31/Vrec31_REPORT.md`, sha256
  `995c778e3f591ab2f0451c91e5b2bd444bb811757f3a493ad387db2ccb96c595`);
  (d) the run-32 registrations below; (e) the R3 correction and the T1
  route note below.
- **T1 — Packet route as built is `certificate`; EXP-3101/3102 named
  `rerun`.** EXP-3101 and EXP-3102 name the packet route `rerun`, but
  `build_packets31.py` built all three filled packets on the
  `certificate` route (separate checker under system Python 3.12.3,
  binary sha `e50d468e…`, vs the conda target binary `291fae6b…`).
  `check_record.py` accepts either route and passes rc=0 on all four;
  the certificate evidence is strictly stronger than a rerun here
  (independent re-derivation under a different binary), and v-rec31
  independently re-derived the statistics from the raw eigvecs with
  difference 0.0. No verdict is affected. Fixed: stated here as the
  route as built (`certificate`), so no future reader takes the packets
  for reruns.
- **T2 — The 17.9× gap/spread figure uses the cross-seed $R$-ratio.**
  The filed "gap is 17× the null-seed spread" is 16.6× on s13 and
  17.9× on s36 when the s36 gap is computed against the cross-seed
  $R$-ratio 5.3897 (vs s13 $R^U$); against s36's own-null $R$-ratio
  5.3663 it is 17.4× (gap 0.7958, spread 0.0457). Both are real and
  both are far above noise; the "gap is real" conclusion is unaffected.
  Fixed: stated here with both numbers; ruling 2 quotes both.
- **T3 — No coordinator tool log is filed.** v-rec31 searched
  `swarm/run31/` and the workspace for a coordinator tool log and
  found none, so the three failed exec calls (exitCode 1, 1, 2) named
  in the task cannot be mapped to artifacts from the record. Every
  artifact the close report names is present in files and re-verifies
  (all lane results, checkers, packets, reports, dispositions), so no
  missing artifact is detectable — but the mapping itself is
  unverifiable. Filed as a run-32 requirement: file the coordinator
  tool log in run 32 (same item as v-rec30's T-item; it recurs).
- **T4 — Selection cost rounding.** The filed selection cost
  1.0000000084 vs v-rec31's recomputation 1.0000000085 ($r_1$ /
  best-accuracy $= 2.1999779171735180\times10^{-7} /
  2.19997789857401\times10^{-7}$). Difference $10^{-10}$ relative;
  immaterial. No change needed; both values stated in ruling 3.
- **T5 — Skeleton packet wording (precedent, no change).** The
  D-3105a skeleton `review.json` lists all six runs with
  `actuallyExecuted: false` and "not executed yet; no record exists",
  although the rescale/verify/control/repeat/decide/checker all ran
  with logs in the lane dir. That is the run-26/27/28/29/30 skeleton
  form, carried deliberately; the NOTDONE verdict lives in
  `e31b_result.json` and the verifier report, and the checker passed
  24/24. Keep the precedent; no change.
- **T6 — Settling-test timing wording.** `PS_ANSWERS.md` dates the
  coordinator's post-lane verification "`coord/ps31_settle.py`, exit
  0, 2026-12-08 ~09:10 UTC"; the filed mtimes are `ps31_settle.py`
  09:05:48, `ps31_settle_result.json` 09:07:16,
  `ps31_j2supp_result.json` 09:08:13 UTC. The "~09:10" is approximate
  and the substance (post-lane, before close, cited as verification
  not lane evidence) is correct. No change needed beyond noting the
  file-evidenced times here.

## Pattern-seeker dispositions (filled at close)

`swarm/run31/coord/PS_ANSWERS.md` and the `coord/PROPOSITIONS.md`
summary table are filled for all 12 rows at close (no PENDING remains):
PS-R31-1 CONFIRMED (pair-counting / top-2 redundant), PS-R31-2
CONFIRMED ($PR$-specific KILL), PS-R31-3 CONFIRMED (tightest margin
top-2 s13; max leg hostage to j1), PS-R31-4 CONFIRMED ($C_{73}$ cap
1.85; $N_{73} = 592$, not 496), PS-R31-5 CONFIRMED with a split
(pair-degenerate powers, phase-split $K_{73}$), PS-R31-6 CONFIRMED
with a qualification (gap real; s36 mode-weights cross), PS-R31-7
SETTLED as a procedure (gate frozen before launch), PS-R31-8
CONFIRMED (gap unpopulated; attack pre-registered), PS-R31-9(a)
CONFIRMED (System build, double-double engages), PS-R31-9(b) PARKED
inside its register row (TrackerCode capture as a run-32 harness
question), PS-R31-10 REGISTERED as corrected (index-membership
category error), PS-R31-11 CONFIRMED (concentrations uncorrelated),
PS-R31-12 CONFIRMED (selected-vs-trajectory rule). v-rec31 11g
verified: 12 register in both files, zero PENDING, dispositions agree
between the two files including the split dispositions.

## Run-32 registrations (carried, not merged as rulings)

- D-31a next attack: s36_j2 tail-heaviness ($n_{90} = 26$ at $PR =
  6.82$) as the next statistic to explain; re-freeze questions —
  strike the redundant top-2 leg, margin-grade the max leg. A
  statistic that separates j0, or a different mechanism for the
  seed-disagreement.
- D-31b next attack: the residual gap ($R$-ratio 5.30/5.39 vs
  suppression 4.70/4.57) as the sharpest reduced problem; the
  self-alignment effect as the run-32 mechanism question; j2's s36
  suppression (3.487, just below the 3.5/4 bar) as the boundary case.
- D-31c next attack: the preconditioner/orthogonalization mechanism
  revived by the KILL; the NOTDONE-gap attack is pre-registered (the
  gap (1.1e-7, 1.98e-7) is unpopulated); gate-rate pricing must be
  done at the target tolerance — the run-31 gate's rate extrapolation
  across tolerances is unvalidated (R31-F-1011). Per-mode re-selection
  of the FULL block is NOT the next attack (that was the MET branch).
- E-31b next attack: the rescale itself — a rescaling that keeps the
  bulk trackable (scales anchored on the full solution set); the frozen
  rescaled-3b attack presupposes a trackable rescale, which does not
  exist. PS-R31-9(b) TrackerCode capture as a run-32 harness question
  (needs a custom track call, not solve()).
- A-31a $B = 10^5$ CF test: execution still a queued loosening
  question for Brandon's word; the CF correction must be carried into
  the test execution's expected table (ball 1
  $8.397\times10^{-11}$, ball 0 $1.163\times10^{-10}$).
- PS-R27-12b reopen condition (frozen): a route priced ≤ 7200 s
  producing a component list for the full $I_{\le 7}$ system, or
  Brandon's word.
- PS-R18-4 SETTLED as blocked-by-closure. PS-R19-8 DECIDED on the
  $PR_{34}$ statistic in run 31 (with PS-R31-1/2/3 qualifications) —
  no longer an open question. AM-PENDING-R23-1 still QUEUED for
  Brandon's word.
- Lesson prefix for run 32: R32-F-1017 / R32-S-570.
- Run-32 process requirement (v-rec31 T3): file the coordinator tool
  log, so failed exec calls can be mapped to artifacts from the record.
