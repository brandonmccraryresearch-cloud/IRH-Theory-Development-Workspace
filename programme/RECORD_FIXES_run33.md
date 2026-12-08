# RECORD_FIXES_run33.md — IRH run 33 end-of-run record

Branch `run33/record-end`, cut from main `87f3698` (the run-32 merge).
Adjudicated run-33 rulings: `swarm/run33/adj/ADJUDICATION.md`
(sha256 `e2290cbe562376ef0d13cc97e296bd8dd19243a6e798741daafc8fe451cf3514`).
Record verification: `swarm/run33/w-rec33/Vrec33_REPORT.md`
(sha256 `c2fcf90f0388913a3c4fcdb1e4b48bac30d491eb7c33b77de6287a0c374fd6c5`)
— CONDITIONAL GO: one mechanical pre-merge record fix (R1), no
blocking finding, no verdict changes; merge proceeds on the fixed
record. Close report: `research/vertex-ai-run/RUN33_REPORT.md`
(sha256 `9f78eb9bef0945c608781bbfa8c76b50ecc9edf033c942c4bc503cd4cf866fb2`).
Pattern-seeker dispositions: `swarm/run33/coord/PS_ANSWERS.md`
(sha256 `d2acf4b17a6660e59cbbf37f7c5a1e584d4822753169e970de3702018b17a17e`).
Recount: `swarm/run33/adj/recount_run33.txt`
(sha256 `c53fd5ad4db9624919766282e34b3f1351bf54b04157ca87e8994f2c8fc77335`).
Review packets: `swarm/run33/w-gd3/review_D-3301a/review.json`,
`swarm/run33/w-gd3/review_D-3302a/review.json`,
`swarm/run33/w-gd3/review_D-3303a/review.json`,
`swarm/run33/w-ge5/review_D-3305a/review.json`
(4 packets PASS `check_record.py`; D-3303a is a skeleton only —
outcome inconclusive, grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only. **Run 33
was closed by a single coordinator** (single operator, depth 2; no
rescue needed — the coordinator completed with a final answer).
**LOST: no lane verdict depends on lost material.** No restart fell
during run 33 (boot 2026-12-08 09:46 UTC; uptime ~2 h at close). A
restart fell AFTER the close, ~12:00 UTC on 2026-12-08, during the
v-rec33 R1 fix (see the R1 section below): it wiped the
`/usr/local/bin` symlinks; they were restored via
`~/workspace/tooling/local-installs/restore_symlinks.sh` (rc=0) and
tool versions re-verified (Julia 1.11.7, conda Python 3.11.16, msolve
present) before the packet rebuild; no lane data was affected
(workspace files intact; the `/tmp` fix snapshots survived).
**Single-operator caveat (every grade):** the run-33 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-33 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 87f3698 | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run33/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Twentieth consecutive run with the count unmoved; runs 14–33
have closed zero gaps. Three claims graded at C/F3/I1 (D-3301a KILL,
D-3302a MET, D-3305a KILL); one NOTDONE with no grade (D-3303a). No
claim upgraded to B/F2 this run (single-operator cap).

## Re-verified shas (v-rec33, re-hashed by the verifier)

- EXP-3301: `10c073a43b45f22297900c377cc511c8df6f64737494c08bbf276b9079b5b3c0`
- EXP-3302: `7cd026397962397f9ad6e6a898e52306ccccb3ff1caea3d4a6c64b0c19a8cdfe`
- EXP-3303: `e2a03fe18cf1e953bf35a8ba7d696e75451f9d83f99fddccd5a2e554828bfc28`
- EXP-3305: `43946d639475398f65d17ea7a72dc9cfede6aca36f6449a57bb8790b881e4128`
- Agenda `RUN33_AGENDA_REFRAMED.md`: `5c6beb6ab0f15d3c172ee20532ef5bd7cd9787b476c30130900180b0b0bd825d`
- Frozen `recount.py` (`swarm/run19/w-rec19/recount.py`): `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`
- `check_record.py` (frozen um-1 script): `625562641f970657a1965c11f081e6bbb5085fc76cad3f9e5ff2a3bfe396ea8a`
- Inventory at `87f3698`: `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d`
- v-rec33 independent re-derivation: `swarm/run33/w-rec33/vrec33_rederive.py` (sha256 `696aa7fdfec4d456a8c437ed23c65a061a6dfa7b43636083e2b316fbad4deade`), 87/87 PASS, system Python 3.12.3, exit 0

## Record rulings (this run — flag prominently)

1. **D-3301a KILL — tail-heaviness is a j2 property at every depth,
   C/F3/I1 (R33-1).** A substantive KILL, C/F3/I1 as a negative
   result. $H_{99}$(j0) = 6.6232 / 5.1678 (rank 2 of 6 on s13, rank 4
   of 6 on s36), while j2 is the maximum on BOTH seeds (13.0519 s13,
   margin 1.9706×; 25.6453 s36, margin 2.0406× ≥ 1.5×, > 10) — the
   frozen rule fires KILL. All 12 $H_{99}$ / $H_{95}$ / $H_{34}$ /
   $PR_{34}$ values recomputed by v-rec33 from the filed eigvecs with
   independent code (max rel diff < 1e-9). Control PASS (30-tops
   reproduce the D-30a JSON exactly, max diff 0.0, labels 12/12;
   $PR_{30}$ desk rel diff 0.0; $H_{30}$ desk rel diff 0.0; desk
   agreement max $H_{99}$/$H_{95}$/$H_{34}$ rel diff 0.0 — the 1% gate
   satisfied in-run). Checker 34/34 PASS (system Python 3.12.3).
   **PS-R33-4 CONFIRMED: MET is dead as frozen** — it needs
   $H_{99}$(j0) to rise 51.0%/93.5% above the desk values while
   EXP-3301 §(c) sends any in-run $H$ differing from the desk by more
   than 1% relative to NOTDONE; D-33a is a KILL-or-NOTDONE lane as
   frozen. The re-freeze removing the $H$ 1% gate is a LOOSENING
   question queued for Brandon's word — NOT applied. PS-R33-1
   CONFIRMED: $H_{99}$ re-labels the same KILL at a deeper quantile
   (the PS-R31-2 datum at 99%), not a new mechanism discovery.
   PS-R33-2 CONFIRMED: the s13 margin-grading is desk-fitted — 1.5×
   sits between the second/third margin 1.1555× and the max 1.9706×
   on s13, and BELOW both demonstrated margins on s36
   (2.0406×/2.1741×); the ">10" threshold sits between j0's 6.6232
   and j5's 12.5676; EXP-3301's "the 1.5× margin splits the
   demonstrated margins 1.97×/2.04×" is false as written. PS-R33-3
   QUALIFIED: the agenda's "on s13 the profiles do not cross" is
   FALSE — s13 j0−j2 cumshare differences at k=10/15/20/26 are
   +0.0020/−0.0046/+0.0057/+0.0126 (TWO sign changes); corrected at
   close to "cross twice at near-tie margins"; the reconciliation is
   definitional (two measures reading different aspects of the same
   sorted profile), not a mechanism. PS-R33-12 CONFIRMED: the verdict
   is "desk arithmetic reproduced in-run", not an independent
   confirmation. The desk's "$H \in [1, 432]$" range is false
   (recomputed minimum $H_{34}$ over the 12 rows is 0.8893). The
   packet's negative control is a real executed control (permutation
   [5,1,2,3,4,0] swaps exactly: permuted j0-slot 1.109385 = target
   j5, permuted j5-slot 1.435027 = target j0) — executed during packet
   building, disclosed in the packet blemish WITH its timing
   (2026-12-08 11:44:15 UTC, matching the log mtime 11:44:15).
   Next attack: the mechanism question itself — what separates the
   seeds, since the tail does not (only if a specific mechanism
   candidate emerges). Checker 34/34 PASS.
