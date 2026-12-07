# RECORD_FIXES_run26.md — IRH run 26 end-of-run record

Branch `run26/record-end`, cut from main `eb926ab` (the run-25 merge).
Adjudicated run-26 rulings: `swarm/run26/adj/ADJUDICATION.md`
(sha256 `02a999b33de648cf7651d2cde2f2897c7a4a290881949129f50ce53f7d744a89`),
lesson-number assignment `swarm/run26/adj/LESSONS_ASSIGNMENT.md`
(sha256 `bdda9cb0d89f8abd11ac75e3f52fc25f0bbfa5925f93f9ee441dc222035b83f0`).
Verifier reports: `swarm/run26/w-gd3/Vgd3_REPORT.md`,
`swarm/run26/w-ge5/Vge5_REPORT.md`, `swarm/run26/w-ga12/Vga12_REPORT.md`
(single-operator re-runs, disclosed; local compute only).
Record verification: `swarm/run26/w-rec26/Vrec26_REPORT.md`
(sha256 `4c409bdc33bfd827dcc4f380de235b782c4fe963f8e388eacd34ac033c4324f1`)
— CONDITIONAL GO: one mechanical pre-merge record fix (R1), no
blocking finding; merge proceeds on the fixed record.
Review packets: `swarm/run26/w-gd3/review_D-2601a/review.json`,
`swarm/run26/w-gd3/review_D-2602a/review.json`,
`swarm/run26/w-gd3/review_D-2603a/review.json`,
`swarm/run26/w-ge5/review_D-2604a/review.json`,
`swarm/run26/w-ge5/review_D-2605a/review.json`,
`swarm/run26/w-ga12/review_D-2606a/review.json`
(6 packets PASS `check_record.py`, re-run by the record verifier and
again by the parent after the R1 fix; D-2603a, D-2605a are skeletons
only — outcome inconclusive, grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only.
**LOST: none unaccounted.** One machine restart 2026-12-07 21:41 UTC
(mid-run, after launch verification, before the first lane result):
no lane work lost — all results postdate it (confirmed independently
by v-rec26 from current uptime, boot 21:41). `/usr/local/bin`
symlinks wiped; restored 22:23 UTC and tool versions re-verified
(julia 1.11.7, msolve 0.9.5, Singular 4.4.1, conda Python 3.11.16,
system Python 3.12.3). Attempt logs preserved, no data lost. No merged
record depends on lost evidence.
**Single-operator caveat (every grade):** the run-26 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-26 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, eb926ab | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run26/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Thirteenth consecutive run with the count unmoved; runs 14–26
have closed zero gaps. Four claims graded at C/F3/I1 (D-2601a MET,
D-2602a KILL, D-2604a MET, D-2606a KILL); two NOTDONE with no grade
(D-2603a, D-2605a). No claim upgraded to B/F2 this run
(single-operator cap). All three gaps stay OPEN.

## Record rulings (this run — flag prominently)

1. **D-26b re-freeze — SOUND (v-rec26 10a).** The pattern-seeker's
   BLOCKING finding (PS-R26-1: the frozen concentration criterion
   cannot fire for off-diagonal pairs by mirror symmetry) was
   confirmed (GATE 1: $S_{73,69} = S_{69,73}$ to $2.78\times10^{-17}$)
   and re-frozen on unordered pairs as a neutral correction of a
   defective observable — amendment 21:45:40, v2 21:46:06, GATE 1
   22:00:55, target 22:06:12 (all before the target ran). Decisive
   extra check by v-rec26: reconstructing the v1 ordered criterion
   from the recorded data gives **0/12 MET under v1 as well** (both
   near-miss modes fail the contrast leg under v1 too, 0.177/0.149 <
   0.20) — the KILL is verdict-invariant to the re-freeze.
2. **D-26c NOTDONE / plateau — SOUND (v-rec26 10b).** The NOTDONE gap
   was frozen in EXP-2603 v2 before the solve ran — not post-hoc.
   The plateau (residual ~$2.1999\times10^{-7}$ for tol $10^{-7} /
   10^{-8} / 10^{-10}$) falsifies the floor model's linear-in-tol
   form but $F$ is not violated (measured > $F$); no run-25 recorded
   value is falsified, so **no correction to the run-25 record is
   required** and no entry is filed here. Control handling sound
   (exactly one failed check — the wrong monotonicity assumption; all
   correctness checks pass).
3. **E-26a MET grades a price — SOUND (v-rec26 10c).** Frozen in
   EXP-2604 v2 §(c): MET iff a candidate prices ≤ 7200 s; the grade
   covers the price, not a solve. No candidate priced in the dead
   zone (7200, 72000]. The no-transfer sensitivity control (326.1 /
   217.8 s, still MET) bounds the transfer assumption; the low path-
   success rates (71.1%, 4.8%) are a recorded caveat, not a
   verdict-changer.
4. **E-26b NOTDONE — SOUND (v-rec26 10d).** Frozen branch precedence
   (control first) makes NOTDONE the right word; the KILL branch
   requires the full section to have run. Mismatch meaning was filed
   before the probe ran; the full section was rightly not authorized
   (extrapolation ~6536 s > 3600 s cap as desk sensitivity).
5. **A-26a KILL — SOUND (v-rec26 10e).** Bound-relative KILL is
   exactly what EXP-2606 v2 freezes; PS-R26-11 was addressed pre-run
   (stress control, disposition rule, MET pricing all in v2 and
   checker-verified). The gate2 threshold change corrects an
   unachievable gate (measured noise floor ~$2.3\times10^{-14}$);
   the verdict criterion never changed. Not over-graded at C. The
   $10^4$ bound stays recorded as unjustified as a feasibility bound
   (PS-R26-10 RECORDED AS UNJUSTIFIED).
6. **D-26a MET — SOUND (v-rec26 10f).** PS-R26-2 / PS-R26-3 addressed
   in EXP-2601 v2 before the target ran (21:46:06 < 21:50:49); all 6
   modes pass with max diffs ≪ 0.05.

## v-rec26 findings (fixed 2026-12-07, before merge)

- **R1 — E-26a packet control timing/attribution:** the same-binary
  negative control `e26a-ctrl-py` was executed at 22:52:26 UTC
  during packet building — after `Vge5_REPORT.md` (22:48:36) but
  before adjudication and close. It is in-run and reproduces the
  verifier's desk numbers exactly, and the packet passes on the
  merits, but the `observedBy: v-ge5` attestation is not literally
  true of the 22:52 script execution. Fixed: one sentence added to
  the D-2604a `decisionTrace` blemish field stating the timing, and
  the "grade" reason corrected — it had named the Julia MV
  reproduction as "the control" (the negative control is
  `e26a-ctrl-py`; the "route" field already stated this correctly).
  `check_record.py` re-run on the D-2604a packet after the fix —
  PASS. The control itself uses conda Python 3.11.16, binarySha256
  `291fae6b…` identical to the target's (verified by v-rec26); the
  Julia MV reproduction is a separate supporting-evidence control run.
- **T1 — text-only:** D-26b all-six null spread 0.213 ≥ 0.20 is in the
  result JSON and STATE.md but not in the V report / adjudication /
  packet. The frozen rule used only the three nulls (0.116),
  checker-enforced — verdict unaffected, no action.
- **T2 — text-only:** EXP-2606 v2's file mtime coincides with the
  A-26a re-run (21:49:43); the operative freeze is AM-R26-A26a-gate2
  (21:49:35), 8 s earlier. No action.

## Pattern-seeker dispositions (filled at close)

`swarm/run26/coord/PS_ANSWERS.md` close-disposition column and the
`coord/PROPOSITIONS.md` summary table are filled for all 12 rows at
close (verified by v-rec26; no PENDING remains): PS-R26-1 CONFIRMED,
PS-R26-2 SETTLED (discrimination statement filed; proposed null test
refuted as a method), PS-R26-3 SETTLED (aggregation rule frozen;
ratio argued), PS-R26-4 SETTLED (calibration basis filed; rule
calibrated in-run), PS-R26-5 CONFIRMED, PS-R26-6 SETTLED (fit
uncertainty recorded alongside the verdict), PS-R26-7 SETTLED
(transfer assumption + $K$ grounding filed), PS-R26-8 SETTLED (dead
zone frozen), PS-R26-9 SETTLED (mismatch meaning filed; KILL branch
re-worded), PS-R26-10 RECORDED AS UNJUSTIFIED (bound kept as test
bound), PS-R26-11 SETTLED (stress control + disposition rule + MET
pricing filed), PS-R26-12 SETTLED (sequencing frozen; carry
registered for run 27).

## Run-27 registrations (carried, not merged as rulings)

- PS-R20-8/PS-R19-7 clause (tenth carry): run 27's reframe must
  either register a component-list-producing lane or retire the
  clause.
- D-26b next attack: per-mode variation / the (73,73) diagonal
  channel (top in 4/12 modes).
- D-26c next attack: re-fit the tol-dependence with a saturating /
  $F + A\cdot\mathrm{tol}^p$ form on the four points; the $10^{-7}$
  point is now data.
- E-26a next attack: whether a cheap route can produce the desired
  output (a solve on (i-a)/(i-b) at the priced cost); the (i-b) 4.8%
  success rate is the sharpest question.
- E-26b next attack: source of the 2 (multiplicity vs the 15 failed
  HC paths); the full section stays unaffordable on extrapolation.
- A-26a next attack: a certified transcendence/irrationality argument
  (priced), or a larger denominator bound with its cost filed first.
- D-26a: no further seed-stability lane registered.
- Restarts: restore symlinks + verify versions after every restart;
  read uptime from the machine before claiming no restart fell.
- Lesson prefix for run 27: R27-F-988 / R27-S-544.
