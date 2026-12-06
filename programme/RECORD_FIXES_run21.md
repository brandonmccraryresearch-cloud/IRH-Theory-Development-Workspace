# RECORD_FIXES_run21.md — IRH run 21 end-of-run record

Branch `run21/record-end`, cut from main `5aefebe` (the run-20 merge).
Adjudicated run-21 rulings: `swarm/run21/adj/ADJUDICATION.md`
(sha256 `a8bdcc465c461bf4dace5cd5ca0c9a1aeb72ee5e4c07fc5d04d938afc41830b5`),
lesson-number assignment `swarm/run21/adj/LESSONS_ASSIGNMENT.md`
(sha256 `0d5576d7ebb88d7647ae690d5aee607a1a431942fca8b1d617d4b996e4dfb4b8`).
Verifier reports: `swarm/run21/w-gd3/Vgd3_REPORT.md`,
`swarm/run21/w-ge5/Vge5_REPORT.md`, `swarm/run21/w-ga12/Vga12_REPORT.md`
(single-operator re-runs, disclosed; local compute only).
Record verification: `swarm/run21/w-rec21/Vrec21_REPORT.md` (NO-GO on
one blocking finding — wrong grades in the v-ge5 report — plus three
text-only findings; all fixed; merge proceeds on the fixed record).
Review packets: `swarm/run21/w-gd3/review_D-2101a/review.json`,
`swarm/run21/w-ge5/review_D-2102{a,b,c}/review.json`,
`swarm/run21/w-ga12/review_D-2103{a,b}/review.json`
(6 packets PASS `check_record.py`, re-run by the record verifier and
again by the parent after the fixes; D-2101a, D-2102a, D-2102b are
skeletons only — outcome inconclusive, grade null, no graded packet).

**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST:
"Vm is no more."). This close rests on LOCAL evidence only.
**LOST: none.** No lane, verifier report, or adjudication ruling in
run 21 depends on lost VM evidence.
**Single-operator caveat (every grade):** the run-21 coordinator ran
the lanes, the checkers, the verifier re-runs and the adjudication.
Every run-21 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run. Two machine restarts fell
during the run (~16:02Z, ~17:57Z); both wiped the `/usr/local/bin`
symlinks (restored per R21-F-942), and the second killed the Hessian
resume mid-sub-block-6. No work was lost beyond queue state and
in-flight sub-block work.

## Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`, identical to the run-17 original)
| point | inventory sha256 | TOTAL / OPEN / CLOSED / CLOSED_SCOPED / NONGAP |
|---|---|---|
| before, 5aefebe | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` | 90 / 45 / 27 / 14 / 4 |
| tip, run21/record-end | `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` (inventory unchanged) | 90 / 45 / 27 / 14 / 4 |

**No change.** No ruling files a new gap id or moves an entry between
classes. Eighth consecutive run with the count unmoved; runs 14–21
have closed zero gaps. Three claims confirmed at C/F3/I1 (D-2102c,
D-2103a, D-2103b); one NOTDONE with no grade (D-2101a); two KILLs
with no grade (D-2102a, D-2102b). No claim upgraded to B/F2 this run
(single-operator cap). All three gaps stay OPEN.

## Record corrections (this run — flag prominently)

1. **msolve `--random-seed` DOES exist.** The run-20 PS-R20-5
   correction (and the run-21 reframe) claimed msolve 0.9.5 takes NO
   `--random-seed` flag. **Refuted by direct run, twice:** the run-21
   coordinator ran `msolve --random-seed 42` → rc=0, log line
   "Initial seed for pseudo-random number generator is 42", valid GB
   output; v-rec21 independently re-ran it (msolve 0.9.5, `--help`
   line 115) with the same result. The flag IS listed in the full
   `--help` (bottom section, after the output-format text); the run-20
   check read a truncated help. Run-21 determinism uses fixed
   sha-verified inputs + single thread + `-g 2` + `--random-seed
   20261206` (the help's caveat — "use at your own risks; developers
   and debug purposes only" — is recorded; the flag is used for
   determinism, which is its debug purpose). Lesson R21-F-939. The
   run-20 record's false claim is corrected here, NOT silently edited
   — it still sits verbatim in `swarm/run20/coord/PS_ANSWERS.md:26`
   (verified by v-rec21).
2. **The E-3d/E-20a "default-order calibration" label has no source.**
   PS-R21-8 CONFIRMED by desk check: E-3d ran msolve `-e 2` block
   order and E-20a's calibration crash (deg 17, 1093 s, EXIT=139,
   8 GiB) IS the E-3d target run. E-21c as framed was VOID; it was
   re-scoped by tightening amendment (AM-R21-EXP-E21c) to the reversed
   block order, which completed (R21-S-511).
3. **D-20a vs run-21 re-derivation discrepancy recorded.**
   $t_{\mathrm{stop}}$ 114.0 vs 108.0, $F_{exc}$ differing in the 9th
   digit — floating-point non-determinism in a chaotic trajectory
   across runs, not a different seed or command (R21-F-948).

## v-rec21 findings (fixed 2026-12-06, before merge)

- **B1 — BLOCKING (wrong grade), `w-ge5/Vge5_REPORT.md`:** the report
  graded E-21a "INCONCLUSIVE, C/F3/I1" and E-21b "KILL, C/F3/I1" and
  repeated "all C/F3/I1" in the gap verdict — but both lanes carry NO
  grade (skeletons) and E-21a's verdict word is KILL (routes
  exhausted). Fixed to "KILL (routes exhausted), no grade" / "KILL, no
  grade" / "C/F3/I1 for E-21c only", with lines 7–8 qualified to name
  the two skeletons.
- **T1 — text-only, dangling citation:** the D-2102c packet and
  `coord/build_packets.py` cited `AMENDMENTS/AM-E21c-2.md`, which did
  not exist (the fix content lived only in `coord/STATE.md:195-206`).
  The file was written from the STATE.md content (checker
  crash-degree fallback + control-basis regex, NEUTRAL); no packet
  content changed, and `check_record.py` was re-run on all 6 packets
  after the fix — all PASS.
- **T2 — text-only, wrong run prefix:** "Next run starts at R21-F-949
  / R21-S-515" → **R22**-F-949 / R22-S-515, in
  `adj/LESSONS_ASSIGNMENT.md` (two places) and
  `agy-config/LESSONS.md:2901`.
- **T3 — text-only, overstatement:** "Every lane's checker was re-run
  in a fresh workdir…" was false for D-21a, whose checker never ran
  (NOTDONE). Qualified in `RUN21_REPORT.md` and `ADJUDICATION.md` to
  "every lane's checker that ran", with the D-21a exception stated.

## Pattern-seeker dispositions (filled at close — run 20's v-rec20 Finding 1 not repeated)

`swarm/run21/coord/PS_ANSWERS.md` close-disposition column and the
`coord/PROPOSITIONS.md` summary table are filled for all 12 rows at
close (verified by v-rec21): PS-R21-1..4 MOOT-BLOCKED, PS-R21-5/6/7/9/
10/11/12 CONFIRMED, PS-R21-8 CONFIRMED.

## Run-22 registrations (carried, not merged as rulings)

- G-E5: degree-bounded decomposition (the p=7 premise is false,
  dim 6); re-chunk chunk02 (split the heavy region; the 358-poly fit
  cost 800,592 KB). PS-R20-8 / PS-R19-7 clause carries (no component
  list yet); PS-R18-4 still UNTESTED (fourth run running).
- G-D3: memory-leaner sub-block-7 Hessian run, or a larger cap on
  Brandon's word (the even Hessian is 7/8 done; checkpoint
  `hess/ckpt_even_nodrop.npz`, 891 MB, survives).
- G-A12: non-interval kernel evaluation or a smoothed-weight num
  (after the interval-form KILL); the 716 interior cell and the four
  boundary-only cells (784/795/798/821, blocking status OPEN).
- PS-R19-8 (weighting sensitivity): disclosed, not resolved. AM-1 /
  AM-L16-ge5-C: still queued, untouched, on Brandon's word.