2. **D-3302a MET — the s36_j3 overstatement is concentrated,
   C/F3/I1 (R33-2).** A substantive MET, C/F3/I1. $D$ = 0.017149,
   $C_3$ = 0.4201 ≥ 0.35, $N_D$ = 13.63 ≤ 20 on s36_j3 — the frozen
   rule fires MET. Top carriers are the exact $\pm q$ doublets
   $\pm(3,1,2,-4)$ ($t$ = +0.022104 each) and $\pm(-5,1,-2,0)$ ($t$ =
   +0.016921 each); $D_{\mathrm{check}}$ 1.39e-17. $f$ =
   0.0765/0.2155, asym = 5.788/13.894; s13_j2 $W$ = −0.1787, $f$ null
   (control case). Control PASS (ps31_settle $U$ table worst rel diff
   0.0, tol 1e-9; D-32b $f$/asym worst rel diff 0.0, tol 1%). Checker
   28/28 PASS (system Python 3.12.3). PS-R33-5 QUALIFIED: the doublet
   story overstates — the top-4 $|t|$ sum exceeds net $D$ 3.15×/6.25×
   (null 2902/2903); $C_3$ cuts an exactly-tied doublet
   ($|t_{484}-t_{91}|$ = 6.9e-16). Honest gloss: "the top-4 $|t|$
   terms (two $\pm q$ doublets) dominate $\sum|t|$ while the net $D$
   is a cancellation remainder". PS-R33-6 CONFIRMED: the $C_3$/$N_D$
   thresholds are desk-fitted AND sign-blind — s13_j3 null 2903 ($D$
   = −0.013040, an understatement) passes BOTH MET thresholds on one
   null seed ($C_3$ = 0.3589, $N_D$ = 18.60); only the
   mean-over-null-seeds convention keeps it out, so that convention
   is load-bearing and is stated explicitly. PS-R33-7 QUALIFIED: the
   $W > 0$ precondition is genuine as rule text but dead as frozen
   for the verdict case (s36_j3 $W$ = 3.6920 > 0; the filed
   negative-$W$ instance s13_j2 is a control case only); it is not
   presented as live protection in-run. The MET does NOT close G-D3:
   it localises the mechanism quantitatively. Next attack: WHY j3's
   s36 weights are large exactly where the null's per-$q$ (73,73)
   share is substantial and the null's own weights are tiny —
   reckoning with the cancelling background, not just the doublets.
   Checker 28/28 PASS.
