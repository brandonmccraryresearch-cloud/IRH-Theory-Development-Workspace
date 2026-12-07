# RECORD_FIXES_run25.md — IRH run 25 end-of-run record

Branch `run25/record-end`, cut from main `77cc3b8` (the run-24 merge).
Adjudicated run-25 rulings: `swarm/run25/adj/ADJUDICATION.md`
(sha256 `0a1ead88556b0add8d0c5a492d77ff17c71c68a92a1696561c725b0fd04e4754`,
rulings R25-1..R25-5), lesson-number assignment
`swarm/run25/adj/LESSONS_ASSIGNMENT.md`
(sha256 `aabbd074faca49c80abc342081f2abbba07e50bbd017ba6cddbaad43859bdcd4`).
Verifier reports: `swarm/run25/w-gd3/Vgd3_REPORT.md`,
`swarm/run25/w-ge5/Vge5_REPORT.md`, `swarm/run25/w-ga12/Vga12_REPORT.md`
(single-operator re-runs, disclosed; local compute only).
Record verification: `swarm/run25/w-rec25/Vrec25_REPORT.md`
(sha256 `f399e632cf47d5c1816708f50bf2a5e0c02378ae799407f6c8543c1f6dc08a58`)
— **GO (unconditional)**: no blocking finding, no record fix required;
merge proceeds on the record as filed.
Review packets: `swarm/run25/w-gd3/review_D-2501a/review.json`,
`swarm/run25/w-gd3/review_D-2502a/review.json`,
`swarm/run25/w-gd3/review_D-2503a/review.json`,
`swarm/run25/w-ge5/review_D-2504a/review.json`,
`swarm/run25/w-ge5/review_D-2505a/review.json`,
`swarm/run25/w-ga12/review_D-2506a/review.json`
(6 packets PASS `check_record.py`, re-run by the record verifier;
D-2504a is a skeleton only — outcome inconclusive, grade null,
no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only.
**LOST: none unaccounted.** Three runtime restarts (~15:56 CST,
~17:38 UTC, ~19:43 UTC) each wiped the `/usr/local/bin` symlinks
(restored with `restore_symlinks.sh`, julia 1.11.7 verified each time);
losses were only in-progress partial work (E-25a stage-1 attempt 1
killed at ~57 min, 16,078/865,523 paths, log preserved; A-25a cell 795
first attempt killed, re-run from scratch; four attempt-1 tooling /
checker-bug failures fixed in-run, attempt logs preserved; E-25b
target attempt 1 FileNotFoundError for julia after RESTART 1 wiped
symlinks, restored and re-run). No verdict was lost; no merged record
depends on lost evidence.
**Single-operator caveat (every grade):** the run-25 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-25 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 77cc3b8 | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run25/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Twelfth consecutive run with the count unmoved; runs 14–25
have closed zero gaps. Five claims graded at C/F3/I1 (D-2501a MET,
D-2502a KILL-coupling + KILL-channel-closed, D-2503a MET, D-2505a MET,
D-2506a MET); one KILL with no grade (D-2504a priced-infeasible).
No claim upgraded to B/F2 this run (single-operator cap). All three
gaps stay OPEN.

## Record rulings (this run — flag prominently)

1. **D-25c grade scope — ruling R25-1, ACCEPTED by v-rec25 (9a).**
   The C/F3/I1 grade covers the floor value AS A FITTED QUANTITY with
   mixed provenance stated: only the $10^{-6}$ point was measured
   in-run; the $10^{-8}$ / $10^{-10}$ points are cited record values
   (agenda-authorised citation + no-re-run rule; cited values
   byte-verified with file + sha; per-input provenance in the packet
   and in `d25c_chk_result.json`). The live branch was decided by the
   single new point (max rel resid 1.03% < 10%). The packet grades
   only what the $10^{-6}$ point tests (the flat-line prediction);
   the floor value rests on one new point + two cited values, stated
   as such. **Boundary, stated explicitly:** this PS-R23-8 exception
   is specific to D-2503a — it is NOT a general licence to cite record
   values into fits. No grade-scope change.
2. **E-25a KILL priced-infeasible (no grade) — CORRECT (v-rec25 9b).**
   $K = 4$ filed with work-counting arithmetic before the heavy job
   (E-23b's 40.05 NOT laundered — it is a poly-count ratio, not a
   stage multiplier); branch precedence frozen before running
   (timeout alone does not fire KILL; only the rate extrapolation
   does). Stage-1 attempt 2 timed out at 7200 s with 39,969/865,523
   paths (4.62% < 40%), rate ~370–410/min; rate extrapolation Ŵ =
   155,915 s, full $4\hat W$ = 623,660 s > 72,000 s. The KILL fires
   even at $K = 2$ (robust to the full honest $K$ range). The run-24
   E-24a precedent is distinguished ($K$ unmeasured, no progress
   data → NOTDONE there).
3. **D-25b GATE 2 freeze — PASS (v-rec25 9c).** The 72↔73 observable's
   statistic, $C < 0.01$ criterion, shell pairs, $10^{-12}$
   degenerate trigger, and null-contrast rule were all frozen in
   EXP-2502 v2 (15:41:59 UTC) before the target ran (15:50:12).
   "Channel CLOSED at 1%" is the right reading of $C = 8.6\times
   10^{-17}$ — parity proves the exact value is 0; the number is FFT
   roundoff. D-2502a's two sub-verdicts are covered by the single
   eligible run `d25b-target` (one execution computes both
   quantities) with the checker independently re-deriving both —
   substantively correct vs the run-22 D-2202a precedent (two targets
   there because they were two separate solves).
4. **D-25a MET — PASS (v-rec25 9d).** Staging verified pre-launch
   (all_pass, staged sha matches); 6-column 2-mode solve (21–22 free)
   + 3-column single-mode solve (23 vs locked 21, 22) filed before
   the solve; AM-R24-D24a-2of3 applies (all three < $10^{-6}$).
   Mechanism CONFIRMED is the EXP's frozen reading of the experiment
   as run, with the re-read qualification on file in the prereg
   (the verdict reads on the 2-mode-against-locked-predecessors
   experiment, not a genuine block re-solve).
5. **D-25c threshold pre-decided (PS-R25-5).** $A$ and $F$ computed
   from the record points alone before running ($A = -4.272362\times
   10^{-5}$, $F = 2.199943876500\times10^{-7}$); the threshold
   $5\cdot A\cdot10^{-8} = -2.136\times10^{-12}$ passes on record
   values alone — the floor-significance branch was pre-decided
   (vacuous since $A < 0$), as the proposition said. The live branch
   was the 10% fit-residual test (see item 1).
6. **E-25b independence — PASS (v-rec25 9e).** Shared vs independent
   inputs named + per-poly-diff adjudicator frozen pre-run (not
   invoked — diffs 0); FD re-evaluated at a second $h$ in-run
   ($\Delta_{FD} = 3.41\times10^{-8}$, noise-limited); MET rests
   soundly on eval-exact + count + diffs 0/716. Agreement covers
   code-level error only — the phase convention remains unvalidated
   (shared by construction).
7. **A-25a MET scope — PASS (v-rec25 9f).** Pre-run record-consequence
   statement filed; packet headline explicitly says "CONFIRMATION of
   stability, not a closure step"; recount unchanged.

## v-rec25 findings (text-only, no fix required)

- **T1:** E-25a "steady rate ~370–410 paths/min" is not reconcilable
  from log totals (333/min attempt 2, 282/min attempt 1; no per-line
  timestamps). Verdict unaffected — Ŵ uses totals, and the KILL fires
  even at $K = 2$.
- **T2:** D-2501a packet headline says "column count 6 vs 9"; the
  prereg's precise filing is 6-column 2-mode vs 3-column single-mode.
  The mechanism qualification lives in the prereg (cited via
  PS-R25-2), not the headline.

## Pattern-seeker dispositions (filled at close)

`swarm/run25/coord/PS_ANSWERS.md` close-disposition column and the
`coord/PROPOSITIONS.md` summary table are filled for all 12 rows at
close (verified by v-rec25; no PENDING remains). All 12 are SETTLED:
PS-R25-1 SETTLED (rebutted — slots eigenvalue-matched, not swapped);
PS-R25-2 SETTLED (re-read as filed); PS-R25-3 SETTLED (criterion
stands; trigger frozen); PS-R25-4 SETTLED (shell pairs named;
decomposition done); PS-R25-5 SETTLED (threshold pre-decided, stated
as such); PS-R25-6 SETTLED (coordinator ruling R25-1); PS-R25-7
SETTLED (gate cleared; $K$ filed with arithmetic); PS-R25-8 SETTLED
(precedence frozen; KILL fired via rate extrapolation);
PS-R25-9 SETTLED (shared vs independent named; adjudicator frozen,
not invoked); PS-R25-10 SETTLED (FD re-evaluated at second $h$);
PS-R25-11 SETTLED (record consequence + desk check filed; KILL branch
unreachable in practice); PS-R25-12 SETTLED (null vs real compared
in-run; contrast rule not invoked).

## Run-26 registrations (carried, not merged as rulings)

- E-25a carry (PS-R20-8/PS-R19-7): no component list produced —
  clause carries to run 26 explicitly. Full pilot priced at ~173 h at
  the measured rate; a larger cap or cheaper route is Brandon's word.
- D-25b next attack: shell-resolved statistic — the even-$|q|^2$
  statistic is diffuse and the channel is closed; a larger transfer
  set is not the next attack.
- D-25c next attack: a model distinguishing floor-limited from
  tolerance-limited residuals, not a re-fit.
- A-25a: no further refinement lane registered (third precision would
  be re-measurement without a mechanism question).
- E-25b: the phase convention remains unvalidated (shared by
  construction) — a manuscript cross-check is the open item, not
  another re-implementation.
- Restarts: restore symlinks + verify tool versions after every
  restart before relaunching (R25-F-979).
- Lesson prefix for run 26: R26-F-980 / R26-S-537.
