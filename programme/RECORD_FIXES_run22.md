# RECORD_FIXES_run22.md — IRH run 22 end-of-run record

Branch `run22/record-end`, cut from main `88ad781` (the run-21 merge).
Adjudicated run-22 rulings: `swarm/run22/adj/ADJUDICATION.md`
(sha256 `30e01e621d49da1a5178c482b1b94afd10d6d2bf6ec5351e1feeaca3eada19bc`),
lesson-number assignment `swarm/run22/adj/LESSONS_ASSIGNMENT.md`
(sha256 `1f25d6f0be6a23ca4bea331d3cc9a0b98817d05927cf85f2c11aa4d602674826`).
Verifier reports: `swarm/run22/w-gd3/Vgd3_REPORT.md`,
`swarm/run22/w-ge5/Vge5_REPORT.md`, `swarm/run22/w-ga12/Vga12_REPORT.md`
(single-operator re-runs, disclosed; local compute only).
Record verification: `swarm/run22/w-rec22/Vrec22_REPORT.md` (NO-GO on
one blocking finding — the five graded packets were still pre-run
skeletons — plus two text-only findings and this record-fix item; all
fixed; merge proceeds on the fixed record).
Review packets: `swarm/run22/w-gd3/review_D-2201a/review.json`,
`swarm/run22/w-gd3/review_D-2202a/review.json`,
`swarm/run22/w-ge5/review_D-2203a/review.json`,
`swarm/run22/w-ge5/review_D-2204a/review.json`,
`swarm/run22/w-ga12/review_D-2205a/review.json`,
`swarm/run22/w-ga12/review_D-2206a/review.json`
(6 packets PASS `check_record.py`, re-run by the parent after the
packet fill; D-2203a is a skeleton only — outcome inconclusive, grade
null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only.
**LOST (coordinator's list, all recovered / re-run / not depended on):**
the D-22b control's first attempt (killed by the ~22:00Z restart, re-run);
the s36 Hessian priced piece's first launch (killed by the ~00:05Z
restart, re-launched; price recovered by a fresh re-run); the /tmp
launcher scripts (recovered as practice — launchers now live in the lane
dirs); the /usr/local/bin symlinks (restored); the crashed priced-piece
log (price recovered by a fresh re-run; resume-contaminated numbers
1.1 s / 778 MB not used for any grade). No merged record depends on
lost evidence.
**Single-operator caveat (every grade):** the run-22 coordinator ran
the lanes, the checkers, the verifier re-runs, the adjudication and the
packet fill. Every run-22 grade is same-operator (I1) and caps at F3;
F2 is unreachable in a passing packet this run. Two machine restarts
fell during the run (~22:00Z, ~00:05Z); both wiped /tmp and the
/usr/local/bin symlinks (restored per R21-F-942).

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 88ad781 | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run22/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Ninth consecutive run with the count unmoved; runs 14–22
have closed zero gaps. Five claims confirmed at C/F3/I1 (D-2201a MET,
D-2202a KILL-leak + MET, D-2204a MET, D-2205a CERTIFIES-WRAP, D-2206a
OFF-LOCUS); one KILL with no grade (D-2203a). No claim upgraded to B/F2
this run (single-operator cap). All three gaps stay OPEN.

## Record corrections (this run — flag prominently)

1. **R21-F-948 is wrong on attribution (R22-F-949).** The D-20a vs
   run-21 re-derivation discrepancy ($t_{\mathrm{stop}}$ 114.0 vs 108.0,
   $F_{exc}$ differing in the 9th digit) is a SEED DIFFERENCE, not
   demonstrated floating-point non-determinism: D-20a log line 8 $=$
   seed s02, run-21 log line 8 $=$ seed s13;
   $|F_{exc}(\mathrm{s02}) - F_{exc}(\mathrm{s13})| = 2.14\times10^{-11}$,
   $\sim$$10^{5}\times$ the $2.2\times10^{-16}$ tolerance. R21-F-948's
   attribution is corrected here (lesson R22-F-949). The run-21
   record's false attribution is corrected here, NOT silently edited —
   it still sits verbatim in `swarm/run21/adj/ADJUDICATION.md` and in
   `programme/RECORD_FIXES_run21.md` item 3 (verified by v-rec22
   against the cited logs).
2. **D-22a close-condition residual reading (R22-F-962).** The close
   condition residual/$\lambda_{\min} < 10^{-5}$ is evaluated with the
   RELATIVE residual (resid_rel_Hnorm $= 1.09\times10^{-11}$ for the
   $\lambda_{\min}$ mode); under a literal absolute-residual reading it
   would fail ($3.31\times10^{-5}$), but that reading is unattainable
   under the frozen tol $= 10^{-6}$ LOBPCG. Both numbers are recorded;
   a future EXP must name the reading it means.

## v-rec22 findings (fixed 2026-12-07, before merge)

- **B1 — BLOCKING (packets were pre-run skeletons).** All six packet
  dirs passed `check_record.py` but were still skeletons (outcome
  inconclusive, grade null, every planned run `actuallyExecuted:
  false`). The coordinator's `coord/build_packets.py` was a verbatim
  stale copy of run 21's builder, never adapted or run. The five
  graded packets are now filled (`coord/build_packets.py` rewritten
  for run 22): D-2201a, D-2202a (both sub-verdicts), D-2204a,
  D-2205a, D-2206a — outcome confirmed, grade F3, certificate route,
  provenance via `coord/prov_capture.py`. D-2203a stays a skeleton
  (E-22a KILL, no grade). The fill used the lane records plus
  packet-fill executions of 2026-12-07 (fresh system-Python checker
  re-runs, the A-22a control-cell run, the A-22b node-526 locus run,
  the s36 partial-input control), each labelled as such in its run
  note and decision trace. No lane file was edited and no exit code
  was restated — in particular the combined checker run
  (`w-gd3/d22a/logs/d22a_chk_final.log`, 56 PASS + 1 FAIL, exit 1) is
  NOT cited as a certificate checker anywhere; the packet's checkers
  are the fresh exit-0 runs, and the odd control-band FAIL is
  disclosed in the D-2202a decision trace. `check_record.py` re-run
  on all six packets after the fill — all PASS.
- **T1 — text-only, missing next-run line:** "Next run starts at
  R23-F-963 / R23-S-523" added to the run-22 section of
  `agy-config/LESSONS.md`.
- **T2 — text-only, misplaced registration:** the s36-odd-block run-23
  registration moved from the A-22b bullet to the D-22a/D-22b bullet
  in `RUN22_REPORT.md` (it is a D-lane item: the s36 odd-block Hessian
  was not run — the EXP's s36 component is the even block only).
- **R1 — record fix at merge:** this file, `programme/RECORD_FIXES_run22.md`.

## Pattern-seeker dispositions (filled at close — run 20's v-rec20 Finding 1 not repeated)

`swarm/run22/coord/PS_ANSWERS.md` close-disposition column and the
`coord/PROPOSITIONS.md` summary table are filled for all 12 rows at
close (verified by v-rec22): PS-R22-1 CONFIRMED, PS-R22-2 KILLED,
PS-R22-3 CONFIRMED, PS-R22-4 KILLED, PS-R22-5 REBUTTED, PS-R22-6
CONFIRMED, PS-R22-7 REBUTTED, PS-R22-8 REGISTERED, PS-R22-9 CONFIRMED,
PS-R22-10 CONFIRMED, PS-R22-11 KILLED, PS-R22-12 CONFIRMED.

## Run-23 registrations (carried, not merged as rulings)

- G-D3: E-22a component list (new route needed); E-22b stage-2 price
  (PS-R20-8/PS-R19-7 clause carries); A-22a smoothed-weight num;
  A-22b finer enclosure for 716 + s36 odd block; D-22a/D-22b
  $dFexc_{last50}$ full decay curve (UNTESTED) and the odd
  control-band degeneracy. PS-R18-4 still UNTESTED (fifth run
  running); PS-R19-8 disclosed, not resolved. AM-1 / AM-L16-ge5-C:
  still queued, untouched, on Brandon's word.
- Lesson prefix for run 23: R23-F-963 / R23-S-523.