3. **D-3303a NOTDONE — control failed, harness unvalidated, no grade
   (R33-3).** The single-mode control FAILED on exactly one of its
   four pass criteria: returned residual mode 4 = $1.613239\times
   10^{-6}$ > $10^{-6}$ (eig mode 4 = 0.020330040843702737, rel diff
   2.009e-06 ≤ 1%; Gram max offdiag 3.9968e-15 < 1e-6; exit 0; 2
   singles). EXP-3303 line 7: "or NOTDONE (harness unvalidated)" —
   the harness is unvalidated and the target (maxiter 1200, tol
   $10^{-10}$, $c_{\mathrm{pre}}$ = 0.6) was NOT launched. No grade
   without a passing control; NOTDONE, no grade, is the only correct
   verdict (v-rec33 11c). The price gate PASSES (measured true-count
   rate 0.855875 s/iter; projection 2084.1 s ≤ 7200 s) but is moot —
   the control is the harness validation, and it failed. Checker
   38/38 PASS (system Python 3.12.3) on the NOTDONE record. This is
   NOT presented as a stagnation finding: the returned residual is a
   single-mode control observation, and no verdict is drawn from it.
   The control is a BIT-IDENTICAL reproduction of the run-32 control
   on the verdict quantity (returned residual
   1.6132390868199008e-06, best at iteration 73, flat through 400;
   eig and Gram identical; mode-1 best accuracy differs by 2.65e-23,
   one ulp): the harness seeds are deterministic, so the re-run
   reproduces the run-32 control rather than testing fresh random
   starts. **D-31c tolerance confound handled (record correction
   25):** the passing D-31c control ran at tol 3e-7, NOT the target
   tolerance; the D-32c control is the only filed control at (tol
   1e-10, maxiter 400, $c_{\mathrm{pre}}$ = 0.6). The 5.40× worsening
   (recomputed 5.3994×) is NOT attributed to $c_{\mathrm{pre}}$ alone
   (tolerance AND $c_{\mathrm{pre}}$ AND starts differ). PS-R33-8
   QUALIFIED: "PASS live" violates the same-channel rule — its only
   evidence is the D-31c TARGET trajectory at tol $10^{-10}$ with
   $c_{\mathrm{pre}}$ = 1.0 ($r_1$ = 2.199978e-07, best at iteration
   64), not a $c_{\mathrm{pre}}$ = 0.6 control; fresh starts are the
   only candidate the lane could have evidenced, and the
   deterministic re-run cannot evidence them. PS-R32-8 stays PARKED.
   Next attack: the EXP-3303 §(e) lever (identity-preconditioner
   probe, $M$ = None at tol $10^{-10}$, maxiter 400, same four
   control criteria, or a different eigensolver), run 34. **Rate
   phrasing correction (same inversion as run-32 R6):** the
   adjudication writes "800 true iterations / 684.7 s" for the
   0.855875 s/iter rate — the division as written is 1.168 iter/s;
   the correct orientation is 684.7 s / 800 true iterations =
   0.855875 s/iter (control wall 684.7 s, confirmed from
   `d33c_ctrl_result.json`). The number 0.855875 and the projection
   2400 × 0.855875 + 30 = 2084.1 s are correct; only the phrasing in
   the adjudication was inverted. The close report writes it
   correctly ("2400 × 0.855875 + 30 = 2084.1 s").
4. **D-3305a KILL — the rescaled 3b does not recover the extremals,
   C/F3/I1 (R33-4).** A substantive KILL, C/F3/I1 as a negative
   result. The rescaled 3b returns 275 distinct solutions (≥ 275,
   seed-fixed: the repeat returns identical failed sets [30, 36, 120,
   135, 146, 148, 156, 227, 228, 237, 273, 274, 277, 288, 290] and
   identical $N_{sol}$ = 275; codes success 275, `at_infinity` 6,
   `terminated_accuracy_limit` 6, `terminated_max_extended_steps` 3),
   but BOTH rescaled extremals are absent by full-complex coordinate
   matching within 1e-6: y135 nearest distinct 2.92e+06 (rep path
   79), y221 nearest distinct 3.05e+06 (rep path 79) — complete
   absences at $O(10^6)$ coordinate scale, not near misses. The
   frozen rule's KILL leg fires: both absent AND $N_{distinct}$ ≥
   275. v-rec33 recomputed the matching independently (y135 nearest
   2.9213e+06, y221 nearest 3.0517e+06, rep path 79). The rescaled
   system is verified correctly built (parse-back 2.22e-16, tol 1e-15;
   Julia evaluation 7.66e-16, tol 1e-9; `F_R_scaled = System([...])`)
   and the seed is fixed, so this is a property of the rescaled 3b
   tracking, not a harness failure. The rescaled control re-run
   reproduces the run-32 control exactly (277 distinct, identical
   failed 13). The two extra 3b failures vs the control are at the
   extremal-adjacent indices 135 and 273. PS-R33-9 REFUTED (disposed
   KILL): the harness route as frozen cannot produce its
   settling-test evidence — `starts[i]` is a (MixedCell, Vector)
   tuple (`polyhedral.jl:70`) and `track!` takes `x::AbstractVector`,
   so the call fails on the argument type (MethodError filed in-run:
   no method matching `track!` with a Tuple argument); the field
   paths `generic_tracker.tracker` / `toric_tracker` are CORRECT
   (verified against the installed HC.jl 2.24.1 source and by the
   in-run resolution to a plain Tracker). Any re-posed call needs a
   RE-FREEZE, not a script edit. PS-R33-11 QUALIFIED: the MET
   extremal leg was near-dead, not live-but-undemonstrated — the 3b
   lost exactly the extremal-adjacent paths 135/273 alongside the
   control's 13, and the extremal cond stays ~1e26 under the rescale.
   Checker 40/40 PASS (system Python 3.12.3). Next attack: a
   different placement route (exact arithmetic on the extremal
   equations, or a different tolerance scale), framed as a run-34 lane
   only if a specific route is priced ≤ 7200 s.
5. **Cut lanes, carried as record (R33-5).** E-33a CUT (probe
   execution needs Brandon's word; EXP-3304 vacant by design). A-33a
   CUT (execution is a queued loosening question). Carried CORRECTED
   expected table: ball 1 $8.397\times10^{-11}$, ball 0
   $1.163\times10^{-10}$; headrooms $84\times$/$116\times$; $B=10^6$
   Dirichlet-typical for both. PS-R27-12b stays CLOSED-unaffordable
   (no component-list lane); PS-R18-4 SETTLED as blocked-by-closure;
   AM-PENDING-R23-1 still QUEUED. Queued loosening questions needing
   Brandon's word: $H_{34}$ 1% gate removal, E-29a probe execution,
   A-33a $B=10^5$ CF test execution, D-30b gate/threshold re-freeze,
   the two run-16 rule-loosening amendments, pattern-seeker
   quick-check allowance (1→10 CPU-min, 1→4 GB).
6. **Recount + pattern-seeker (R33-6, R33-7).** 90/45/27/14/4
   UNCHANGED (twentieth straight run unmoved). No lane claims a gap
   closed: D-33a KILLs a mechanism within G-D3, D-33b METs a mechanism
   within G-D3, D-33c NOTDONEs, E-33b KILLs a mechanism within G-E5 —
   none names a gap-closure condition from the ledger. G-D3 stays
   open; G-E5 stays open. All 12 propositions disposed (10 register,
   1 park, 1 kill) in `coord/PROPOSITIONS.md` and
   `coord/PS_ANSWERS.md`, table filled BEFORE the close report
   (v-rec29 T1). PS-R33-8 is the single park: its settling test
   (fresh starts at the control invocation) did not run. PS-R33-9 is
   the single kill: the frozen harness route is dead (tuple-type
   barrier); any re-posed call needs a re-freeze. The $H$ 1% gate
   removal stays a queued loosening question for Brandon's word.
   Standing rule for run 34: verdicts must read
   trajectories/distributions, not selected quantities alone.
7. **Desk predictions (R33-8).** D-33a desk predicted KILL → KILL;
   D-33b desk predicted MET → MET; D-33c desk predicted NOTDONE at
   the control gate (modal; PASS live) → NOTDONE (the control failed
   again, bit-identically — the desk's modal prediction agrees, and
   the "PASS live" reading is corrected by PS-R33-8: it violated the
   same-channel rule); E-33b desk predicted KILL → KILL. Four of four
   desk predictions agree with the outcomes — but D-33a/D-33b were
   unfalsifiable as frozen (deterministic recomputation; only
   confirm-the-desk or NOTDONE), so their agreement is "desk
   arithmetic reproduced in-run", not independent confirmation. The
   desk arithmetic errors found by the pattern-seeker ($H$ range, s13
   "do not cross", agenda harness parenthetical misidentifying
   135/221, "1.5× splits the demonstrated margins", EXP-3303 §(d)
   "mode 3 first single", `desk33e_3b_result.json`'s
   `col_unscaled`/`col_full_geo` fields) are corrected in the record
   and do not change any desk prediction's direction.

## v-rec33 findings (fixed 2026-12-08, before merge)

- **R1 — freeze fields missing from 8 in-run auxiliary result JSONs
  (v-rec33 §11g). FIXED by re-running the producers, not by editing
  the JSONs in place.** The frozen rule (EXP-3303 freeze annex)
  requires EVERY result JSON, including auxiliary/control files, to
  carry `freeze_sha256`, `freeze_utc`, `git_sha`, `versions`. Eight
  files carried NONE of the four:
  `w-gd3/d33a/d33a_chk_result.json`,
  `w-gd3/d33a/d33a_desk_result.json`,
  `w-gd3/d33a/d33a_negctrl_result.json`,
  `w-gd3/d33b/d33b_chk_result.json`,
  `w-gd3/d33b/d33b_desk_result.json`,
  `w-gd3/d33b/d33b_negctrl_result.json`,
  `w-gd3/d33c/d33c_chk_result.json`,
  `w-ge5/e33b/e33b_chk_result.json`.
  The fix, applied by the parent at merge time:
  - Patched the four checker scripts (`d33a_chk.py`,
    `d33b_chk.py`, `d33c_chk.py`, `e33b_chk.py`) to write the four
    fields; re-ran all four under system Python 3.12.3 — rc=0,
    34/34, 28/28, 38/38, 40/40 PASS, and all four checker stdout logs
    are byte-identical to the filed `*_chk.log` files (shas
    `256ddb79…`, `e4658a6f…`, `c1185d55…`, `32b77e26…`).
  - Patched the two GD3 negctrl scripts (`d33a_negctrl.py`,
    `d33b_negctrl.py`) to write the four fields; re-ran both under
    conda Python 3.11.16 — rc=0, numbers reproduce exactly
    (permutation swaps 1.109385/1.435027; suppression 0.5499), and
    both negctrl logs are byte-identical to the filed logs (shas
    `46acc400…`, `623852f2…`).
  - Wrote `coord/r1_fix_desk_stage.py` (the patched desk-staging
    path — the lane desk files are staged copies of the reframe desk
    JSONs made by `cp` at lane staging; the targets only read them)
    and re-staged both desk copies with the four fields; the desk
    content itself is untouched (content-minus-fields shas equal the
    reframe desk JSONs: `74bc3efc…`, `2fa95409…`).
  - Re-ran `coord/build_packets33.py` (rc=0, all four packets
    `check_record.py` rc=0) and re-ran `check_record.py`
    independently on all four packets (rc=0 × 4). All seven
    regenerated prov-manifest entries covering the eight files match
    the new result JSONs (verified by direct sha comparison;
    `d33c_chk_result.json` is referenced by no manifest — the D-3303a
    packet is a skeleton, check-only, as filed).
  - **Versions choice (disclosed deviation from v-rec33's
    parenthetical):** v-rec33's fix text says "versions as in the
    matching verdict result JSON". The fix instead stamps each file
    with its PRODUCER's own environment — checkers
    `{"python": "3.12.3"}` (plus NumPy 1.26.4 where the checker
    imports it), negctrls `{"python": "3.11.16", "numpy": "2.4.6"}`,
    desk files `{"python": "3.11.16"}` (the reframe desk
    environment). Reason: stamping the system-Python checkers with
    the conda verdict versions (Python 3.11.16 / NumPy 2.4.6) would be
    false provenance, and the run-33 auxiliary-file convention does
    it the producer's way throughout (`e33b_verify_result.json`
    stamps `{"python": "3.11.16", "sympy": "1.14.0"}`,
    `e33b_negctrl_result.json` stamps its Julia/HC/Python mix,
    `d33c_ctrl_result.json` stamps `{"python": "3.11.16"}`, and the
    desk check stamps `{"python": "3.12.3"}`). All four fields are
    present with correct `freeze_sha256` / `freeze_utc` / `git_sha`
    values (each matching the lane's verdict JSON), satisfying
    v-rec33's verification criterion (a). No verdict, grade, or
    number changes under R1.
  - **Restart during the fix:** a machine restart fell ~12:00 UTC
    on 2026-12-08, between the producer re-runs and the packet
    rebuild (uptime 3 min at 12:03:46 UTC). The first
    `build_packets33.py` re-run failed (exit 1) because the restart
    had wiped the `/usr/local/bin` symlinks (`prov_capture.py`:
    FileNotFoundError `/usr/local/bin/julia`); symlinks were restored
    via `restore_symlinks.sh` (rc=0) and versions re-verified (Julia
    1.11.7, conda Python 3.11.16, msolve present) before the
    successful full re-run. The D-33a/D-33b packets and D-3303a
    skeleton from the partial run were rebuilt identically in the
    full run (rc=0). The producer re-runs themselves completed
    BEFORE the restart (rc=0, byte-identical logs, verified
    post-restart against the pre-fix shas); no lane data was affected.
  - The v-rec32 R5 gap is closed for the E lane (all seven E-33b
    auxiliary files carry all four, as do all verdict-bearing result
    JSONs); it is now closed for the GD3 auxiliary files and all four
    checker outputs as well.
- **T1 — E-33b staging failure count.** The close report and the
  adjudication both say the E-33b staging script had "three failed
  runs". The tool log shows FOUR failed runs (entries 26, 27, 28,
  29 — 3b header, verify.py "Writes" line, verify.jl comment line 5,
  verify.jl "Writes" line), then success on entry 30. Prose count
  only; all four failures are logged with causes. (R33-F-1024's
  "three staging scripts" phrasing is correct — three scripts, not
  three runs.) Fixed: stated here as four.
- **T2 — Recount first-run failure omitted from the close report.**
  Tool-log entry 55 (2026-12-08 11:48, exit 1, `IndexError:
  recount.py needs <inventory.md> [label]`) appears in the tool log
  but NOT in the close report's incident list. Trivially explained
  (missing CLI arg, re-run succeeded, entry 56, exit 0). No failed
  exec is unaccounted for: all 12 exit-1 entries in the tool log
  carry an explanation there.
- **T3 — Desk-check tool-log timestamps.** Tool-log entries 22–23
  timestamp the desk-check script runs at 11:28 UTC, but the file
  mtimes are `ps_r24_9_deskcheck.py` 11:24:18.999, `.json`/`.log`
  11:24:19.190 UTC. The filed-before claim still holds on either
  timestamp (both before the D-33c control at 11:36 and all E-33b
  attempts at 11:38+), and the 29/29 content is verified. The log's
  11:28 timestamps for entries 22–23 are inconsistent with the file
  evidence.
- **T4 — Lessons "exactly once" claim.** The close report and
  tool-log entry 59 claim each lesson appears "exactly once (verified
  by grep)". A naive `grep -c` returns 2 for `R33-F-1022` and
  `R33-F-1025` because `R33-S-578` cross-references F-1022 and
  `R33-S-579` cross-references F-1025. The lesson ENTRIES themselves
  are each exactly once (LESSONS.md lines 3928–3951); only the
  verification claim is sloppy. Next-run line `R34-F-1027 /
  R34-S-580` is recorded (line 3954).
- **T5 — D-3303a skeleton lists executed runs as not-executed.**
  `w-gd3/review_D-3303a/review.json` lists `d33c-ctrl` and
  `d33c-chk` with `actuallyExecuted: false`, "not executed yet; no
  record exists", although both executed (control log
  `d33c_ctrl.log`, checker log `d33c_chk.log`, 38/38 PASS). This is
  the run-26 precedent blemish; no grade depends on it; no fix
  required. `d33c-solve` / `d33c-target` genuinely did not execute
  (target never launched).
- **T6 — Four pre-run reframe desk JSONs lack freeze fields.**
  `desk/desk33a_tail_result.json`, `desk/desk33b_w_result.json`,
  `desk/desk33c_ctrl_result.json`, `desk/desk33e_3b_result.json`
  carry none of the four fields. These are pre-run reframe desk
  evidence, not lane results; the gating desk check
  (`coord/ps_r24_9_deskcheck.json`) carries all four. Listed; no fix
  required. (The lane desk COPIES were fixed under R1 above.)
- **T7 — Close timestamps approximate.** Close artifacts carry
  mtimes 11:48–11:49 UTC (`STATE.md` 11:49:26, `ADJUDICATION.md`
  11:49:56, `RUN33_REPORT.md` 11:49:41) while STATE.md and the tool
  log say "CLOSED ~11:52 UTC". No run-33 file was modified after
  11:52 UTC except v-rec33's own files. Approximate timestamps only.
- **T8 — Boot-time mtime reset on older runs.** 167 files under
  `swarm/run20/`–`swarm/run32/` carry mtimes 09:46–09:57 UTC on
  2026-12-08 (the 09:46 UTC boot). Contents verified unchanged: IRH
  repo `git status` clean, `verify_inputs.py` 43/43 OK on re-run,
  and the frozen shas match (e.g. `d32c_ctrl_result.json`
  `0b645423…`, `d32c_result.json` `31a34af0…` per the EXP-3303
  annex). Zero run-20–32 files have mtime after 11:00 UTC. Not an
  edit — a bulk mtime reset at boot.
- **T9 — `observedBy` attestation.** All packet runs attest
  `observedBy: v-gd3` / `v-ge5`, including the negctrls executed by
  the coordinator during packet building. Literally true under the
  disclosed single-operator role structure (the coordinator is the
  verifier role); the negctrl timings are file-evidenced (mtimes
  11:44:15 / 11:44:49 / 11:47:28 UTC, matching the disclosed times
  exactly).
- **T10 — The reframe's exitCode-1 exec (fuser lock check, 11:09
  UTC) IS explained in the agenda (lines 86, 101); nothing depends
  on it** — the task's "no explanation" premise is not sustained.
  `fuser` exits 1 when no process holds the lock, which is the
  expected no-holder result.

## Failed-exec accounting (complete, all calls)

1. D-33c first control attempt (tool-log entry 24, 2026-12-08 11:29
   UTC, 2.7 s): `ModuleNotFoundError: gd3c_common` — staging missed
   the harness dependency; fixed by copying the run-32 file (sha
   `370bf0fd…`); harness untouched. No data lost.
2. Failed verification exec (tool-log entry 61, retrospective,
   2026-12-08 ~11:26 UTC, exit 1): KeyError `'paths'` on
   `e32b_result.json` — re-verified from `e32b_ctrl_result.json`.
3. Desk-check script first run (tool-log entry 22, 11:28 UTC, exit
   1): `UnboundLocalError` — fixed; 29/29 PASS on re-run.
4. E-33b staging script, FOUR failed runs (tool-log entries 26, 27,
   28, 29, 11:29–11:30 UTC, exit 1): assertion failures on leftover
   run-30/32 references; fixed one by one; all six E-33b scripts
   staged on the fourth run (see T1 — the close report says "three").
5. Decide-stage script first run (tool-log entry 31, 11:30 UTC, exit
   1): wrong variable names assumed; rewritten from the real file.
6. Negctrl staging script first run (tool-log entry 33, 11:30 UTC,
   exit 1): assertion on leftover "d32a" in a docstring; fixed.
7. D-33c control re-run (tool-log entry 35, exit 1): the EXPECTED
   control FAIL (returned residual 1.613239e-06 > 1e-6) — the verdict
   outcome, not an error.
8. Packet builder first run (tool-log entry 52, 11:46 UTC, exit 1):
   D-3305a failed `check_record.py` (checker did not consume the
   e33b-3b output; negative control missing); fixed with
   `e33b-negctrl` and eligible narrowed to `e33b-decide`; second run
   passed all four packets.
9. Recount first run (tool-log entry 55, 11:48 UTC, exit 1):
   `IndexError` (missing CLI arg); re-run succeeded (entry 56, exit
   0). See T2.
10. **R1-fix execs (parent, post-close):** (a) `tail -1` misuse in the
    checker re-run command (exit 1, invalid option context) — my own
    command error after all four checkers had already completed rc=0;
    no artifact affected; the counts were read with `grep` instead.
    (b) `build_packets33.py` first re-run (exit 1): `prov_capture.py`
    FileNotFoundError `/usr/local/bin/julia` — the ~12:00 UTC restart
    had wiped the symlinks; restored via `restore_symlinks.sh`
    (rc=0), versions re-verified, full re-run rc=0. No lane data
    affected.
11. No other failed exec: no traceback or non-zero exit appears in
    any lane log other than the filed `e33b_harness.log` MethodError
    (the documented PS-R33-9 barrier; the harness script itself exits
    0) and the expected control FAIL above. `ps33_verify.py` 43/43
    passed.

## Pattern-seeker dispositions (filled at close)

`swarm/run33/coord/PS_ANSWERS.md` and the `coord/PROPOSITIONS.md`
summary table are filled for all 12 rows at close (no PENDING remains):
PS-R33-1 CONFIRMED ($H_{99}$ re-labels the same KILL at a deeper
quantile), PS-R33-2 CONFIRMED (s13 margin-grading is desk-fitted),
PS-R33-3 QUALIFIED (s13 "do not cross" false; reconciliation is a
restatement), PS-R33-4 CONFIRMED (MET dead as frozen, honestly
recorded), PS-R33-5 QUALIFIED (doublet story overstates; $C_3$ cuts
a tied doublet), PS-R33-6 CONFIRMED ($C_3$/$N_D$ thresholds
desk-fitted and sign-blind; mean convention load-bearing), PS-R33-7
QUALIFIED ($W > 0$ precondition genuine as rule text, dead as frozen
for the verdict case), PS-R33-8 PARKED ("PASS live" violates the
same-channel rule; fresh starts did not run), PS-R33-9 KILLED (the
frozen harness route is dead; any re-posed call needs a re-freeze),
PS-R33-10 QUALIFIED (rule-shape audit: $H$ range false again;
agenda/EXP control mismatch; EXP-3303 §(d) mode-label contradiction;
two branches unreachable in-run), PS-R33-11 QUALIFIED (MET extremal
leg near-dead, not live-but-undemonstrated), PS-R33-12 CONFIRMED
(desk predictions split two-and-two again; six desk arithmetic
errors). v-rec33 11k verified: 10 register, 1 park, 0 kill in both
files, zero PENDING (the single "PENDING" hit in PS_ANSWERS.md is
the header phrase "zero PENDING").

## Run-34 registrations (carried, not merged as rulings)

- D-33a next attack: the mechanism question itself — what separates
  the seeds, since the tail does not (only if a specific mechanism
  candidate emerges from the pattern-seeker).
- D-33b next attack: WHY j3's s36 weights are large exactly where
  the null's per-$q$ (73,73) share is substantial and the null's own
  weights are tiny — reckoning with the cancelling background, not
  just the doublets.
- D-33c next attack: EXP-3303 §(e) lever — identity-preconditioner
  probe ($M$ = None at tol $10^{-10}$, maxiter 400, same four control
  criteria) or a different eigensolver.
- E-33b next attack: a different placement route (exact arithmetic on
  the extremal equations, or a different tolerance scale), framed as
  a run-34 lane only if a specific route is priced ≤ 7200 s.
- A-33a $B = 10^5$ CF test: execution still a queued loosening
  question for Brandon's word; the CF correction must be carried into
  the test execution's expected table (ball 1
  $8.397\times10^{-11}$, ball 0 $1.163\times10^{-10}$).
- E-29a probe execution; D-30b gate/threshold re-freeze: still queued
  loosening questions for Brandon's word.
- PS-R27-12b reopen condition (frozen): a route priced ≤ 7200 s
  producing a component list for the full $I_{\le 7}$ system, or
  Brandon's word.
- PS-R18-4 SETTLED as blocked-by-closure. PS-R19-8 DECIDED on the
  $PR_{34}$ statistic in run 31 (with PS-R31-1/2/3 qualifications).
  AM-PENDING-R23-1 still QUEUED for Brandon's word.
- Lesson prefix for run 34: R34-F-1027 / R34-S-580.
- Run-34 process requirement (v-rec33 R1): EVERY result JSON,
  including auxiliary/control files, must carry `freeze_sha256`,
  `freeze_utc`, `git_sha`, `versions` — the producer scripts must
  write the fields at first run, not as a post-close fix; the
  coordinator's `verify_inputs` must cover auxiliary files too.
  Also carried: checker stdout must be captured to a log file
  (holds — all four run-33 checker logs exist), and the tool log must
  be complete (holds — 12/12 failed execs accounted).
